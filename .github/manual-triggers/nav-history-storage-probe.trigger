request: isolated Railway staging S3 read-only probe; no artifacts uploaded
schema: virtual or virtual-host
sequence: 7

request: focused storage retention and strict staging namespace regression
scope: tests/test_nav_history_private_store.py + readonly Railway private bucket probe
sequence: storage-optimization-3

request: final P0 universal impact integrity, dependency digest, proof-bound P1-P5 planner tests
scope: tests/test_nav_universal_pipeline.py and tests/test_nav_history_private_store.py
model_spend: no Gemini/Vertex
sequence: universal-p0p6-regression-20270101

request: P1 opt-in Extended per-object extraction cache + P0-P6 source impact regression
scope: tests/test_nav_extended_unit_cache.py; tests/test_nav_universal_pipeline.py; tests/test_nav_history_private_store.py
paid_ai: no
sequence: universal-incremental-extended-20270101-01

request: P2 Global Analysis opt-in per-object cache regression, P1 Extended and P0 impact
scope: tests/test_nav_global_unit_cache.py; tests/test_nav_extended_unit_cache.py; tests/test_nav_universal_pipeline.py
paid_ai: disabled, no Hardened rebuild
sequence: universal-incremental-global-20270101-01

request: final focused P0-P6 test including NAV Test coverage, knowledge generation and current evidence gate
scope: tests/test_nav_universal_pipeline.py tests/test_nav_extended_unit_cache.py tests/test_nav_global_unit_cache.py tests/test_nav_history_private_store.py
paid_ai: disabled; no Hardened or full NAV tests
sequence: universal-p0-p6-final-focused-20270101-01

request: producer parity original NAV fixtures cold vs unit cache cold/warm, old/new depgraph regression
scope: tests/test_nav_unit_producer_parity.py + related focused contract tests
paid_ai: disabled, Hardened: no rebuild
sequence: parity-producer-20270101-01

request: parity of real NAV event publish/subscriber cross-object and validated legacy-by-default manually gated producer integration
scope: tests/test_nav_unit_producer_parity.py and tests/test_nav_incremental_workflow_contract.py plus related focused tests
paid_ai: disabled
sequence: incremental-integration-20270101-02

request: isolated feature flag producer full-versus-unit parity including cross-object event linking, canonical cache nonpollution, downstream dispatch blocked
scope: four targeted cache/parity/workflow tests plus source impact and private storage
model_spend: no Gemini/Vertex; Hardened: no
sequence: safe-unit-mode-20270101-03

request: final YAML parse + isolated experimental cache artifact, per-object parity on Extended and Global cross-object subscriber/publisher, full targeted regression
scope: test_nav_incremental_workflow_contract.py; test_nav_unit_producer_parity.py; test_nav_universal_pipeline.py; cache tests
paid_ai: no
sequence: incremental-experimental-isolation-final-20270101

request: P9 selective knowledge with independently attested paired dependency graph; P10 source coverage selector; P11 complete current generation gate; P12 two synthetic ZIP versions
scope: tests/test_nav_universal_pipeline.py; tests/test_nav_p12_incremental_e2e.py and relevant existing cache/probe cases
paid_ai: no; full Hardened rebuild: no
sequence: incremental-p9-p12-20270101-01

request: P12 root cause identity casing normalisation after failed 53099810952
scope: test_nav_universal_pipeline.py, test_nav_p12_incremental_e2e.py, source history; no full Hardened
model_spend: no Gemini/Vertex
sequence: p12-object-identity-normalization-20270101-02

request: P9-P12 final CLI integration with src object identity stable, verify staged generation using two synthetic ZIP versions, validate NAV Test selector CLI
scope: test_nav_universal_pipeline.py and test_nav_p12_incremental_e2e.py, private-store tests only
paid_ai: disabled
sequence: p9p12-cli-integration-20270101-03

request: P9/P12 comment-only lexical source classification and targeted knowledge reuse across arbitrary object IDs; protect real string literal changes
scope: test_nav_universal_pipeline.py test_nav_p12_incremental_e2e.py and storage/producer parity, no model charges
sequence: nav-comment-nonexecuting-invalidation-20270101-01

