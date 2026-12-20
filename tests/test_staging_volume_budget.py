import importlib.util
from pathlib import Path


MOD=Path(__file__).resolve().parents[1] / "scripts/workflows/verify_staging_volume_budget.py"
spec=importlib.util.spec_from_file_location("volume_budget",MOD)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_capacity_checks_real_file_bytes_not_zip_size(tmp_path):
    src=tmp_path/"data/input/datascrip";src.mkdir(parents=True)
    (src/"datascrip.zip").write_bytes(b"x"*100)
    dep=tmp_path/"data/depgraph/datascrip";dep.mkdir(parents=True)
    for f in ("depgraph.db","depgraph_manifest.json"):(dep/f).write_bytes(b"x"*10)
    idx=tmp_path/"data/search/datascrip";idx.mkdir(parents=True)
    for f in ("search.db","knowledge_index_manifest.json"):(idx/f).write_bytes(b"x"*10)
    native=tmp_path/"knowledge/native-candidates";native.mkdir(parents=True)
    (native/"catalog.sqlite").write_bytes(b"x"*200)
    bpr=tmp_path/"reports/datascrip/business_process/verified_aggregate_bpr";bpr.mkdir(parents=True)
    (bpr/"receipt.json").write_bytes(b"x"*50)
    assert module.capacity(tmp_path,volume_bytes=1000,reserved=100)["expanded_bytes"]==390
    assert module.capacity(tmp_path,volume_bytes=400,reserved=100)["fits"] is False
