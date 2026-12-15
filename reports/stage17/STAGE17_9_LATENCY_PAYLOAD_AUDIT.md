# Stage17.9 — Native staging latency/payload observations (2026-12-15)

Three authenticated read-only native MCP `orchestrate_business_process` requests on `company=datascrip`, `inspect_source=true`, `max_steps=2`. The elapsed values below are **server-reported `retrieval_performance.elapsed_ms`**, not network end-to-end latency. Payload is `JSON.stringify(result).length` measured client-side (JavaScript UTF-16 code-unit count), **not wire bytes**. Single observations only, no percentile, warm/cold guarantees, or fabricated baseline.

| Query | Max source reads | Server-reported elapsed (ms) | Serialized characters | Gate | Partial |
| --- | ---: | ---: | ---: | --- | --- |
| Apa fungsi Codeunit 80? | 1 | 8.522 | 19,052 | ready | false |
| Bandingkan Codeunit 80 vs Codeunit 81 | 2 | 2,357.637 | 40,286 | ready | false |
| Jelaskan alur posting Sales Order beserta bukti source | 1 | 6,267.162 | 83,097 | ready (mandatory presence only) | true: step_budget_reached |

Sales Order case reports 34 eligible sections and no source reads within this budget. Source provenance in object query: `reader_attested`, `independent_hash_verified=false`, `runtime_verified=false`. No production deployment, no Hardened rebuild.

## Acceptance boundary
These are useful **current measurements**, but a matched prior baseline with the same query, generation, configuration, budget, and measurement definition has not been established. Therefore no defensible speedup/regression ratio or Stage17.9 performance acceptance is claimed. Payload optimization is not warranted solely from these three samples; preserving source citations and diagnostic flags takes priority. Follow-up: matched repeat measurements and check compatibility/security evidence only if acceptance actually requires them.

## 2026-12-15 — Two additional authenticated staging samples per matched request
Same company, query, inspect_source=true, max_steps=2, source-read budget, server-reported elapsed metric and client-side JSON string character count as the original three observations. Each row represents a separate live native request; these are **repeated current measurements, not a historical pre-change matched baseline**.

| Query | Reads | Additional elapsed ms (sample 1 / 2) | JSON characters (sample 1 / 2) | Gate / partial |
| --- | ---: | ---: | ---: | --- |
| Apa fungsi Codeunit 80? | 1 | 30.527 / 25.464 | 19,075 / 19,077 | ready / false |
| Bandingkan Codeunit 80 vs Codeunit 81 | 2 | 2,783.995 / 2,413.777 | 41,467 / 41,467 | ready / false; grounded static answer |
| Jelaskan alur posting Sales Order beserta bukti source | 1 | 4,743.380 / 5,428.049 | 83,119 / 83,120 | ready / true; step-budget partial |

No network round-trip, percentile, bytes-on-wire, historical matching deployment baseline, or full-process completeness inferred. New comparison output contains added static claim evidence and is not payload-equivalent to historical version. Stage17.9 remains OPEN pending true matched pre-change measurement or an explicit approved alternative acceptance contract.