request: real immutable P9 stage source-backed unit producer with P11 snapshot binding; verify changed+reused files, corrupt receipt rejection, idempotence, active pointer preserved
scope: test_nav_p12_incremental_e2e.py and test_nav_universal_pipeline.py with private storage focused tests
paid_ai: disabled, Hardened: no rebuild
sequence: p9-p11-stage-integration-20270101-01

request: P9-P11 final original source generation integration, stage candidate evidence must be present in same immutable payload, P11 builder regression
scope: test_nav_p11_stage_builder.py test_nav_universal_pipeline.py test_nav_p12_incremental_e2e.py
paid_ai: disabled
sequence: p9-p11-builder-evidence-proof-20270101

request: P9-P11 actual source-attested unit files inside immutable staged generation, overlay cleanup, exact-current receipt linking, tamper fail closed
scope: tests/test_nav_p12_incremental_e2e.py; tests/test_nav_universal_pipeline.py; private-store regression
paid_ai: none; full hardened rebuild: no
sequence: p9p11-physical-generation-20270101-02

request: fix P9 generation verified folder undefined, rerun exact P9-P11 complete immutable payload staging regression
scope: test_nav_p12_incremental_e2e.py and existing P11 contract tests only
paid_ai: disabled
sequence: p9p11-physical-generation-20270101-03

request: focused P9-P11 fully bundled immutable source unit and P11 Stage Knowledge snapshot proof, regress previously unbound folder
scope: tests/test_nav_p12_incremental_e2e.py, test_nav_p11_stage_builder.py, test_nav_universal_pipeline.py, private-store check
paid_ai: disabled
sequence: p9p11-staged-bundle-20270101-04

request: P11 mandatory native semantic symbol graph roles, P9 complete physical unit copy with matching SHA and no active pointer, P10 selector regression
scope: tests/test_nav_universal_pipeline.py; tests/test_nav_p12_incremental_e2e.py; tests/test_nav_p11_stage_builder.py
paid_ai: none; full Hardened rebuild: no
sequence: p9p11-evidence-role-invariants-20270101

request: P9/P10/P11 final full scoped contract tests including signed independent test coverage, four mandatory evidence types, physically staged per-unit files and protected producer workflow gating
scope: tests/test_nav_universal_pipeline.py; tests/test_nav_p12_incremental_e2e.py; tests/test_nav_incremental_workflow_contract.py; tests/test_nav_p11_stage_builder.py and private store
paid_ai: disabled; hardened full rebuild: no
sequence: p9p11-final-scoped-20270101-05

request: P9-P11 backward-compat selected pytest: immutable generation promotion/rollback, no active mutation, NAV Test legacy selector; plus scoped P9/P11 integration
scope: tests/test_knowledge_generation.py tests/test_nav_test_batch_selector.py and focused 8 unit scripts
paid_ai: disabled, no full rebuild
sequence: p9p11-existing-contract-nonregression-20270101-01

request: final P9 pre-stage active pointer refusal, distinct per-unit artifact identity, P10 signed coverage, P11 complete source-role generation, original knowledge lifecycle nonregression
scope: 8 targeted unittest scripts, pytest tests/test_knowledge_generation.py tests/test_nav_test_batch_selector.py
paid_ai: disabled; full hardened rebuild: no
sequence: p9p11-final-gate-20270101-06

request: P9/P10/P11 final combined actual symbol producer and unchanged independent original-source symbol injection, immutable staged physical unit artifacts, signed source-test coverage, complete role evidence, old generation compatibility
scope: test_nav_p9_symbol_producer.py, test_nav_p9_original_comment_injection.py, test_nav_universal_pipeline.py, test_nav_p12_incremental_e2e.py, test_nav_p11_stage_builder.py, test_nav_incremental_workflow_contract.py, test_knowledge_generation.py, test_nav_test_batch_selector.py, original private storage
model_spend: no Gemini or Vertex
sequence: p9-p11-combined-final-20270101-01

request: final combined P9 symbol producer and P10/P11 source-bound staged generation after correcting workflow PYTHONPATH
scope: explicit P9/P10/P11 source, producer, generation and lifecycle test scripts only
paid_ai: disabled
sequence: p9p11-combined-final-envfix-20270101-02

