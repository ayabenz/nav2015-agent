"""Guard against accidentally promoting unverified graph bytes to deployment."""
from pathlib import Path


def test_promotion_requires_successful_source_workflow_and_current_archive():
    workflow = (Path(__file__).resolve().parents[1]
                / ".github/workflows/promote-datascrip-verified-graph.yml").read_text()
    assert "workflow_dispatch:" in workflow
    assert "run.name !== 'Datascrip Graph Validation Batch'" in workflow
    assert "run.conclusion !== 'success'" in workflow
    assert "run.head_branch !== 'datascrip'" in workflow
    assert "record.get('source_zip_sha256') != expected" in workflow
    assert "digest(source) != expected" in workflow
    assert "record.get('graph_sha256') != digest(graph)" in workflow
    assert "PRAGMA integrity_check" in workflow
    assert "git add -f data/depgraph/datascrip/depgraph.db data/depgraph/datascrip/depgraph_manifest.json" in workflow
    assert "git rebase origin/datascrip" in workflow\n    assert "git push origin HEAD:datascrip" in workflow
    assert "ci/graph-promotion-batch.json" in workflow\n    assert "  workflow_dispatch:" in workflow
