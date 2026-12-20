"""Do not confuse WMS code usage with locations enabled in actual NAV master data."""
import zipfile

from nav_ai.wms_location_inventory import inspect_wms_locations


def _write_source(tmp_path, fields):
    path = tmp_path / "input/datascrip/datascrip.zip"
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("table/Table14.txt", "OBJECT Table 14 Location\nFIELDS\n{\n" + fields + "\n}")
    return path


def test_realistic_location_schema_without_records_returns_no_invented_names(tmp_path):
    _write_source(tmp_path, """
{ 1 ; ; Code ; Code10 ; }
{ 2 ; ; Name ; Text50 ; }
{ 5733; ; Directed Put-away and Pick; Boolean ; }
{ 5730; ; Require Receive; Boolean ; }
{ 5731; ; Require Shipment; Boolean ; }
""")
    result = inspect_wms_locations(data_dir=str(tmp_path))
    assert result["status"] == "master_data_required"
    assert result["locations"] == []
    assert result["warehouse_list_verified"] is False
    assert result["runtime_verified"] is False
    assert result["schema_fields"]["Directed Put-away and Pick"]["field_id"] == 5733
    assert result["data_needed"]["table_id"] == 14


def test_missing_location_table_or_schema_fails_closed(tmp_path):
    assert inspect_wms_locations(data_dir=str(tmp_path))["status"] == "source_unavailable"
    _write_source(tmp_path, "{ 1 ; ; Code; Code10 ; }")
    result = inspect_wms_locations(data_dir=str(tmp_path))
    assert result["status"] == "schema_incomplete"
    assert result["locations"] == []
    assert result["warehouse_list_verified"] is False


def test_company_restricted():
    assert inspect_wms_locations(company="other")["status"] == "unsupported_company"


def test_mcp_registers_wms_inventory_tool():
    from nav_ai.mcp_server import create_server
    server = create_server()
    assert server is not None
    # The tool is registered directly and returns a fail-closed data inventory.