request: P10 independently reproducible static test source non-dependency attestation, forged signed receipt fails closed; P11 physical SQLite integrity plus semantic original source provenance
scope: tests/test_nav_p10_coverage_producer.py; tests/test_nav_p11_runtime_evidence.py; tests/test_nav_universal_pipeline.py; tests/test_nav_p12_incremental_e2e.py; existing relevant stage lifecycle
model_spend: no Gemini or Vertex; no full Hardened rebuild or staging publication
sequence: p10p11-independent-coverage-runtime-check-20270101-01

request: independently reproduced P10 closed AST negative-dependency proof with pinned sparse Git HEAD, forged signed receipt blocked; P11 strict physical SQLite and semantic source linkage; original legacy lifecycle regression
scope: tests/test_nav_p10_coverage_producer.py tests/test_nav_p11_runtime_evidence.py tests/test_nav_universal_pipeline.py tests/test_nav_p12_incremental_e2e.py and existing relevant stage tests
paid_ai: disabled; full Hardened rebuild: disabled; production deploy: disabled
sequence: p10p11-sparse-static-physical-20270101-02

request: rerun P10 conservative sorted selection after CI #53120575680 test-expectation mismatch, plus P11 SQLite integrity and legacy safety
scope: P10 coverage test; P11 runtime evidence and source impact regression
paid_ai: disabled
sequence: p10p11-scope-order-20270101-03

request: P10 sparse source-independent test coverage only under isolated pytest runner, no hidden hooks; P11 mandatory real SQLite/semantic source attestation before binding P9 unit generation
scope: tests/test_nav_p10_coverage_producer.py tests/test_nav_p11_runtime_evidence.py tests/test_nav_universal_pipeline.py tests/test_nav_p12_incremental_e2e.py tests/test_nav_incremental_workflow_contract.py and two legacy compatibility scripts
paid_ai: disabled
sequence: p10p11-isolated-physical-20270101-04

request: final original NAV Test inventory audit without hardcoded object mapping; independent static dependency evidence, sparse test HEAD, P11 four physical SQLite semantic source provenance and legacy regressions
scope: tests/test_nav_p10_coverage_producer.py tests/test_nav_p11_runtime_evidence.py tests/test_nav_universal_pipeline.py tests/test_nav_p12_incremental_e2e.py, original related lifecycle
paid_ai: disabled; full Hardened rebuild: disabled; Railway production: untouched
sequence: p10p11-real-test-inventory-final-20270101

request: P11 NEW generic source-backed incremental semantic producer full-reference byte-row parity changed added removed unchanged NAV object and fail-closed model/source mismatch; existing P10 exact scoped selection and lifecycle preserved
scope: test_nav_p11_incremental_semantic.py, test_nav_p10_coverage_producer.py and explicitly listed existing related scripts only
paid_model: none; full Hardened rebuild: none; production: unchanged
sequence: p11-incremental-semantic-first-20270101-01

request: P11 entire original ZIP to new FTS and selective multilingual embedding all-unit generated index, independent full semantic row parity, prebuilt semantic consumer acceptance, old-source tamper and immutable staging rejection
scope: tests/test_nav_p11_semantic_producer.py tests/test_nav_p11_incremental_semantic.py and already opted-in targeted source/history/lifecycle tests
paid models: none; full Hardened rebuild: no; production: unchanged
sequence: p11-full-semantic-generation-first-20270101

request: P11 semantic source-to-generation after correcting zero-unit test fixture; ensure source parser produces nonempty procedure and independently full-equal vectors
scope: explicit P11 semantic producer test and existing related source tests; no Hardened
sequence: p11-semantic-correct-cal-fixture-20270101-02

request: P11 source-to-semantic complete pipeline with fixture exact documented C/AL parser indentation, full rebuild vector parity and verified source-backed semantic manifest
scope: test_nav_p11_semantic_producer.py and existing selected P11 checks only
sequence: p11-canonical-cal-indentation-20270101-03

request: P11 exact semantic input equivalence under comment-only original NAV SHA changes, avoid unnecessary encoder calls; independent full semantic rebuild parity across add/remove/modified cases
scope: test_nav_p11_incremental_semantic.py test_nav_p11_semantic_producer.py and focused existing regressions
sequence: p11-comment-embedding-reuse-20270101-04

