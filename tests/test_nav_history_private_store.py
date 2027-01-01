"""Focused immutable private object-store publishing and recovery tests."""
import io
import hashlib
import json
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.private_store import publish, restore, plan_generation_retention, prune_generations
from src.nav_history.railway_bucket_bridge import configure


class NoSuchKey(Exception):
    pass


class FakeS3:
    exceptions = type("Exceptions", (), {"NoSuchKey": NoSuchKey})

    def __init__(self, current_source_sha=None):
        self.objects = {}
        if current_source_sha is not None:
            self.objects[("private", "nav2015/active.json")] = json.dumps({
                "status": "VERIFIED", "source_sha256": current_source_sha,
            }).encode("utf-8")
        self.corrupt_download = False

    def put_object(self, *, Bucket, Key, Body, **kwargs):
        self.objects[(Bucket, Key)] = Body.read() if hasattr(Body, "read") else bytes(Body)

    def list_objects_v2(self, *, Bucket, Prefix, MaxKeys=1000, ContinuationToken=None):
        objects = [
            {"Key": key, "Size": len(data), "LastModified": "2026-12-31T00:00:00Z"}
            for (bucket, key), data in sorted(self.objects.items())
            if bucket == Bucket and key.startswith(Prefix)
        ]
        offset = int(ContinuationToken or 0)
        chunk = objects[offset:offset + MaxKeys]
        next_offset = offset + len(chunk)
        return {"Contents": chunk, "IsTruncated": next_offset < len(objects),
                "NextContinuationToken": str(next_offset) if next_offset < len(objects) else None}

    def delete_object(self, *, Bucket, Key):
        del self.objects[(Bucket, Key)]
        return {}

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
        self.zip_sha256 = hashlib.sha256(archive.getvalue()).hexdigest()

    def test_manifest_verification_rejects_missing_historical_source(self):
        from src.nav_history.private_store import verify_source_database
        with sqlite3.connect(self.db) as db:
            db.execute("DELETE FROM object_versions")
        with self.assertRaisesRegex(ValueError, "versions missing"):
            verify_source_database(self.db, self.sha)

    def test_manifest_verification_rejects_missing_snapshot_mapping(self):
        from src.nav_history.private_store import verify_source_database
        with sqlite3.connect(self.db) as db:
            db.execute("DELETE FROM snapshot_objects")
        with self.assertRaisesRegex(ValueError, "versions missing"):
            verify_source_database(self.db, self.sha)

    def test_staging_retention_removes_only_unreferenced_generation(self):
        fake = FakeS3(self.zip_sha256)
        prefix = "history/staging"
        keys = [
            f"{prefix}/generations/{commit * 40}/{digest * 64}.sqlite"
            for commit, digest in (("a", "1"), ("b", "2"), ("c", "3"), ("d", "4"))
        ]
        for index, key in enumerate(keys):
            fake.objects[("private", key)] = b"db-" + bytes([index])
        # Two protected generations, one newest unrelated and one disposable.
        manifests = {
            "active": {"database_key": keys[3], "previous_database_key": keys[2]},
            "checkpoint": {"database_key": keys[3]},
        }
        for name, value in manifests.items():
            fake.objects[("private", f"{prefix}/{name}.json")] = json.dumps(value).encode()
        fake.objects[("private", f"{prefix}/generations/readme.txt")] = b"other"
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with mock.patch.dict("os.environ", {"NAV_HISTORY_S3_PREFIX": prefix,
                                                "NAV_HISTORY_PRUNE_ENABLED": "1"}):
                planned = prune_generations(keep=2)
                self.assertEqual(set(planned["delete_keys"]), set(keys[:2]))
                self.assertIn(("private", keys[0]), fake.objects)
                completed = prune_generations(keep=2, execute=True)
                self.assertTrue(completed["executed"])
                self.assertNotIn(("private", keys[0]), fake.objects)
                self.assertNotIn(("private", keys[1]), fake.objects)
                for key in keys[2:]:
                    self.assertIn(("private", key), fake.objects)
                self.assertIn(("private", f"{prefix}/generations/readme.txt"), fake.objects)
                self.assertEqual(prune_generations(keep=2)["delete_keys"], [])

    def test_retention_fails_closed_for_primary_or_missing_manifests(self):
        fake = FakeS3(self.zip_sha256)
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with mock.patch.dict("os.environ", {"NAV_HISTORY_S3_PREFIX": "history",
                                                "NAV_HISTORY_PRUNE_ENABLED": "1"}):
                with self.assertRaisesRegex(ValueError, "primary"):
                    prune_generations(2, execute=True)
            with mock.patch.dict("os.environ", {"NAV_HISTORY_S3_PREFIX": "history/staging"}):
                with self.assertRaisesRegex(ValueError, "manifests"):
                    prune_generations(2, execute=True)

    def test_retention_does_not_accept_staging_prefix_lookalikes(self):
        fake = FakeS3(self.zip_sha256)
        prefix = "history/staging-other"
        key = f"{prefix}/generations/{'a' * 40}/{'1' * 64}.sqlite"
        fake.objects[("private", key)] = b"sqlite"
        for name in ("active", "checkpoint"):
            fake.objects[("private", f"{prefix}/{name}.json")] = json.dumps({
                "database_key": key,
            }).encode()
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with mock.patch.dict("os.environ", {"NAV_HISTORY_S3_PREFIX": prefix,
                                                "NAV_HISTORY_PRUNE_ENABLED": "1"}):
                with self.assertRaisesRegex(ValueError, "staging-only"):
                    prune_generations(2, execute=True)
        self.assertIn(("private", key), fake.objects)

    def test_retention_requires_explicit_apply_and_preserves_all_when_disabled(self):
        fake = FakeS3(self.zip_sha256)
        prefix = "history/staging"
        for name in ("active", "checkpoint"):
            fake.objects[("private", f"{prefix}/{name}.json")] = json.dumps({
                "database_key": f"{prefix}/generations/{'a' * 40}/{'1' * 64}.sqlite"
            }).encode()
        for commit, digit in (("a", "1"), ("b", "2"), ("c", "3"), ("d", "4")):
            fake.objects[("private", f"{prefix}/generations/{commit * 40}/{digit * 64}.sqlite")] = b"sqlite"
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with mock.patch.dict("os.environ", {"NAV_HISTORY_S3_PREFIX": prefix,
                                                "NAV_HISTORY_PRUNE_ENABLED": "0"}):
                plan = prune_generations(keep=2)
                self.assertEqual(len(plan["delete_keys"]), 1)
                with self.assertRaisesRegex(ValueError, "Explicit"):
                    prune_generations(keep=2, execute=True)
                self.assertEqual(sum(key.endswith(".sqlite") for _, key in fake.objects), 4)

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
        fake = FakeS3(self.zip_sha256)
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

    def test_repeated_publish_reuses_existing_verified_generation(self):
        fake = FakeS3(self.zip_sha256)
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            first = publish(self.db, self.sha)
            self.assertFalse(first["storage_reused"])
            key = first["database_key"]
            with mock.patch.object(fake, "put_object", wraps=fake.put_object) as writes:
                second = publish(self.db, self.sha)
                self.assertTrue(second["storage_reused"])
                self.assertEqual(second["database_key"], key)
                generation_writes = [
                    call for call in writes.call_args_list
                    if call.kwargs.get("Key", "").endswith(".sqlite")
                ]
                self.assertEqual(generation_writes, [])

    def test_repeated_publish_rejects_corrupted_remote_generation(self):
        fake = FakeS3(self.zip_sha256)
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            publish(self.db, self.sha)
            fake.corrupt_download = True
            with self.assertRaisesRegex(ValueError, "exceeds declared byte size|SHA-256"):
                publish(self.db, self.sha)

    def test_publish_then_restore_verified_immutable_generation(self):
        fake = FakeS3(self.zip_sha256)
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
        fake = FakeS3(self.zip_sha256)
        fake.corrupt_download = True
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with self.assertRaisesRegex(ValueError, "exceeds declared byte size|SHA-256"):
                publish(self.db, self.sha)
        self.assertNotIn(("private", "history/active.json"), fake.objects)

    def test_publish_rejects_non_descendant_checkpoint(self):
        fake = FakeS3(self.zip_sha256)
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

    def test_unreferenced_immutable_generation_is_reused_without_overwriting(self):
        from src.nav_history.private_store import verify_source_database
        manifest = verify_source_database(self.db, self.sha)
        prefix = "history"
        key = f"{prefix}/generations/{self.sha}/{manifest['database_sha256']}.sqlite"
        fake = FakeS3(self.zip_sha256)
        original = self.db.read_bytes()
        fake.objects[("private", key)] = original
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with mock.patch.object(fake, "put_object", wraps=fake.put_object) as writes:
                published = publish(self.db, self.sha)
        self.assertTrue(published["storage_reused"])
        self.assertEqual(fake.objects[("private", key)], original)
        self.assertFalse([
            call for call in writes.call_args_list
            if call.kwargs.get("Key", "").endswith(".sqlite")
        ])

    def test_corrupt_unreferenced_immutable_generation_is_never_overwritten(self):
        from src.nav_history.private_store import verify_source_database
        manifest = verify_source_database(self.db, self.sha)
        key = f"history/generations/{self.sha}/{manifest['database_sha256']}.sqlite"
        fake = FakeS3(self.zip_sha256)
        fake.objects[("private", key)] = b"preexisting-corrupt-immutable-object"
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with self.assertRaisesRegex(ValueError, "byte size|SHA-256"):
                publish(self.db, self.sha)
        self.assertEqual(fake.objects[("private", key)],
                         b"preexisting-corrupt-immutable-object")
        self.assertNotIn(("private", "history/active.json"), fake.objects)
        self.assertNotIn(("private", "history/checkpoint.json"), fake.objects)

    def test_source_activation_cannot_be_bypassed_with_disabled_legacy_flag(self):
        fake = FakeS3()
        with mock.patch("src.nav_history.private_store.client_and_bucket",
                        return_value=(fake, "private")):
            with mock.patch.dict(__import__("os").environ,
                                 {"NAV_HISTORY_REQUIRE_CURRENT_SOURCE": "0"}):
                published = publish(self.db, self.sha)
        self.assertEqual(published["activation_status"], "pending_full_evidence")
        self.assertIn(("private", "history/checkpoint.json"), fake.objects)
        self.assertNotIn(("private", "history/active.json"), fake.objects)

    def test_corrupt_restore_preserves_existing_database(self):
        fake = FakeS3(self.zip_sha256)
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
