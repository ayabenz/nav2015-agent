"""Small, source-free ONNX encoder for pinned multilingual NAV semantic discovery.

Produces 384-d mean pooled vectors compatible with the source index, subject to
independent numerical parity checks. No NAV data or runtime model downloads.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path


def _digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _mean_pool(last_hidden_state, attention_mask):
    import numpy as np
    state = np.asarray(last_hidden_state, dtype=np.float32)
    mask = np.asarray(attention_mask, dtype=np.float32)
    if state.ndim != 3 or mask.shape != state.shape[:2]:
        raise ValueError("ONNX encoder returned unexpected token shape")
    totals = (state * mask[:, :, None]).sum(axis=1)
    counts = mask.sum(axis=1)[:, None]
    if not np.all(counts > 0):
        raise ValueError("ONNX encoder returned no visible tokens")
    return totals / counts


class PublicOnnxEncoder:
    def __init__(self, revision: str, directory: str | os.PathLike):
        from onnxruntime import InferenceSession, SessionOptions, ExecutionMode, GraphOptimizationLevel
        from tokenizers import Tokenizer

        root = Path(directory).resolve(strict=True)
        meta = json.loads((root / "encoder-receipt.json").read_text(encoding="utf-8"))
        if (meta.get("model") !=
                "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
                or meta.get("revision") != revision
                or meta.get("pooling") != "mean"
                or meta.get("dimension") != 384
                or meta.get("max_seq_length") != 128):
            raise ValueError("ONNX runtime model is not the original pinned encoder")
        model = root / "model.int8.onnx"
        tokenizer_file = root / "tokenizer.json"
        for name, path in (("onnx_sha256", model),
                           ("tokenizer_sha256", tokenizer_file)):
            if not path.is_file() or meta.get(name) != _digest(path):
                raise ValueError("Public multilingual ONNX asset SHA-256 mismatch: " + name)
        options = SessionOptions()
        options.intra_op_num_threads = 1
        options.inter_op_num_threads = 1
        options.enable_cpu_mem_arena = False
        options.enable_mem_pattern = False
        options.execution_mode = ExecutionMode.ORT_SEQUENTIAL
        options.graph_optimization_level = GraphOptimizationLevel.ORT_ENABLE_BASIC
        self._session = InferenceSession(str(model), sess_options=options,
                                         providers=["CPUExecutionProvider"])
        # Direct Rust-backed tokenizer avoids importing the hundreds of MB
        # transformer training/inference framework in a 512 MiB service.
        self._tokenizer = Tokenizer.from_file(str(tokenizer_file))
        special_file = root / "special_tokens_map.json"
        if not special_file.is_file():
            raise ValueError("Original pinned tokenizer special-tokens metadata missing")
        special = json.loads(special_file.read_text(encoding="utf-8"))
        padding = special.get("pad_token")
        if isinstance(padding, dict):
            padding = padding.get("content")
        if not isinstance(padding, str):
            raise ValueError("Pinned tokenizer has no declared padding token")
        pad_id = self._tokenizer.token_to_id(padding)
        if pad_id is None:
            raise ValueError("Pinned padding token is missing in tokenizer vocabulary")
        self._length = 128
        self._tokenizer.enable_truncation(max_length=self._length)
        self._tokenizer.enable_padding(pad_id=pad_id, pad_token=padding,
                                       pad_type_id=0, direction="right")
        self._input_names = {item.name for item in self._session.get_inputs()}

    def encode(self, texts, batch_size=32, show_progress_bar=False):
        import numpy as np
        if isinstance(texts, str):
            texts = [texts]
        if not isinstance(texts, (tuple, list)) or not texts:
            raise ValueError("Expected at least one semantic query")
        output = []
        # Tight batch cap avoids exceeding 512 MiB service RAM.
        batch = max(1, min(int(batch_size), 4))
        for i in range(0, len(texts), batch):
            encoded = self._tokenizer.encode_batch(
                list(texts[i:i+batch]), add_special_tokens=True)
            encoded_columns = {
                "input_ids": np.asarray([item.ids for item in encoded],
                                        dtype=np.int64),
                "attention_mask": np.asarray(
                    [item.attention_mask for item in encoded], dtype=np.int64),
                "token_type_ids": np.asarray(
                    [item.type_ids for item in encoded], dtype=np.int64),
            }
            inputs = {
                key: value for key, value in encoded_columns.items()
                if key in self._input_names
            }
            missing = self._input_names.difference(inputs)
            if "token_type_ids" in missing and "input_ids" in inputs:
                inputs["token_type_ids"] = np.zeros_like(inputs["input_ids"])
            if "position_ids" in missing and "input_ids" in inputs:
                shape = inputs["input_ids"].shape
                inputs["position_ids"] = np.broadcast_to(
                    np.arange(shape[1], dtype=np.int64), shape).copy()
            missing = self._input_names.difference(inputs)
            if missing:
                raise ValueError(
                    "Missing required ONNX transformer inputs: "
                    + ", ".join(sorted(missing)))
            hidden = self._session.run(None, inputs)[0]
            pooled = _mean_pool(hidden, encoded_columns["attention_mask"])
            if pooled.shape != (len(texts[i:i+batch]), 384):
                raise ValueError("ONNX embedding dimension mismatch")
            output.extend(pooled)
        return np.asarray(output, dtype=np.float32)
