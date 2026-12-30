"""Stage-only evidence transfer cannot mutate service source or leak source to public image."""
from pathlib import Path


def test_private_volume_transfer_requires_registered_ssh_identity():
    text = Path(".github/workflows/aq-staging-private-evidence-volume.yml").read_text()
    assert "RAILWAY_VOLUME_SSH_PRIVATE_KEY" in text
    assert "webfactory/ssh-agent@v0.9.1" in text
    assert "No SSH keys found" not in text or "SSH identity" in text
    assert "Railway private volume inaccessible" in text


def test_transfer_is_scoped_to_existing_staging_volume_and_original_source_receipt():
    text = Path(".github/workflows/aq-staging-private-evidence-volume.yml").read_text()
    assert "66ff344a-9223-413b-b1c0-392fb7b44add" in text
    assert "8ed95478-c85a-4a7e-8665-2538d72eda3b" in text
    assert "52636543083" in text
    assert "verify_prebuilt_semantic.py" in text
    assert "/generations/$EVIDENCE_GENERATION/data" in text
    assert "PRIVATE_VOLUME_SOURCE_CHECKSUMS_VERIFIED" in text


def test_no_unsafe_deployment_source_or_public_image_writes():
    text = Path(".github/workflows/aq-staging-private-evidence-volume.yml").read_text()
    for forbidden in ("railway service source connect",
                      "railway up", "docker push", "accept-deploy",
                      "actions/upload-artifact", "nav2015-agent-mcp-private"):
        assert forbidden not in text
    assert "FOUR_PROVENANCE_CHECKED_PRIVATE_VOLUME_FILES_UPLOADED" in text
