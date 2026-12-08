import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts.package_nav_source_bundle import build_bundle


class PackageNavSourceBundleTests(unittest.TestCase):
    def test_preserves_per_object_source_layout_and_adds_verified_indexes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_zip = root / "source.zip"
            cache_dir = root / "cache"
            object_path = cache_dir / "objects" / "Codeunit" / "90" / "Codeunit90.txt"
            object_path.parent.mkdir(parents=True)
            object_payload = b"OBJECT Codeunit 90 Purch.-Post\\nBEGIN\\nEND.\\n"
            object_path.write_bytes(object_payload)
            original_object = b"OBJECT Codeunit 90 Purch.-Post\\nBEGIN\\nEND.\\n"
            original_table = b"OBJECT Table 36 Sales Header\\nBEGIN\\nEND.\\n"

            with zipfile.ZipFile(source_zip, "w", zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("codeunit/Codeunit90.txt", original_object)
                archive.writestr("table/Table36.txt", original_table)

            source_sha = hashlib.sha256(source_zip.read_bytes()).hexdigest()
            manifest = {
                "schema_version": 2,
                "cache_kind": "nav-source-object-snapshot",
                "source_sha256": source_sha,
                "source_commit_sha": "abc123",
                "complete": True,
                "object_count": 1,
                "object_counts_by_type": {"Codeunit": 1},
                "objects": [{
                    "type": "Codeunit",
                    "id": 90,
                    "name": "Purch.-Post",
                    "path": "objects/Codeunit/90/Codeunit90.txt",
                    "source_member": "codeunit/Codeunit90.txt",
                    "source_line": 1,
                    "size_bytes": len(object_payload),
                    "sha256": hashlib.sha256(object_payload).hexdigest(),
                }],
            }
            (cache_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

            output_zip = root / "dist" / "bundle.zip"
            result = build_bundle(source_zip, cache_dir, output_zip, "def456")

            self.assertEqual(result["object_count"], 1)
            with zipfile.ZipFile(output_zip) as bundle:
                self.assertEqual(bundle.read("codeunit/Codeunit90.txt"), original_object)
                self.assertEqual(bundle.read("table/Table36.txt"), original_table)
                self.assertEqual(bundle.read("objects/Codeunit/90/Codeunit90.txt"), object_payload)
                bundled_manifest = json.loads(bundle.read("indexes/manifest.json"))
                self.assertEqual(bundled_manifest["object_count"], 1)
                self.assertEqual(bundle.testzip(), None)

    def test_rejects_source_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_zip = root / "source.zip"
            with zipfile.ZipFile(source_zip, "w") as archive:
                archive.writestr("codeunit/Codeunit90.txt", "source")
            cache_dir = root / "cache"
            cache_dir.mkdir()
            (cache_dir / "manifest.json").write_text(json.dumps({
                "schema_version": 2,
                "cache_kind": "nav-source-object-snapshot",
                "source_sha256": "0" * 64,
                "complete": True,
                "object_count": 1,
                "objects": [],
            }), encoding="utf-8")
            with self.assertRaises(ValueError):
                build_bundle(source_zip, cache_dir, root / "bundle.zip")


if __name__ == "__main__":
    unittest.main()
