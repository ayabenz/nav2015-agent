# Optional multilingual original-source retrieval

Status: experimental, **NOT ACCEPTED** for NAV Answer Quality. No production deployment.

This implementation uses `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` as an **independent candidate discovery channel** alongside the existing full-text index. It does not prove any NAV execution path, active configuration, or business conclusion.

## Controlled offline build

The following commands are for an operator with sufficient memory/disk and a local copy of the exact original NAV source and FTS index. They are not part of the default Docker/Railway image.

1. Install optional dependencies: `python -m pip install -e ".[semantic]"`.
2. Pin the audited Hugging Face model commit, e.g. `e8f8c211226b894fcb81acc59f3b34ba3efd5f42` (check the model repository before choosing a different revision).
3. Download the pinned model into the environment's local Hugging Face cache, e.g. `python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2',revision='e8f8c211226b894fcb81acc59f3b34ba3efd5f42',trust_remote_code=False)"`.
4. From the same environment, after creating the exact `source_body.db` from the original archive, run `python -m nav_ai.source_semantic_index --body-index data/search/datascrip/source_body.db --output data/search/datascrip/source_semantic.db --model-revision e8f8c211226b894fcb81acc59f3b34ba3efd5f42`.
5. For query-time semantic retrieval, the serving process must have the same pinned model already cached locally and the validated `source_semantic.db` next to its exact `source_body.db`. Without either prerequisite the tool reports degraded semantic availability and FTS remains operational.

Do not copy a sidecar across independently rebuilt `source_body.db` files; even if source ZIP bytes match, index generation identity must match. Do not modify `datascrip` or production to enable it without explicit authorization.

## Evidence and evaluation boundaries

- The sidecar includes source archive identity, exact body-index digest, unit and vector coverage, model ID and pinned model revision. Schema v3 indexes up to six distributed source-text windows per procedure because the model has a limited token window; long procedures requiring more windows are explicitly flagged as partially covered. Retrieval-only normalization splits CamelCase and removes C/AL punctuation without fabricating business synonyms; source identity and claims must still be checked against original C/AL. Never label a truncated semantic index exhaustive.
- A nearest-neighbor hit is a hypothesis, not a verified NAV business answer. Final candidates must be reread from original source and then investigated with CFG, data-flow, CALL graph and claim verification tools.
- Synthetic stub-encoder tests prove serialization, long-procedure chunking, coverage disclosure, gating and source-attestation contracts only. They do **not** measure multilingual recall. Real-model original-source v2 smoke passed in [run #52537617155](https://github.com/ayabenz/nav2015-agent/actions/runs/52537617155): 16 original source objects, 146 indexed units, 196 embedding windows, 10 source-attested hybrid results. The matched development query already yielded 10 FTS-only results, so **zero incremental semantic-only results** were demonstrated by this probe. It does not establish multilingual retrieval improvement or answer correctness. The measured 0.123-second hybrid query on 146 units is not a full-corpus latency benchmark.
- Before staging adoption, perform a measured real-model comparison of FTS-only versus hybrid on independently sealed **unseen** cross-domain NAV questions; record target recall@k, precision, answer correctness, abstention, unsupported-claim rate, resource usage, and exact model/source fingerprints.
- The default Dockerfile intentionally does not download a model or build vector indexes. Hardened rebuild is unnecessary.

## Independent semantic hypotheses and comparison

Lexical top-k can contain only common source matches, so the MCP body retrieval response separately exposes `semantic_hypotheses`: up to ten distinct, independently source-attested semantic-only candidate identities. These are additional investigation leads, **not** confirmed NAV statements or causal answers. The model controls its own tool iteration and may inspect candidates with original-source, CFG, data-flow and CALL-graph tools.

The opt-in real-model smoke now compares lexical-only results, hybrid top-k results and the independent semantic channel for three development queries on a bounded 32-original-object subset. Result identity changes or additional candidates **do not establish retrieval precision, recall or semantic answer correctness** without source-verified, independently sealed expected targets. Do not count development probes toward untouched holdout acceptance.