request: P11 strict mandatory physical source-backed native/semantic/graph/symbol SQLite and semantic manifest; differential semantic original source/noop/comment/behavior tests; P10 conservative coverage unaffected
scope: test_nav_p12_incremental_e2e.py, test_nav_p11_runtime_evidence.py, test_nav_p11_semantic_producer.py, test_nav_p11_incremental_semantic.py
paid_ai: disabled, Hardened full rebuild: disabled
sequence: p11-strict-current-source-gate-20270101-05

request: P10 generic NAV original source and SQLite runtime access provenance audit does not certify unexecuted branches; P11 staged semantic safety integration maintained
scope: test_nav_p10_runtime_source_coverage.py, test_nav_p10_coverage_producer.py, existing selected source impact+stage proof tests
paid_ai: no; Hardened full rebuild: no; production: unchanged
sequence: p10-runtime-source-provenance-20270101

request: P11 atomic complete current-generation staging of source ZIP, real four SQLite roles, exact semantic manifest and all stage per-object files with checksum/dependency protection, no active pointer; P10 source runtime provenance
scope: tests/test_nav_p12_incremental_e2e.py, tests/test_nav_p11_runtime_evidence.py, tests/test_nav_p10_runtime_source_coverage.py, relevant compatibility tests
paid_ai: disabled; full Hardened: no; production: unchanged
sequence: p11-current-generation-physical-complete-20270101-01

request: P11 source-discovered semantic smoke query, immutable complete four-SQLite and three-stage file bundle, P10 runtime source access coverage
scope: tests/test_nav_p11_semantic_producer.py tests/test_nav_p11_incremental_semantic.py tests/test_nav_p12_incremental_e2e.py tests/test_nav_p10_runtime_source_coverage.py and relevant legacy contract scripts
paid_model: none; full Hardened: disabled; production unchanged
sequence: final-generalization-no-hardcoded-query-20270101

request: P11 native 785 candidate inventory generalization; synthetic P11 current package includes catalog all per-candidate SQLite structural attachments; rejects missing/corrupt/stale source commit; no full Hardened or production
scope: tests/test_nav_p11_native_candidate_inventory.py tests/test_nav_p12_incremental_e2e.py plus previously relevant stage and source integrity tests
sequence: p11-native-per-candidate-completeness-20270101

request: fix Native candidate catalog fixture construction order before P11 complete generation, test signed source commit and 2 per-candidate SQLite with structural manifest
scope: tests/test_nav_p11_native_candidate_inventory.py tests/test_nav_p12_incremental_e2e.py relevant stage tests only
sequence: p11-native-catalog-test-order-20270101

request: P11 re-root native candidate catalog paths exactly once inside immutable generation, preserve source SHA and unique candidate file identity
scope: test_nav_p11_native_candidate_inventory.py and test_nav_p12_incremental_e2e.py
sequence: p11-native-path-normalization-20270101

request: P10 real pytest subprocess source-access runtime observation with manual opt-in workflow only, no test skips from runtime observation; P11 native complete candidate inventory and 24-file staged generation
scope: test_nav_p10_pytest_source_observer.py, test_nav_p10_runtime_source_coverage.py, test_nav_incremental_workflow_contract.py, test_nav_p11_native_candidate_inventory.py, test_nav_p12_incremental_e2e.py
paid_ai: no; full Hardened: no
sequence: p10-observed-coverage-manual-workflow-20270101

request: rerun real P10 pytest subprocess audit plugin unit contract after moving pytest install ahead of it, P11 Native catalog+current full bundle regression
scope: test_nav_p10_pytest_source_observer.py test_nav_p10_runtime_source_coverage.py test_nav_p11_native_candidate_inventory.py test_nav_p12_incremental_e2e.py, related explicit regression scripts
sequence: p10-pytest-plugin-installer-20270101

request: final P11 release gate refuses full current generation without every per-candidate Native SQLite and verified source-commit catalog, no hidden fallback; P10 observer CI remains opt-in
scope: tests/test_nav_p12_incremental_e2e.py and tests/test_nav_p11_native_candidate_inventory.py plus relevant original source integrity and lifecycle tests
sequence: p11-native-mandatory-final-20270101

request: final mandatory Native per-candidate catalog gate with explicit catalog argument in stage artifact tamper negative case
scope: tests/test_nav_p11_native_candidate_inventory.py and tests/test_nav_p12_incremental_e2e.py
sequence: p11-native-mandatory-tamper-correct-20270101
