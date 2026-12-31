"""Focused immutable private object-store publishing and recovery tests."""
import io
import json
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.private_store import publish, restore
from src.nav_history.railway_bucket_bridge import configure


class NoSuchKey(Exception):
    pass


class FakeS3:
    exceptions = type("Exceptions", (), {"NoSuchKey": NoSuchKey})

    def __init__(self):
        self.objects = {}
        self.corrupt_download = False

    def put_object(self, *, Bucket, Key, Body, **kwargs):
        self.objects[(Bucket, Key)] = Body.read() if hasattr(Body, "read") else bytes(Body)

    def get_object(self, *, Bucket, Key):
        value = self.objects.get((Bucket, Key))
        if value is None:
            raise NoSuchKey()
        if self.corrupt_download and Key.endswith(".sqlite"):
            value = value + b"corrupt"
        return {"Body": io.BytesIO(value)}


class PrivateStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = Path(self.temp.name) / "input.sqlite"
        self.sha = "c" * 40
        source = """OBJECT Codeunit 80 Source
{
OBJECT-PROPERTIES
{
 Date=01/01/26;
}
CODE
{
 PROCEDURE P();
 BEGIN
   ERROR('x');
 END;
}
}
"""
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("codeunit.txt", source)
        conn = sqlite3.connect(self.db)
        init_db(conn)
        ingest_snapshot(conn, self.sha, None, "gitblob", archive.getvalue(),
                        "2026-01-01", "export", "baseline")
        conn.close()

    def test_railway_bridge_rejects_wrong_bucket_identity(self):
        credentials = Path(self.temp.name) / "bucket.json"
        credentials.write_text(json.dumps({
            "endpoint": "https://object-store.example.invalid",
            "region": "auto", "bucketName": "wrong", "urlStyle": "virtual",
            "accessKeyId": "id", "secretAccessKey": "secret"
        }))
        with self.assertRaisesRegex(ValueError, "Unexpected Railway"):
            configure(credentials, "expected-private-bucket")

    def test_railway_bridge_accepts_only_expected_private_bucket(self):
        credentials = Path(self.temp.name) / "bucket.json"
        credentials.write_text(json.dumps({
            "endpoint": "https://object-store.example.invalid",
            "region": "auto", "bucketName": "expected-private-bucket",
            "urlStyle": "virtual", "accessKeyId": "id", "secretAccessKey": "secret"
        }))
        with mock.patch.dict("os.environ", {}, clear=True):
            configure(credentials, "expected-private-bucket")
            self.assertEqual(__import__("os").environ["NAV_HISTORY_S3_BUCKET"],
                             "expected-private-bucket")

    def test_railway_virtual_host_alias_is_accepted(self):
        credentials = Path(self.temp.name) / "bucket-virtual-host.json"
        credentials.write_text(json.dumps({
            "endpoint": "https://object-store.example.invalid",
            "region": "auto", "bucketName": "expected-private-bucket",
            "urlStyle": "virtual-host", "accessKeyId": "id",
            "secretAccessKey": "secret",
        }))
        with mock.patch.dict("os.environ", {}, clear=True):
            configure(credentials, "expected-private-bucket")
            self.assertEqual(__import__("os").environ["NAV_HISTORY_S3_BUCKET"],
                             "expected-private-bucket")

    def test_staging_namespace_cannot_change_primary_history_pointer(self):
        fake = FakeS3()
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with mock.patch.dict(__import__("os").environ,
                                 {"NAV_HISTORY_S3_PREFIX": "history/staging"}):
                publish(self.db, self.sha)
                self.assertIn(("private", "history/staging/active.json"), fake.objects)
                self.assertNotIn(("private", "history/active.json"), fake.objects)

    def test_invalid_namespace_is_rejected(self):
        from src.nav_history.private_store import history_prefix
        with mock.patch.dict(__import__("os").environ,
                             {"NAV_HISTORY_S3_PREFIX": "../nav2015"}):
            with self.assertRaisesRegex(ValueError, "namespace"):
                history_prefix()

    def test_primary_activation_requires_matching_current_source_generation(self):
        fake = FakeS3()
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with mock.patch.dict(__import__("os").environ,
                                 {"NAV_HISTORY_REQUIRE_CURRENT_SOURCE": "1"}):
                pending = publish(self.db, self.sha)
                self.assertEqual(pending["activation_status"], "pending_full_evidence")
                self.assertIn(("private", "history/checkpoint.json"), fake.objects)
                self.assertNotIn(("private", "history/active.json"), fake.objects)
                checkpointed = Path(self.temp.name) / "pending-checkpoint.sqlite"
                restore(checkpointed)
                self.assertEqual(checkpointed.read_bytes(), self.db.read_bytes())
                from src.nav_history.private_store import verify_source_database
                expected = verify_source_database(self.db, self.sha)["source_zip_sha256"]
                fake.objects[("private", "nav2015/active.json")] = json.dumps({
                    "status": "VERIFIED", "source_sha256": "0" * 64
                }).encode()
                still_pending = publish(self.db, self.sha)
                self.assertEqual(still_pending["activation_status"], "pending_full_evidence")
                self.assertNotIn(("private", "history/active.json"), fake.objects)
                fake.objects[("private", "nav2015/active.json")] = json.dumps({
                    "status": "VERIFIED", "source_sha256": expected
                }).encode()
                published = publish(self.db, self.sha)
                self.assertEqual(published["source_zip_sha256"], expected)
                self.assertEqual(published["activation_status"], "active")
                self.assertIn(("private", "history/active.json"), fake.objects)

    def test_publish_then_restore_verified_immutable_generation(self):
        fake = FakeS3()
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            manifest = publish(self.db, self.sha)
            self.assertEqual(manifest["source_commit"], self.sha)
            self.assertEqual(manifest["snapshot_count"], 1)
            destination = Path(self.temp.name) / "restored.sqlite"
            restored = restore(destination)
            self.assertEqual(restored["database_sha256"], manifest["database_sha256"])
            self.assertEqual(destination.read_bytes(), self.db.read_bytes())
            self.assertIn(("private", "history/active.json"), fake.objects)

    def test_checksum_mismatch_does_not_activate_new_generation(self):
        fake = FakeS3()
        fake.corrupt_download = True
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with self.assertRaisesRegex(ValueError, "exceeds declared byte size|SHA-256"):
                publish(self.db, self.sha)
        self.assertNotIn(("private", "history/active.json"), fake.objects)

    def test_publish_rejects_non_descendant_checkpoint(self):
        fake = FakeS3()
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            publish(self.db, self.sha)
            previous = dict(__import__("json").loads(
                fake.objects[("private", "history/active.json")]))
            previous["source_commit"] = "d"*40
            fake.objects[("private", "history/active.json")] = (
                json.dumps(previous).encode()
            )
            with self.assertRaisesRegex(ValueError, "does not contain active checkpoint"):
                publish(self.db, self.sha)
            self.assertEqual(
                json.loads(fake.objects[("private", "history/active.json")])["source_commit"],
                "d"*40,
            )

    def test_corrupt_restore_preserves_existing_database(self):
        fake = FakeS3()
        destination = Path(self.temp.name) / "restored.sqlite"
        destination.write_bytes(b"existing generation")
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            publish(self.db, self.sha)
            fake.corrupt_download = True
            with self.assertRaisesRegex(ValueError, "exceeds declared byte size|SHA-256"):
                restore(destination)
        self.assertEqual(destination.read_bytes(), b"existing generation")


if __name__ == "__main__":
    unittest.main()
