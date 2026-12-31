# Stage 16 — MCP acceptance evidence register (2026-12-15)

**Status:** PARTIAL / NOT COMPLETE. Stage 16.1–16.6 ACCEPTED; 16.7 BLOCKED on supported ChatGPT-client connector authorization; 16.8 final acceptance OPEN. These are composite, focused checks; a successful GitHub workflow does not by itself establish full Stage acceptance.

## Identity and production safeguards

- Repository: `ayabenz/nav2015-agent`, branch `datascrip`.
- Endpoints: `https://nav2015-agent-production.up.railway.app/` and `https://nav2015-agent-staging.up.railway.app/`.
- Matching source-index knowledge generation: `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a`.
- Source zip SHA256 (BPR canonical evidence): `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`.
- No Hardened rebuild, no production deployment, no cache reset; Stage15 strict migration acceptance remains open. `automatic_production_rebuild=false`.
- Railway production live deployment `1155b722-6830-4ef3-ac5f-d78be3ba040a` (SUCCESS, 2026-12-15T03:07:52Z), staging live deployment `40f75ce3-c8f5-4a32-8cbd-90e18c0eb772` (SUCCESS, 2026-12-15T03:10:45Z); both have **source commit `799c551335cf1c544e241cb0730b20ca1dff6c5e`** on branch `datascrip`, independently read from Railway deployment metadata. Subsequent docs/CI-only commits are marked SKIPPED by Railway; no production rebuild was triggered.

## Tool-by-tool evidence (production and staging)

31/31 registered tool names and schemas matched source. Positive functional invocation evidence is **composite** across multiple focused runs. Some tools in the initial 30-tool matrix returned envelope-level success with weak/negative semantic inputs; focused runs below supply stronger evidence for critical tools. Do not treat this table as proof of exhaustive behavior for every tool.

| # | MCP tool | Supporting workflow and scope |
|---:|---|---|
| 1 | `describe_datascrip_source_inventory` | 49462419606 — bounded authenticated contract call |
| 2 | `list_nav_specialist_capabilities` | 49462419606 — bounded authenticated contract call |
| 3 | `list_reconstruction_artifacts` | 49462419606 — bounded authenticated contract call |
| 4 | `list_candidate_analysis_reports` | 49462419606 — bounded authenticated contract call |
| 5 | `search_business_knowledge` | 49462419606 — bounded authenticated contract call |
| 6 | `get_analysis_coverage` | 49463478635 — 119/119 citation spans |
| 7 | `get_business_process_reconstruction` | 49463478635 — canonical BPR reader |
| 8 | `search_nav_source_symbols` | 49462719093 — symbol search |
| 9 | `lookup_nav_object_metadata` | 49462419606 — bounded authenticated contract call |
| 10 | `search_reconstruction_sections` | 49463478635; 49463579273 — sections/cache |
| 11 | `retrieve_business_evidence` | 49463478635 — artifact lineage |
| 12 | `orchestrate_business_process` | 49462419606 — bounded authenticated contract call |
| 13 | `get_reconstruction_artifact` | 49463478635 — digest/source SHA |
| 14 | `discover_nav_entrypoint_candidates` | 49462419606 — bounded authenticated contract call |
| 15 | `analyze_nav_entrypoint_call_graph` | 49462419606 — bounded authenticated contract call |
| 16 | `lookup_nav_procedure_metadata` | 49461525174; 49462977032 — procedure evidence |
| 17 | `read_nav_object_cal_source` | 49461525174; 49462977032 — source SHA |
| 18 | `read_nav_procedure_cal_source` | 49461525174; 49462977032 — source span |
| 19 | `inspect_nav_object_structure` | 49462419606 — bounded authenticated contract call |
| 20 | `find_nav_direct_callers` | 49463305964 — 12 callers |
| 21 | `find_nav_direct_callees` | 49463305964 — 131 callees |
| 22 | `trace_nav_transitive_callers` | 49462419606 — bounded authenticated contract call |
| 23 | `find_nav_table_references` | 49463305964 — 723 usage records |
| 24 | `analyze_nav_procedure_conditions` | 49461525174 — procedure condition |
| 25 | `trace_nav_bounded_call_paths` | 49461795991; 49462977032 — bounded static trace |
| 26 | `trace_nav_recursive_call_graph` | 49463305964; 49463579273 — checkpoint |
| 27 | `search_nav_object_source_previews` | 49462719093; 49462977032 — source SHA |
| 28 | `inspect_nav_call_graph_checkpoint` | 49462419606 — bounded authenticated contract call |
| 29 | `delegate_nav_source_analysis` | 49461525174 — supported object_details intent |
| 30 | `delegate_nav_issue_diagnosis` | 49461795991 — source-backed investigation |
| 31 | `read_candidate_analysis_report` | 49462815287 — Codeunit 103 |

