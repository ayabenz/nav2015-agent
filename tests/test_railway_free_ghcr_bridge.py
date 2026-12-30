"""Contract for Railway Free GHCR private staging bridge; no production mutations."""
from pathlib import Path

WORKFLOW = Path(".github/workflows/aq-ghcr-free-staging-bridge.yml")


def test_private_ghcr_image_never_published_or_connected_to_railway():
    text = WORKFLOW.read_text(encoding="utf-8")
    assert "PRIVATE_IMAGE: ghcr.io/ayabenz/nav2015-agent-mcp-private@sha256:" in text
    assert "docker pull \"$PRIVATE_IMAGE\"" in text
    assert "docker export \"$cid\"" in text
    assert "SOURCE_MUTATION_CLI=FORBIDDEN" in text
    assert "railway service source connect" not in text
    assert "docker push" not in text
    assert "visibility public" not in text
    assert "docker/build-push-action" not in text
    assert "actions/upload-artifact" not in text


def test_deploy_is_explicit_staging_and_uses_local_source_upload():
    text = WORKFLOW.read_text(encoding="utf-8")
    assert "workflow_dispatch:" in text
    assert "deploy_staging:" in text
    assert "default: false" in text
    assert "github.event_name == 'workflow_dispatch' && inputs.deploy_staging" in text
    assert "railway up \"$RUNNER_TEMP/ghcr-free-staging\"" in text
    assert '--environment "$STAGING_ENVIRONMENT_ID"' in text
    assert '--service "$SERVICE_ID" --ci' in text
    assert "RAILWAY_STAGING_TOKEN" in text
    assert "RAILWAY_API_TOKEN" not in text


def test_memory_preflight_and_source_provenance_before_upload():
    text = WORKFLOW.read_text(encoding="utf-8")
    assert "--memory 512m --memory-swap 512m" in text
    assert "verify_prebuilt_semantic.py" in text
    assert "PRODUCER_SHA:" in text
    assert "docker image inspect" in text
    assert "rootfs.tar.gz" in text
    assert 'printf "rootfs.tar.gz' not in text
    assert "SOURCE_MUTATION_CLI=FORBIDDEN" in text
    assert "aq_verify_remote_semantic.py" in text
