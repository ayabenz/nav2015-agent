"""Prepare generic quantized ONNX model for public MCP without NAV evidence.

Download only a fixed public model revision and check numerical equivalence
to the original SentenceTransformer used by the immutable NAV vector index.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil

MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
PINNED = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
EXAMPLES = [
    "How is the posting date validated?",
    "Kapan tanggal posting diperiksa?",
    "What happens if an item is blocked?",
    "Bagaimana validasi nomor seri barang?",
    "A purchase invoice line references a vendor.",
    "Jumlah penerimaan harus lebih besar dari nol.",
    "The transfer order selects a destination location.",
    "Bagaimana status persetujuan berubah?",
    "A production order has a component quantity.",
    "Apa efek assignment pada nilai field?",
    "Check whether a journal line should be posted.",
    "Prosedur memanggil procedure lain saat proses selesai.",
]


def sha(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def build(output: Path) -> dict:
    from huggingface_hub import snapshot_download
    from onnxruntime.quantization import quantize_dynamic, QuantType
    from sentence_transformers import SentenceTransformer
    from nav_ai.onnx_encoder import PublicOnnxEncoder
    import numpy as np

    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        raise ValueError("Use an empty output directory for public model generation")
    snapshot = Path(snapshot_download(
        repo_id=MODEL, revision=PINNED,
        allow_patterns=[
            "onnx/model.onnx", "config.json", "tokenizer.json",
            "tokenizer_config.json", "special_tokens_map.json",
            "sentence_bert_config.json", "modules.json",
            "1_Pooling/config.json", "model.safetensors",
        ],
    ))
    source_model = snapshot / "onnx/model.onnx"
    if not source_model.is_file() or source_model.stat().st_size <= 100_000_000:
        raise ValueError("Missing pinned original ONNX model from public encoder")
    quantized = output / "model.int8.onnx"
    quantize_dynamic(str(source_model), str(quantized),
                     weight_type=QuantType.QInt8)
    for name in ("config.json", "tokenizer.json", "tokenizer_config.json",
                 "special_tokens_map.json"):
        path = snapshot / name
        if not path.is_file():
            raise ValueError("Missing pinned public tokenizer asset: " + name)
        shutil.copyfile(path, output / name)
    manifest = {
        "model": MODEL, "revision": PINNED, "dimension": 384,
        "max_seq_length": 128, "pooling": "mean",
        "onnx_sha256": sha(quantized),
        "tokenizer_sha256": sha(output / "tokenizer.json"),
        "quantized_model_bytes": quantized.stat().st_size,
        "public_pretrained_model_only": True,
        "nav_original_source_included": False,
    }
    (output / "encoder-receipt.json").write_text(json.dumps(manifest, sort_keys=True))
    exported = PublicOnnxEncoder(PINNED, output)
    original = SentenceTransformer(MODEL, revision=PINNED,
                                   local_files_only=True,
                                   trust_remote_code=False)
    if original.max_seq_length != 128:
        raise ValueError("Original model sequence length has changed")
    gold = original.encode(EXAMPLES, batch_size=4)
    converted = exported.encode(EXAMPLES, batch_size=4)
    if converted.shape != gold.shape or converted.shape[1] != 384:
        raise ValueError("Embedding dimension changed in public ONNX conversion")
    gold_norm = gold / np.linalg.norm(gold, axis=1, keepdims=True)
    converted_norm = converted / np.linalg.norm(converted, axis=1, keepdims=True)
    cosine = (gold_norm * converted_norm).sum(axis=1)
    min_cosine = float(np.min(cosine))
    # Precision gate is independent of user questions, source or object IDs.
    if not np.isfinite(cosine).all() or min_cosine < 0.985:
        raise ValueError(f"ONNX quantization semantic parity failed: {min_cosine:.6f}")
    reference_matrix = gold_norm @ gold_norm.T
    converted_matrix = converted_norm @ converted_norm.T
    np.fill_diagonal(reference_matrix, -1)
    np.fill_diagonal(converted_matrix, -1)
    reference_winners = np.argmax(reference_matrix, axis=1)
    exported_winners = np.argmax(converted_matrix, axis=1)
    agreement = int(np.sum(reference_winners == exported_winners))
    if agreement < len(EXAMPLES) - 2:
        raise ValueError("ONNX conversion changes generic semantic nearest neighbor order")
    manifest.update({
        "parity_cases": len(EXAMPLES),
        "min_cosine_to_original_torch": round(min_cosine, 6),
        "nearest_neighbor_agreement": agreement,
        "numerically_verified": True,
    })
    (output / "encoder-receipt.json").write_text(
        json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    print(json.dumps(manifest, sort_keys=True), flush=True)
    return manifest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    build(args.out)


if __name__ == "__main__":
    main()