## Source and graph correctness — 16.3 ACCEPTED

- Workflow [49462977032](https://github.com/ayabenz/nav2015-agent/actions/runs/49462977032): source search, object source and procedure source agree on SHA256 `5b84b4169f16b0fb84f55e46cb6f0c317b199efd3f4e4ae6b42b03addd4bf198`; object lines 1–7847 and procedure `Codeunit 80.AdjustFinalInvWith100PctPrepmt` lines 5807–5832, source citation `datascrip.zip!/codeunit/Codeunit80.txt:5807-5832`.
- Workflow [49463305964](https://github.com/ayabenz/nav2015-agent/actions/runs/49463305964): 131 indexed direct callees, 12 direct callers, 723 indexed Table 36 usage records; known edges checked. Graph digest `ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6`, source fingerprint `ed9d032b21575d6ae0737fa806c74940d2827383f038b380292f68bac8d7557a`, checkpoint identity `60a86ae243347758aeb462375f87d6a8ae12bff7dc72e87f4f37cf785ee440ac`. This is **static**, not NAV runtime execution.

## Business knowledge lineage — 16.4 ACCEPTED

- Workflow [49463478635](https://github.com/ayabenz/nav2015-agent/actions/runs/49463478635): canonical artifact `datascrip:bpr:sales_order`, digest `cc87edaf41f9ca5800159db57a7d2806ee9f6f41302183933b68bed125808fd4`, source SHA `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`, analysis fingerprint `dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f`. Verified **119/119 citation spans**, 0 unverified; no claim of statement correctness, graph reachability, or runtime verification. Missing artifact ID rejected.

- Workflow [49464995430](https://github.com/ayabenz/nav2015-agent/actions/runs/49464995430): **all eight** canonical process artifacts (`sales_order`, `purchase_order`, `warehouse`, `sales_return`, `p2b`, `purchase_return`, `general_journal`, `cross_cutting`) returned `success` on production and staging; all eight have identical source SHA `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d` and generation `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a`. Candidate `Codeunit 103` returned `success`. This extends the earlier single-process BPR check to the full published process portfolio; it does not prove NAV runtime execution.

## Performance/cache — 16.5 ACCEPTED (isolated cold/miss + remote warm evidence)

- Workflow [49463579273](https://github.com/ayabenz/nav2015-agent/actions/runs/49463579273): 4 representative first/repeat read-only queries per environment; repeated source/generation identities stable and recursive trace checkpoint reused. Production response latencies (ms) search 43.3/48.6, evidence 45.0/71.5, source 38.7/53.1, recursive trace 73.1/88.8; staging 47.4/65.1, 86.3/94.2, 53.3/43.2, 93.0/87.1. These are observed samples, not guaranteed percentiles or cold-cache latency.
- Workflow [49463814283](https://github.com/ayabenz/nav2015-agent/actions/runs/49463814283): new search key production 200.1/202.6 ms, staging 216.4/209.2 ms; **cache_hit=true on all four calls**, so a true cold miss remains unverified. Artifact digest, source SHA, result count and generation unchanged.
- Workflow [49464761958](https://github.com/ayabenz/nav2015-agent/actions/runs/49464761958): isolated GitHub Actions process with existing repository canonical BPR artifact (no production cache reset) verified first access `cache_hit=false`, second access `cache_hit=true`, exact artifact digest `cc87edaf41f9ca5800159db57a7d2806ee9f6f41302183933b68bed125808fd4`, source SHA `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`, 35 sections, and identical repeated search results. This proves cold/warm cache transition for the same implementation and artifact in an isolated process, **not a production cold-cache latency percentile**. Combined with remote warm/cache reuse latency and generation-equivalence evidence, Stage16.5 is accepted for the scoped representative checks.
- Workflow [49464904747](https://github.com/ayabenz/nav2015-agent/actions/runs/49464904747): isolated first read **13.73 ms (miss)** and immediate second read **0.35 ms (hit)**, 35 sections, exact digest/source SHA and search-result equality. This measures process-local cold/warm indexing only, not Railway production cold latency.
- Railway service metrics 1-hour window: production CPU current 0.001299, average 0.136630, memory current 0.265 GB, average 0.338 GB; staging CPU current 0.001554, average 0.264389, memory current 0.281 GB, average 0.499 GB. CPU unit is Railway's returned measurement, not normalized here. These metrics do **not** prove cache miss/hit. Avoid disruptive cache reset solely for this test.

## Security/reliability — 16.6 ACCEPTED for tested boundaries

- Workflow [49463718739](https://github.com/ayabenz/nav2015-agent/actions/runs/49463718739): missing/wrong bearer HTTP 401; absent source yields `NAV_SOURCE_UNAVAILABLE`; invalid source output bound rejected by MCP schema; invalid process `invalid_process`; missing BPR artifact `invalid_artifact_id`; valid source read succeeds. Checks run in both environments. No tokens recorded in this report. Runtime fault-injection or deliberate production corruption was not performed.

## ChatGPT MCP E2E — 16.7 BLOCKED

- Authenticated MCP initialize, tools/list and tools/call verified independently in GitHub Actions. The NAV2015 MCP server is not exposed as a connected ChatGPT client tool in this conversation. Plugin discovery did not surface a matching NAV2015 integration. **No native ChatGPT-client end-to-end success is claimed.** Requires supported custom MCP connector registration and explicit user/admin authorization, then invoke `describe_datascrip_source_inventory`, `read_nav_object_cal_source` and `retrieve_business_evidence` through that client, checking source identity and generation.

## Stage 16.8 final gate

**OPEN**, pending 16.7 native ChatGPT client authorization/E2E. Stage16.5 cold miss/hit verified in isolated CI without touching production cache; production cold-cache latency remains unmeasured and is not claimed. Production/staging deployment source commit provenance is now independently established as `799c551335cf1c544e241cb0730b20ca1dff6c5e`. Do not mark Stage 16 COMPLETE while these are unresolved.


## 2026-12-15 — Stage16 native ChatGPT OAuth staging evidence
- Native connector exposes 31 tools; describe_datascrip_source_inventory, read_nav_object_cal_source (Codeunit 80 lines 1–15), retrieve_business_evidence (sales order, limit=3, max_chars=2400) succeeded directly in ChatGPT after user OAuth authorization. 4696 indexed objects, 785/785 completed candidates. Initial retrieval limit=1/max_chars=500 returned invalid_limit; corrected request succeeded.
- Railway staging deployment 9e541e24-bc19-4f76-af64-96c352a7c8c8 SUCCESS, branch stage16-oauth commit b5089499de4d3b4debab0231419d6ad3a33e9c80. OAuth discovery/negative smoke run 49471271820 passed on earlier staging deployment. Auth0 callback and user-delegated API grant corrected; staging audience and exact client ID corrected. No secrets recorded.
- Native generation 692bedd3e96df7655c8ce1346005382f3437708bf62b65eb28d0a45a05a1f7e5 consistent across three tools; prior generation 383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a differs. Codeunit80 SHA256 5b84b4169f16b0fb84f55e46cb6f0c317b199efd3f4e4ae6b42b03addd4bf198 and sales_order artifact SHA256 cc87edaf41f9ca5800159db57a7d2806ee9f6f41302183933b68bed125808fd4 match baseline. ZIP SHA256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86 matches. Lifecycle compatibility explicitly unproved; no full equivalence claim.
- 16.7 native staging client functional criterion PASS; 7/8 accepted in scoped staging integration. 16.8 OPEN: verify legacy bearer on latest staging deployment, review OAuth implementation and generation identity, reconcile final matrix; production OAuth not deployed or authorized. Preserve Stage15 strict gate and automatic production rebuild OFF. No Hardened/full regression.
