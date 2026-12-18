from __future__ import annotations

import csv
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .parser import parse_file, parse_zip, PARSER_VERSION


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _object_key(obj: dict[str, Any]) -> str:
    meta = obj["object"]
    return f'{meta["type"]}:{int(meta["id"])}'


def _write_outputs(output_dir: Path, inventory: dict[str, Any], manifest: dict[str, Any]) -> None:
    objects = inventory["objects"]
    (output_dir / "inventory.json").write_text(
        json.dumps(inventory, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    with (output_dir / "inventory.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=[
            "object_type", "object_id", "object_name", "modified", "date",
            "version_list", "field_count", "key_count", "control_count", "action_count",
            "procedure_count", "variable_count", "trigger_count", "dependency_count",
            "source_file", "sha256",
        ])
        writer.writeheader()
        for obj in objects:
            o, s = obj["object"], obj["source"]
            writer.writerow({
                "object_type": o["type"], "object_id": o["id"], "object_name": o["name"],
                "modified": o["modified"], "date": o["date"], "version_list": o["version_list"],
                "field_count": len(obj["fields"]), "key_count": len(obj["keys"]),
                "control_count": len(obj["controls"]), "action_count": len(obj.get("actions", [])),
                "procedure_count": len(obj["procedures"]), "variable_count": len(obj.get("variables", [])),
                "trigger_count": len(obj["triggers"]), "dependency_count": len(obj.get("dependencies", [])),
                "source_file": s["file"], "sha256": s["sha256"],
            })
    with (output_dir / "dependencies.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=[
            "source_type", "source_id", "source_name", "target_type", "target_id",
            "evidence_kind", "evidence_lines", "confidence",
        ])
        writer.writeheader()
        for obj in objects:
            for dep in obj.get("dependencies", []):
                writer.writerow({
                    "source_type": obj["object"]["type"], "source_id": obj["object"]["id"],
                    "source_name": obj["object"]["name"], "target_type": dep["object_type"],
                    "target_id": dep["object_id"], "evidence_kind": ";".join(dep.get("evidence_kind", [])),
                    "evidence_lines": ";".join(str(x) for x in dep.get("evidence", [])),
                    "confidence": dep.get("confidence", "static"),
                })
    with (output_dir / "symbols.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=[
            "object_type", "object_id", "object_name", "symbol_type", "symbol_name",
            "signature", "line_start", "line_end", "is_local",
        ])
        writer.writeheader()
        for obj in objects:
            o = obj["object"]
            for proc in obj.get("procedures", []):
                writer.writerow({
                    "object_type": o["type"], "object_id": o["id"], "object_name": o["name"],
                    "symbol_type": "procedure", "symbol_name": proc["name"],
                    "signature": proc["signature"], "line_start": proc["line_start"],
                    "line_end": proc["line_end"], "is_local": proc["local"],
                })
            for var in obj.get("variables", []):
                writer.writerow({
                    "object_type": o["type"], "object_id": o["id"], "object_name": o["name"],
                    "symbol_type": "variable", "symbol_name": var["name"],
                    "signature": var["data_type"], "line_start": var["line"],
                    "line_end": var["line"], "is_local": "",
                })
    (output_dir / "run_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def ingest_directory(
    input_dir: Path,
    output_dir: Path,
    snapshots_dir: Path,
    mode: str = "incremental",
) -> dict[str, Any]:
    """Ingest NAV exports incrementally by source-file hash.

    Unchanged files reuse their prior parsed objects. Changed/new files are parsed;
    objects no longer present in the current export are removed from the active
    inventory while their immutable snapshots remain on disk. A parser-version
    change automatically invalidates the cache. ZIP files are currently the
    smallest cache unit: changing a ZIP reparses its TXT members.
    """
    if mode not in {"incremental", "full"}:
        raise ValueError("mode must be 'incremental' or 'full'")
    input_dir = input_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    snapshots_dir.mkdir(parents=True, exist_ok=True)
    inventory_path = output_dir / "inventory.json"
    manifest_path = output_dir / "run_manifest.json"

    previous_inventory: dict[str, Any] = {}
    previous_manifest: dict[str, Any] = {}
    if inventory_path.exists() and manifest_path.exists():
        previous_inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
        previous_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    cache_compatible = (
        mode == "incremental"
        and previous_manifest.get("schema_version") == "2.0"
        and previous_manifest.get("parser_version") == PARSER_VERSION
        and previous_inventory.get("schema_version") == "1.0"
    )
    old_files = {item["file"]: item for item in previous_manifest.get("files", [])}
    old_by_file: dict[str, list[dict[str, Any]]] = {}
    for obj in previous_inventory.get("objects", []):
        old_by_file.setdefault(obj.get("source", {}).get("file", ""), []).append(obj)

    def collect_paths(root: Path) -> list[Path]:
        if root.is_file():
            return [root] if root.suffix.lower() in (".txt", ".zip") else []
        if root.is_dir():
            return sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in (".txt", ".zip"))
        return []

    paths = collect_paths(input_dir)
    if not paths:
        raise FileNotFoundError(f"No .txt or .zip files found under {input_dir}")

    objects: list[dict[str, Any]] = []
    manifest_files: list[dict[str, Any]] = []
    reused_files: list[str] = []
    parsed_files: list[str] = []
    current_files: set[str] = set()

    for path in paths:
        relative = str(path.relative_to(input_dir)) if input_dir.is_dir() else path.name
        current_files.add(relative)
        source_hash = sha256_file(path)
        unchanged = (
            cache_compatible
            and relative in old_files
            and old_files[relative].get("sha256") == source_hash
        )
        if unchanged:
            file_objects = old_by_file.get(relative, [])
            objects.extend(file_objects)
            reused_files.append(relative)
            old_entry = dict(old_files[relative])
            old_entry["snapshot"] = old_entry.get("snapshot", "")
            manifest_files.append(old_entry)
            continue

        parsed_objects = parse_zip(path) if path.suffix.lower() == ".zip" else [parse_file(path)]
        parsed_files.append(relative)
        # Keep the archive open for all member snapshots. Previous behavior
        # reopened and parsed the ZIP central directory per member, which
        # scales poorly when a full source export contains thousands of files.
        from contextlib import nullcontext
        import zipfile
        archive_context = zipfile.ZipFile(path) if path.suffix.lower() == ".zip" else nullcontext(None)
        with archive_context as archive:
            for parsed in parsed_objects:
                object_source = parsed.setdefault("source", {})
                object_source["file"] = relative
                object_source["original_path"] = str(path)
                member_hash = object_source.get("member_sha256") or source_hash
                snapshot = snapshots_dir / member_hash[:16] / (
                    Path(object_source.get("zip_member", path.name)).name
                )
                snapshot.parent.mkdir(parents=True, exist_ok=True)
                if not snapshot.exists():
                    member = object_source.get("zip_member")
                    if archive is not None and member:
                        snapshot.write_bytes(archive.read(member))
                    else:
                        shutil.copy2(path, snapshot)
                object_source["snapshot_path"] = str(snapshot)
                objects.append(parsed)
        manifest_files.append({
            "file": relative,
            "sha256": source_hash,
            "bytes": path.stat().st_size,
            "snapshot": "",
            "object_count": len(parsed_objects),
        })

    seen: set[str] = set()
    for obj in objects:
        key = _object_key(obj)
        if key in seen:
            raise ValueError(f"Duplicate object in input: {key}. Use one authoritative export per object.")
        seen.add(key)

    old_objects = {_object_key(obj): obj for obj in previous_inventory.get("objects", [])}
    new_objects = {_object_key(obj): obj for obj in objects}
    added = sorted(set(new_objects) - set(old_objects))
    removed = sorted(set(old_objects) - set(new_objects))
    changed = sorted(
        key for key in set(old_objects) & set(new_objects)
        if old_objects[key].get("source", {}).get("sha256") != new_objects[key].get("source", {}).get("sha256")
    )
    unchanged_objects = sorted(set(new_objects) & set(old_objects) - set(changed))

    inventory = {
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "parser_version": PARSER_VERSION,
        "object_count": len(objects),
        "objects": objects,
    }
    manifest = {
        "schema_version": "2.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "parser_version": PARSER_VERSION,
        "mode": mode,
        "cache_compatible": cache_compatible,
        "input_directory": str(input_dir),
        "files": manifest_files,
        "summary": {
            "total_objects": len(objects),
            "added_objects": added,
            "changed_objects": changed,
            "removed_objects": removed,
            "unchanged_objects": unchanged_objects,
            "reused_files": sorted(reused_files),
            "parsed_files": sorted(parsed_files),
            "removed_files": sorted(set(old_files) - current_files),
        },
    }
    _write_outputs(output_dir, inventory, manifest)
    return {
        **inventory,
        "incremental": manifest["summary"],
        "mode": mode,
        "cache_compatible": cache_compatible,
    }
