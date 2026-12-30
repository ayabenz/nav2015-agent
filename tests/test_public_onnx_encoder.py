"""Source-free inference backend must not weaken provenance or restore PyTorch."""
from pathlib import Path
import pytest

from nav_ai import source_semantic_index as semantic


def test_onnx_backend_requires_explicit_pinned_model_dir(monkeypatch):
    monkeypatch.setenv("NAV_SEMANTIC_ENCODER_BACKEND", "onnx")
    monkeypatch.delenv("NAV_SEMANTIC_ENCODER_DIR", raising=False)
    semantic._load_encoder.cache_clear()
    try:
        with pytest.raises(ValueError, match="NAV_SEMANTIC_ENCODER_DIR"):
            semantic._load_encoder("e8f8c211226b894fcb81acc59f3b34ba3efd5f42")
    finally:
        semantic._load_encoder.cache_clear()


def test_unknown_inference_backend_fails_closed(monkeypatch):
    monkeypatch.setenv("NAV_SEMANTIC_ENCODER_BACKEND", "remote_service")
    semantic._load_encoder.cache_clear()
    try:
        with pytest.raises(ValueError, match="Unknown multilingual encoder backend"):
            semantic._load_encoder("e8f8c211226b894fcb81acc59f3b34ba3efd5f42")
    finally:
        semantic._load_encoder.cache_clear()


def test_public_onnx_dockerfile_has_no_torch_download_or_private_source():
    content = Path("Dockerfile.public.onnx").read_text()
    assert "COPY onnx_encoder/" in content
    assert 'NAV_SEMANTIC_ENCODER_BACKEND=onnx' in content
    assert "onnxruntime==" in content
    for forbidden in (
        "torch==", "sentence-transformers==", "snapshot_download",
        "COPY data/", "COPY reports/", "COPY knowledge/",
        "COPY . ./", "build_source_body_index",
    ):
        assert forbidden not in content


def test_public_onnx_workflow_requires_independent_parity_and_free_plan_limits():
    content = Path(".github/workflows/aq-public-mcp-onnx.yml").read_text()
    assert "build_public_onnx_encoder.py" in content
    assert "min_cosine_to_original_torch" in content
    assert "numerically_verified" in content
    assert "4000000000" in content
    assert "--memory 512m --memory-swap 512m" in content
    assert "PRIVATE_EVIDENCE_NOT_READY" in content
    assert "docker push" in content
    assert "nav2015-agent-mcp-private" not in content
    assert "railway service source connect" not in content

def test_onnx_export_uses_declared_immutable_revision():
    builder = Path("scripts/workflows/build_public_onnx_encoder.py").read_text()
    assert "PINNED = " in builder
    assert "revision=PINNED" in builder
    assert "revision=PINN," not in builder

def test_onnx_auxiliary_inputs_have_defined_generic_values():
    source = Path("src/nav_ai/onnx_encoder.py").read_text()
    assert 'inputs["token_type_ids"] = np.zeros_like(inputs["input_ids"])' in source
    assert 'inputs["position_ids"] = np.broadcast_to(' in source
    assert '"Missing required ONNX transformer inputs: "' in source


def test_onnx_runtime_uses_direct_tokenizer_and_bounded_memory_session():
    backend = Path("src/nav_ai/onnx_encoder.py").read_text()
    assert "from tokenizers import Tokenizer" in backend
    assert "AutoTokenizer" not in backend
    assert "options.enable_cpu_mem_arena = False" in backend
    assert "options.enable_mem_pattern = False" in backend
    assert "enable_truncation(max_length=self._length)" in backend
    assert "enable_padding(" in backend
    docker = Path("Dockerfile.public.onnx").read_text()
    assert "tokenizers==0.23.3" in docker
    assert "transformers==" not in docker

