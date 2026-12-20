"""Source-header discovery of unfamiliar tables without predefined object IDs."""
from zipfile import ZipFile

from nav_ai import source_header_catalog, source_object_discovery


def test_header_object_discovery_without_procedure_or_id_hint(tmp_path, monkeypatch):
    data = tmp_path / "input/datascrip"
    data.mkdir(parents=True)
    with ZipFile(data / "datascrip.zip", "w") as archive:
        archive.writestr("table/Table71234.txt", "OBJECT Table 71234 Custom Allocation Area\n{\n  CODE\n}\n")
        archive.writestr("codeunit/Codeunit91111.txt", "OBJECT Codeunit 91111 Allocation Handler\n{\n  CODE\n}\n")
    monkeypatch.setattr(source_object_discovery, "retrieve_universal_evidence",
                        lambda *args, **kwargs: {"status": "no_evidence", "evidence": []})
    result = source_object_discovery.discover_source_objects(
        "Custom Allocation Area", data_dir=str(tmp_path),
        object_type="Table", limit=10,
    )
    assert result["status"] == "success"
    assert len(result["objects"]) == 1
    table = result["objects"][0]
    assert table["path"] == "table/Table71234.txt"
    assert len(table["source_member_sha256"]) == 64
    assert table["evidence"][0]["source_citation"].endswith(":1")
    assert result["source_header_discovery"]
    assert source_object_discovery.discover_source_objects(
        "Allocation", data_dir=str(tmp_path), object_type="Invalid"
    )["status"] == "invalid_object_type"


def test_header_catalog_supports_model_supplied_synonyms(tmp_path):
    data = tmp_path / "input/datascrip"
    data.mkdir(parents=True)
    with ZipFile(data / "datascrip.zip", "w") as archive:
        archive.writestr("table/Table12222.txt", "OBJECT Table 12222 Storage Location\n{\n}\n")
    found = source_header_catalog.find_source_header_objects(
        "gudang", data_dir=str(tmp_path), object_type="table",
        search_variants=["storage location"],
    )
    assert len(found) == 1
    assert found[0]["object_name"] == "Storage Location"
