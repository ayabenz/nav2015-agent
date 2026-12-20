"""WMS Location master-data question, without conflating NAV source and live rows.

Static NAV source can prove the Location schema and usage, but cannot enumerate
the company's configured warehouses. Never turn literal source codes into
claims about active installations.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from zipfile import ZipFile

_LOCATION = "table/Table14.txt"
_FIELD_RE = re.compile(r"\{\s*(\d+)\s*;\s*;\s*([^;\r\n]+?)\s*;\s*([^;\r\n]+)", re.I)
_FIELDS = ("Code", "Name", "Directed Put-away and Pick", "Require Receive",
           "Require Shipment", "Require Pick", "Require Put-away", "Bin Mandatory")


def inspect_wms_locations(company: str = "datascrip", data_dir: str = "data") -> dict:
    """Return source-backed WMS capability, but never an invented warehouse list."""
    if company.casefold() != "datascrip":
        return {"status": "unsupported_company", "warehouse_list_verified": False,
                "locations": [], "runtime_verified": False}
    path = Path(data_dir) / "input/datascrip/datascrip.zip"
    if not path.is_file():
        return {"status": "source_unavailable", "warehouse_list_verified": False,
                "locations": [], "runtime_verified": False,
                "reason": "original_nav_source_archive_missing"}
    with ZipFile(path) as archive:
        info = archive.getinfo(_LOCATION)
        if info.file_size > 4 * 1024 * 1024:
            raise ValueError("Location table source exceeds inspection budget")
        raw = archive.read(_LOCATION)
    source = raw.decode("utf-8-sig", errors="replace")
    lines = source.splitlines()
    found = {}
    for index, line in enumerate(lines, 1):
        match = _FIELD_RE.search(line)
        if match:
            field = match.group(2).strip()
            if field in _FIELDS:
                found[field] = {"field_id": int(match.group(1)),
                                "type": match.group(3).strip(),
                                "source_line": index,
                                "source_path": _LOCATION}
    if "Code" not in found or "Directed Put-away and Pick" not in found:
        return {"status": "schema_incomplete", "warehouse_list_verified": False,
                "locations": [], "runtime_verified": False,
                "schema_fields_found": sorted(found)}
    return {
        "status": "master_data_required",
        "answer": ("Source NAV Datascrip menunjukkan WMS dikonfigurasi pada Table 14 "
                   "(Location), termasuk field Directed Put-away and Pick. "
                   "Namun arsip ini berisi definisi kode, bukan record Location "
                   "yang terisi. Daftar nama/kode gudang yang sudah memakai WMS "
                   "tidak dapat diverifikasi tanpa data master Location aktual."),
        "warehouse_list_verified": False,
        "locations": [],
        "runtime_verified": False,
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "schema_fields": found,
        "source_citation": "datascrip.zip!/table/Table14.txt",
        "data_needed": {
            "table": "Location",
            "table_id": 14,
            "columns": ["Code", "Name", "Directed Put-away and Pick",
                        "Require Receive", "Require Shipment",
                        "Require Pick", "Require Put-away"],
            "criteria": ("For advanced WMS configuration filter 'Directed Put-away and Pick' "
                         "= TRUE; for any warehouse feature consider Receive/Shipment/Pick/Put-away "
                         "individually. Never claim all warehouses with warehouse functionality "
                         "use advanced WMS."),
            "source": "NAV database or authenticated read-only export of Table 14 rows",
        },
        "limitation": "No live NAV SQL/Location records connected; no runtime warehouse list.",
    }
