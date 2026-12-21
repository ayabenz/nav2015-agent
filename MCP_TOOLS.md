# NAV2015 MCP — Complete Tool Reference (`MCP_TOOLS.md`)

**Sumber:** `src/nav_ai/mcp_server.py` pada branch `aq-universal-p0-p2-20261221`, Git blob `4ab4a22a9d0a3144ef05e7d9bfea7ff097a7ba5e`. **Tanggal:** 21 Desember 2026.

**Cakupan:** **39 tool** terdaftar pada server branch AQ. Koneksi plugin ChatGPT yang pernah diperiksa hanya menampilkan **31 tool**; dokumentasi ini adalah inventaris server source, **bukan** klaim bahwa 39 tool sudah terpasang/di-deploy.

## Prinsip desain

**Model AI mengendalikan investigasi**: memahami pertanyaan, memilih tool, iterasi pencarian, memeriksa source, dan menyusun jawaban. **MCP menyediakan evidence & analysis tools**; tidak mengharuskan urutan tool dan tidak mengambil alih penalaran model. `orchestrate_business_process` hanyalah helper opsional.

Seluruh tool menggunakan anotasi MCP `read_only_hint=True`, `open_world_hint=False`. Informasi static analysis, BPR, index hit, literal, CALL graph dan citations **bukan bukti runtime execution**. Validasi klaim dilakukan dari original C/AL source dan provenance; jika evidence belum memadai, nyatakan kondisi tersebut.

## Transport, bentuk output dan error

**A. Contract-envelope tools** (fungsi melalui `agent_contract.call_tool`): respons biasanya mengandung `contract_version`, `tool_name`, `status`, `result`, `error`. `result` bersifat khusus per tool; `status=success` bukan semantic answer correctness. Error dapat mengandung `code`, `message`, `retryable`, `remediation`, dan `candidates`, mis. `NOT_FOUND`, `INDEX_UNAVAILABLE`, `AMBIGUOUS_NAV_TARGET`. Beberapa kegagalan validasi dipropagasikan sebagai MCP `isError`.

**B. Direct-return tools** (BPR, composite, candidate/native, context): mengembalikan dict top-level khusus masing-masing, tidak selalu mempunyai envelope `result`. Periksa `status`, `complete`, `truncated`, `next_offset`, `has_more`, serta kondisi partial/unavailable.

**C. Knowledge-bound provenance**: untuk deployment dengan immutable `KnowledgeSnapshot` aktif, respons ditambah `knowledge_generation`, `knowledge_snapshot`, serta `investigation_trace` dengan `schema_version=nav-mcp-tool-trace-v1`, `event_id`, nama tool, parameter aman, durasi, ringkasan status, dan hash yang tersedia. Query/path tidak disalin ke trace, `model_decision_rationale=not_observed_by_mcp`, `session_correlation=client_managed`, `trace_persisted=false`. Server legacy tanpa snapshot belum tentu memiliki trace.

**D. Proof boundary**: `answer_gate.ready` pada composite adalah legacy mandatory-evidence presence, bukan bukti semantik. Periksa `answer_contract.answer_semantically_verified` dan completeness. `runtime_verified=false` berarti analisis statis.

**E. Source of truth**: signature/default dan docstring di bawah berasal dari source registrasi. Ringkasan output berasal dari return contract/implementasi; **bukan output JSON Schema formal yang identik untuk setiap status**. Validasi rentang parameter khusus tool tetap berada di implementation/`agent_contract.py`.

## Ringkasan tool

| Kelompok | Jumlah | Tool |
|---|---:|---|
| Dataset & discovery | 4 | `get_datascrip_context`, `search_symbols`, `discover_business_process`, `search_object_source` |
| Original source & object inspection | 5 | `get_object_details`, `get_procedure_details`, `get_object_source`, `get_procedure_source`, `audit_object` |
| CALL, CFG & impact | 9 | `find_callers`, `find_callees`, `analyze_impact`, `get_table_usage`, `explain_condition`, `trace_process`, `trace_process_recursive`, `get_trace_status`, `analyze_business_process` |
| Business reconstruction & composite evidence | 8 | `search_reconstruction_sections`, `search_business_knowledge`, `retrieve_business_evidence`, `orchestrate_business_process`, `list_reconstruction_artifacts`, `get_reconstruction_artifact`, `get_analysis_coverage`, `get_business_process_reconstruction` |
| Specialist agents | 3 | `list_specialized_agents`, `run_code_intelligence`, `investigate_nav_issue` |
| Persisted candidate & knowledge | 6 | `list_candidate_results`, `get_candidate_result`, `search_candidate_knowledge`, `list_candidate_knowledge_sections`, `get_candidate_knowledge_evidence`, `list_candidate_knowledge_records` |
| Native candidate SQLite | 4 | `search_native_candidate_catalog`, `list_native_candidate_sections`, `list_native_candidate_records`, `get_native_candidate_evidence` |
| **Total** | **39** | |

---

## Detail seluruh tool


## Dataset & discovery

### 1. `get_datascrip_context`

**Deskripsi resmi dari docstring:** Describe the available Datascrip dataset, evidence indexes, candidate domains and provenance. Optional orientation tool; the AI may directly select any other appropriate MCP tool. Dataset readiness does not establish a business answer.

**Signature:**

```python
get_datascrip_context() -> dict[str, Any]
```

**Parameter:**

Tidak ada parameter.

**Output / respons:** Metadata dataset, indeks evidence, domain kandidat, orientasi source dan status ketersediaan; bukan business answer.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_datascrip_context`.

### 2. `search_symbols`

**Deskripsi resmi dari docstring:** Look up indexed NAV object, field, variable and procedure symbols and source locations. Suitable for entity discovery; returned names are candidate identities, not verified causal or runtime effects. Continue with original source tools when evidence is insufficient.

**Signature:**

```python
search_symbols(company: str, query: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: simbol terindeks, canonical identities dan lokasi original source. Hit pencarian belum membuktikan relevansi kausal.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_symbols`.

### 3. `discover_business_process`

**Deskripsi resmi dari docstring:** Discover ranked possible NAV business-process entrypoints, graph references and source limitations from a natural-language query. Useful for unknown entities, but not a compulsory starting point; inspect original source to confirm relevance.

**Signature:**

```python
discover_business_process(company: str, query: str, data_dir: str = "data", candidate_results_dir: str | None = None) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `candidate_results_dir` | `str \| None` | `None` | Opsional root Candidate Results jika sesuai provenance. |

**Output / respons:** Envelope umum, `result`: ranked entrypoints/object/procedure, graph evidence dan keterbatasan kandidat; static discovery saja.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `discover_business_process`.

### 4. `search_object_source`

**Deskripsi resmi dari docstring:** Find canonical NAV source objects with bounded original source preview.

**Signature:**

```python
search_object_source(company: str, query: str, data_dir: str = "data", limit: int = 10, offset: int = 0, max_chars: int = 16000) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `limit` | `int` | `10` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |
| `offset` | `int` | `0` | Posisi awal pagination dalam satuan khusus tool (karakter atau record). |
| `max_chars` | `int` | `16000` | Batas panjang potongan source/evidence. |

**Output / respons:** Envelope umum, `result`: canonical object matches, source preview dan pagination berbatas.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_object_source`.


## Original source & object inspection

### 5. `get_object_details`

**Deskripsi resmi dari docstring:** Inspect indexed NAV object identity and metadata by canonical target or indexed name. For unknown names, use any suitable symbol/source discovery tool; ambiguous names require source-backed disambiguation before causal claims.

**Signature:**

```python
get_object_details(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: metadata identitas objek dan dependency terindeks.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_object_details`.

### 6. `get_procedure_details`

**Deskripsi resmi dari docstring:** Get indexed details and source evidence for one NAV procedure.

**Signature:**

```python
get_procedure_details(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: identitas procedure, metadata dan indexed source evidence.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_procedure_details`.

### 7. `get_object_source`

**Deskripsi resmi dari docstring:** Read original NAV object source. Requested lines are relative to the object; citations use absolute export lines.

**Signature:**

```python
get_object_source(company: str, target: str, data_dir: str = "data", start_line: int = 1, end_line: int | None = None, max_chars: int = 16000) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `start_line` | `int` | `1` | Baris pertama source relatif object (1-based). |
| `end_line` | `int \| None` | `None` | Baris terakhir source relatif object; `None` berarti tanpa batas akhir eksplisit. |
| `max_chars` | `int` | `16000` | Batas panjang potongan source/evidence. |

**Output / respons:** Envelope umum, `result`: original C/AL source span, nomor baris (input relatif object), hash/citation absolut dan status truncation jika ada.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_object_source`.

### 8. `get_procedure_source`

**Deskripsi resmi dari docstring:** Read exact NAV procedure source, signature, line citation and source hash.

**Signature:**

```python
get_procedure_source(company: str, target: str, data_dir: str = "data", max_chars: int = 16000) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `max_chars` | `int` | `16000` | Batas panjang potongan source/evidence. |

**Output / respons:** Envelope umum, `result`: signature, procedure body, source hash dan absolute line citations.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_procedure_source`.

### 9. `audit_object`

**Deskripsi resmi dari docstring:** Audit NAV source structure, fields, keys, triggers, variables, procedures, declarations and source provenance.

**Signature:**

```python
audit_object(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: source audit atas fields, keys, triggers, variables, procedures, sections, counts, dependency dan provenance.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `audit_object`.


## CALL, CFG & impact

### 10. `find_callers`

**Deskripsi resmi dari docstring:** Find direct CALL edges into an object or procedure.

**Signature:**

```python
find_callers(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: incoming direct CALL edges; bukan runtime calls.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `find_callers`.

### 11. `find_callees`

**Deskripsi resmi dari docstring:** Find direct CALL edges from an object or procedure.

**Signature:**

```python
find_callees(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: outgoing direct CALL edges; bukan runtime calls.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `find_callees`.

### 12. `analyze_impact`

**Deskripsi resmi dari docstring:** Find transitive callers affected by an object or procedure.

**Signature:**

```python
analyze_impact(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: transitive callers/dependencies dan potensi impact statis.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `analyze_impact`.

### 13. `get_table_usage`

**Deskripsi resmi dari docstring:** Find indexed READ/WRITE usage for a NAV Table.

**Signature:**

```python
get_table_usage(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: indexed Table READ/WRITE usage; bukan bukti perubahan data runtime.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_table_usage`.

### 14. `explain_condition`

**Deskripsi resmi dari docstring:** Statically explain IF/ELSE/CASE structure for one procedure.

**Signature:**

```python
explain_condition(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: static IF/ELSE/CASE observations pada procedure; kondisi eksekusi perlu dibuktikan.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `explain_condition`.

### 15. `trace_process`

**Deskripsi resmi dari docstring:** Trace bounded static CALL paths from an object or procedure.

**Signature:**

```python
trace_process(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: bounded static CALL paths dan coverage.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `trace_process`.

### 16. `trace_process_recursive`

**Deskripsi resmi dari docstring:** Trace source-backed static CALL edges with bounded depth, nodes and time, and compatible checkpoint reuse. Requires a grounded object/procedure target; discover it using any suitable tool if unknown. Static reachability is not proof of executed branches or runtime behavior.

**Signature:**

```python
trace_process_recursive(company: str, target: str, data_dir: str = "data", max_depth: int = 5, max_nodes: int = 5000, analyze_conditions: bool = False, include_source: bool = False, resolve_object_dispatch: bool = True, reuse_checkpoint: bool = True, max_chars: int = 16000, timeout_seconds: int = 60) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `max_depth` | `int` | `5` | Batas kedalaman CALL traversal. |
| `max_nodes` | `int` | `5000` | Batas jumlah node dalam traversal. |
| `analyze_conditions` | `bool` | `False` | Aktifkan analisis kondisi statis bila didukung. |
| `include_source` | `bool` | `False` | Minta original source di hasil traversal. |
| `resolve_object_dispatch` | `bool` | `True` | Resolusi object dispatch ketika tracing. |
| `reuse_checkpoint` | `bool` | `True` | Gunakan checkpoint traversal kompatibel jika ada. |
| `max_chars` | `int` | `16000` | Batas panjang potongan source/evidence. |
| `timeout_seconds` | `int` | `60` | Batas waktu traversal dalam detik. |

**Output / respons:** Envelope umum, `result`: traversal depth/node/time-limited, source dispatch, checkpoint/partial status jika tersedia.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `trace_process_recursive`.

### 17. `get_trace_status`

**Deskripsi resmi dari docstring:** Inspect a compatible persistent recursive traversal checkpoint.

**Signature:**

```python
get_trace_status(company: str, target: str, data_dir: str = "data", analyze_conditions: bool = False, resolve_object_dispatch: bool = True) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `analyze_conditions` | `bool` | `False` | Aktifkan analisis kondisi statis bila didukung. |
| `resolve_object_dispatch` | `bool` | `True` | Resolusi object dispatch ketika tracing. |

**Output / respons:** Envelope umum, `result`: status checkpoint traversal, kompatibilitas dan provenance jika tersedia.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_trace_status`.

### 18. `analyze_business_process`

**Deskripsi resmi dari docstring:** Analyze bounded static CALL flow and Table usage for candidate business entrypoints. The AI may use this directly or alongside independent source tools; no orchestrator is required. Graph edges are potential paths, not observed runtime execution.

**Signature:**

```python
analyze_business_process(company: str, query: str, data_dir: str = "data", max_depth: int = 3, max_nodes: int = 100, limit: int = 5) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `max_depth` | `int` | `3` | Batas kedalaman CALL traversal. |
| `max_nodes` | `int` | `100` | Batas jumlah node dalam traversal. |
| `limit` | `int` | `5` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |

**Output / respons:** Envelope umum, `result`: bounded CALL analysis + Table usage dari candidate entrypoints.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `analyze_business_process`.


## Business reconstruction & composite evidence

### 19. `search_reconstruction_sections`

**Deskripsi resmi dari docstring:** Search bounded, digest-verified sections of an existing canonical reconstruction. Useful for locating historical process evidence; source snippets or report presence do not prove runtime behavior or answer completeness.

**Signature:**

```python
search_reconstruction_sections(query: str, artifact_id: str = "datascrip:bpr:sales_order", results_dir: str = "reports/datascrip/business_process", limit: int = 8, max_chars: int = 2400) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `artifact_id` | `str` | `"datascrip:bpr:sales_order"` | ID artefak canonical yang tersedia. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |
| `limit` | `int` | `8` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |
| `max_chars` | `int` | `2400` | Batas panjang potongan source/evidence. |

**Output / respons:** `status` dan ranked sections/line citations/preview sesuai archive; digest verification dan pagination terbatas.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_reconstruction_sections`.

### 20. `search_business_knowledge`

**Deskripsi resmi dari docstring:** Search available canonical process reconstructions by topic; optionally inspect matches with get_reconstruction_artifact. This is one retrieval option, not a mandatory first step; missing or partial reports should not prevent original-source investigation.

**Signature:**

```python
search_business_knowledge(query: str, results_dir: str = "reports/datascrip/business_process", limit: int = 8) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |
| `limit` | `int` | `8` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |

**Output / respons:** `status`, `results[]` dan references `artifact_id`/source-provenance untuk canonical reconstruction.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_business_knowledge`.

### 21. `retrieve_business_evidence`

**Deskripsi resmi dari docstring:** Retrieve bounded, checksum-verified canonical business evidence, source pointers and unresolved gaps, without tracing. This is optional supporting evidence; inspect original source or graph when the claim requires it.

**Signature:**

```python
retrieve_business_evidence(query: str, results_dir: str = "reports/datascrip/business_process", limit: int = 3, max_chars: int = 2400) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |
| `limit` | `int` | `3` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |
| `max_chars` | `int` | `2400` | Batas panjang potongan source/evidence. |

**Output / respons:** `status`, canonical evidence/reconstruction references, checksum/provenance, source pointers dan unresolved gaps. Tidak mengeksekusi graph trace.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `retrieve_business_evidence`.

### 22. `orchestrate_business_process`

**Deskripsi resmi dari docstring:** Optional bounded composite investigation helper for NAV/Datascrip business questions. It combines available report, index, graph and C/AL source evidence but is NOT a mandatory entry point and does NOT control an AI client's subsequent tool selection. Inspect answer_contract.answer_semantically_verified and completeness: answer_gate.ready indicates only legacy mandatory evidence presence, not verified semantic correctness. Conditional findings, lexical matches, citations, CALL edges and provisional explanations do not prove execution, causal behavior or complete answers. When partial or unresolved, the AI may independently use search, source, CFG, data-flow and caller/callee tools; preserve source hashes, limits and unresolved gaps.

**Signature:**

```python
orchestrate_business_process(query: str, results_dir: str = "reports/datascrip/business_process", company: str | None = None, data_dir: str = "data", inspect_source: bool = True, max_steps: int = 8, max_source_reads: int = 2) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |
| `company` | `str \| None` | `None` | Dataset NAV/company (umumnya `datascrip`). |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `inspect_source` | `bool` | `True` | Apakah helper komposit membaca source. |
| `max_steps` | `int` | `8` | Batas langkah internal helper komposit; bukan batas tool call model AI. |
| `max_source_reads` | `int` | `2` | Batas baca original source oleh satu panggilan helper. |

**Output / respons:** `answer_contract` (mis. `answer_semantically_verified`, `completeness`, proof obligations), `legacy_answer_contract`, ranked candidates, `structured_evidence`, evidence source status, citations, unresolved gaps dan diagnostics. `answer_gate.ready` legacy tidak membuktikan semantic correctness.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `orchestrate_business_process`.

### 23. `list_reconstruction_artifacts`

**Deskripsi resmi dari docstring:** List checksum-verified Datascrip business reconstruction artifacts and their provenance without tracing.

**Signature:**

```python
list_reconstruction_artifacts(results_dir: str = "reports/datascrip/business_process") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |

**Output / respons:** Registry artefak reconstruction dan digest/provenance; bukan bukti coverage proses.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_reconstruction_artifacts`.

### 24. `get_reconstruction_artifact`

**Deskripsi resmi dari docstring:** Read a verified business reconstruction artifact by canonical ID with bounded pagination; static source evidence only.

**Signature:**

```python
get_reconstruction_artifact(artifact_id: str, results_dir: str = "reports/datascrip/business_process", max_chars: int = 24000, offset: int = 0) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `artifact_id` | `str` | Wajib | ID artefak canonical yang tersedia. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |
| `max_chars` | `int` | `24000` | Batas panjang potongan source/evidence. |
| `offset` | `int` | `0` | Posisi awal pagination dalam satuan khusus tool (karakter atau record). |

**Output / respons:** `status`, `content`, artefact ID/URI/hash, offset dan `truncated`/pagination. Status unavailable atau invalid harus diperiksa.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_reconstruction_artifact`.

### 25. `get_analysis_coverage`

**Deskripsi resmi dari docstring:** Get bounded, checksum-verified source citation coverage for one canonical Datascrip process. This is source-static evidence, NOT graph reachability or NAV runtime execution.

**Signature:**

```python
get_analysis_coverage(process: str = "sales_order", results_dir: str = "reports/datascrip/business_process", max_citations: int = 200) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `process` | `str` | `"sales_order"` | Nama proses canonical yang didukung registry. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |
| `max_citations` | `int` | `200` | Maksimum citation spans yang diverifikasi. |

**Output / respons:** `status`, `artifact_id`, `checked`, `total_citations`, `verified_source_spans`, `unverified_source_spans`, `truncated`, `coverage_scope`, `runtime_verified=false`, `source_statement_verified=false`, `graph_reachability_verified=false`.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_analysis_coverage`.

### 26. `get_business_process_reconstruction`

**Deskripsi resmi dari docstring:** Read an existing verified, persisted business-process reconstruction when a matching process exists. Optional static report evidence, not a required first step, full process coverage, or proof of runtime execution. An unavailable report is not evidence the behavior is absent.

**Signature:**

```python
get_business_process_reconstruction(process: str = "sales_order", results_dir: str = "reports/datascrip/business_process", max_chars: int = 24000) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `process` | `str` | `"sales_order"` | Nama proses canonical yang didukung registry. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |
| `max_chars` | `int` | `24000` | Batas panjang potongan source/evidence. |

**Output / respons:** `status`, reconstructed content, canonical artifact reference/digest dan truncation, atau `invalid_process`/`artifact_unavailable`.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_business_process_reconstruction`.


## Specialist agents

### 27. `list_specialized_agents`

**Deskripsi resmi dari docstring:** List registered NAV specialist agents and their declared capabilities.

**Signature:**

```python
list_specialized_agents() -> dict[str, Any]
```

**Parameter:**

Tidak ada parameter.

**Output / respons:** Registry specialist agents, metadata capability/intent yang didukung.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_specialized_agents`.

### 28. `run_code_intelligence`

**Deskripsi resmi dari docstring:** Delegate NAV source-code questions to Agent 1 — Code Intelligence.

**Signature:**

```python
run_code_intelligence(company: str, intent: str, query: str | None = None, target: str | None = None, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `intent` | `str` | Wajib | Jenis investigasi source-code pada specialist agent. |
| `query` | `str \| None` | `None` | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `target` | `str \| None` | `None` | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Agent envelope: `contract_version`, `tool_name`, `status`, `result`, `error` (answered/needs_clarification/error, tergantung jalur).

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `run_code_intelligence`.

### 29. `investigate_nav_issue`

**Deskripsi resmi dari docstring:** Delegate a reported NAV issue to Agent 3 — Debugging Agent.

**Signature:**

```python
investigate_nav_issue(company: str, issue: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `issue` | `str` | Wajib | Deskripsi masalah untuk debugging agent. |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Agent envelope: `contract_version`, `tool_name`, `status`, `result`, `error`; diagnosis statis harus diverifikasi terhadap source.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `investigate_nav_issue`.


## Persisted candidate & knowledge

### 30. `list_candidate_results`

**Deskripsi resmi dari docstring:** List validated Candidate Results with pagination and evidence-aware filters.

**Signature:**

```python
list_candidate_results(results_dir: str = "reports/datascrip/business_process", limit: int = 1000, offset: int = 0, candidate_type: str | None = None, status: str | None = None, analysis_kind: str | None = None, evidence_class: str | None = None, domain: str | None = None) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |
| `limit` | `int` | `1000` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |
| `offset` | `int` | `0` | Posisi awal pagination dalam satuan khusus tool (karakter atau record). |
| `candidate_type` | `str \| None` | `None` | Filter jenis candidate (mis. Codeunit/Page). |
| `status` | `str \| None` | `None` | Filter registry status. |
| `analysis_kind` | `str \| None` | `None` | Filter jenis analisis. |
| `evidence_class` | `str \| None` | `None` | Filter kelas evidence. |
| `domain` | `str \| None` | `None` | Filter domain. |

**Output / respons:** Envelope umum, `result`: candidate registry, metadata filter/domain/status/evidence dan pagination.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_candidate_results`.

### 31. `get_candidate_result`

**Deskripsi resmi dari docstring:** Read one persisted Candidate Result and its evidence report.

**Signature:**

```python
get_candidate_result(candidate_id: str, results_dir: str = "reports/datascrip/business_process") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str` | Wajib | Identitas kandidat persisted yang persis. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: persisted Candidate Result dan evidence report jika tersedia.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_candidate_result`.

### 32. `search_candidate_knowledge`

**Deskripsi resmi dari docstring:** Retrieve bounded static analysis evidence from the configured read-only knowledge index; not runtime proof.

**Signature:**

```python
search_candidate_knowledge(query: str, candidate_id: str | None = None, section: str | None = None, limit: int = 20) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `candidate_id` | `str \| None` | `None` | Identitas kandidat persisted yang persis. |
| `section` | `str \| None` | `None` | Section evidence/index/native candidate. |
| `limit` | `int` | `20` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |

**Output / respons:** `status`, `results[]` dengan `candidate_id`, `section`, `procedure`, `object_node`, `evidence_sha256`, `source_sha`, `analysis_fingerprint`, `candidate_zip_sha256`, `payload` dan `payload_truncated` pada index monolitik; dapat dialihkan ke Native Catalog.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_candidate_knowledge`.

### 33. `list_candidate_knowledge_sections`

**Deskripsi resmi dari docstring:** Enumerate ALL indexed evidence sections and record counts for a candidate; not limited to full-text matches.

**Signature:**

```python
list_candidate_knowledge_sections(candidate_id: str, limit: int = 100) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str` | Wajib | Identitas kandidat persisted yang persis. |
| `limit` | `int` | `100` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |

**Output / respons:** `status`, `candidate_id`, `sections[]` (`section`,`records`), `has_more_sections`, hashes dan `runtime_verified=false`.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_candidate_knowledge_sections`.

### 34. `get_candidate_knowledge_evidence`

**Deskripsi resmi dari docstring:** Retrieve immutable candidate evidence by exact digest, page by page, with checksum and source provenance.

**Signature:**

```python
get_candidate_knowledge_evidence(candidate_id: str, evidence_sha256: str, offset: int = 0, max_chars: int = 16000) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str, evidence_sha256: str` | Wajib | Identitas kandidat persisted yang persis. |
| `offset` | `int` | `0` | Posisi awal pagination dalam satuan khusus tool (karakter atau record). |
| `max_chars` | `int` | `16000` | Batas panjang potongan source/evidence. |

**Output / respons:** `status`, `candidate_id`, `section`, `ordinal`, `evidence_sha256`, `payload_chunk`, `offset`, `next_offset`, `total_chars`, `complete` dan hashes.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_candidate_knowledge_evidence`.

### 35. `list_candidate_knowledge_records`

**Deskripsi resmi dari docstring:** Browse every indexed evidence digest in a section, including content not included in full-text search.

**Signature:**

```python
list_candidate_knowledge_records(candidate_id: str, section: str, offset: int = 0, limit: int = 50) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str` | Wajib | Identitas kandidat persisted yang persis. |
| `section` | `str` | Wajib | Section evidence/index/native candidate. |
| `offset` | `int` | `0` | Posisi awal pagination dalam satuan khusus tool (karakter atau record). |
| `limit` | `int` | `50` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |

**Output / respons:** `status`, `candidate_id`, `section`, `records[]` (`ordinal`,`procedure`,`object_node`,`evidence_sha256`), `next_offset` dan hashes.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_candidate_knowledge_records`.


## Native candidate SQLite

### 36. `search_native_candidate_catalog`

**Deskripsi resmi dari docstring:** Find procedures and cross-candidate relationships in the small global catalog.

**Signature:**

```python
search_native_candidate_catalog(query: str, candidate_id: str | None = None, section: str | None = None, limit: int = 20) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `candidate_id` | `str \| None` | `None` | Identitas kandidat persisted yang persis. |
| `section` | `str \| None` | `None` | Section evidence/index/native candidate. |
| `limit` | `int` | `20` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |

**Output / respons:** `status`, `results[]` (`candidate_id`,`section`,`ordinal`,`name`,`context`,`source_sha`,`analysis_fingerprint`,`candidate_zip_sha256`), `runtime_verified=false`.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_native_candidate_catalog`.

### 37. `list_native_candidate_sections`

**Deskripsi resmi dari docstring:** Enumerate ALL native SQLite fields and member counts, including fields not indexed in catalog.

**Signature:**

```python
list_native_candidate_sections(candidate_id: str) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str` | Wajib | Identitas kandidat persisted yang persis. |

**Output / respons:** `status`, `candidate_id`, `sections[]` (`section`,`kind`,`member_count`), `detail_sha256`, `source_sha`, `runtime_verified=false`.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_native_candidate_sections`.

### 38. `list_native_candidate_records`

**Deskripsi resmi dari docstring:** Browse every member in the original native candidate SQLite without omitting any details.

**Signature:**

```python
list_native_candidate_records(candidate_id: str, section: str, offset: int = 0, limit: int = 50) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str` | Wajib | Identitas kandidat persisted yang persis. |
| `section` | `str` | Wajib | Section evidence/index/native candidate. |
| `offset` | `int` | `0` | Posisi awal pagination dalam satuan khusus tool (karakter atau record). |
| `limit` | `int` | `50` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |

**Output / respons:** `status`, `candidate_id`, `section`, `records[]` (`ordinal`,`member_name`,`evidence_sha256`,`payload_chars`), `total_records`, `next_offset` dan `detail_sha256`.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_native_candidate_records`.

### 39. `get_native_candidate_evidence`

**Deskripsi resmi dari docstring:** Read exact original evidence pages, bound to the candidate ZIP SHA-256 and native file hash.

**Signature:**

```python
get_native_candidate_evidence(candidate_id: str, section: str, ordinal: int, offset: int = 0, max_chars: int = 16000, expected_sha256: str | None = None) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str` | Wajib | Identitas kandidat persisted yang persis. |
| `section` | `str` | Wajib | Section evidence/index/native candidate. |
| `ordinal` | `int` | Wajib | Ordinal member dalam SQLite candidate. |
| `offset` | `int` | `0` | Posisi awal pagination dalam satuan khusus tool (karakter atau record). |
| `max_chars` | `int` | `16000, expected_sha256: str \| None = None` | Batas panjang potongan source/evidence. |

**Output / respons:** `status`, `candidate_id`, `section`, `ordinal`, `member_name`, `payload_chunk`, `offset`, `next_offset`, `total_chars`, `complete`, `evidence_sha256`, `detail_sha256`, `source_sha`, `analysis_fingerprint`, `candidate_zip_sha256`, `runtime_verified=false`.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `get_native_candidate_evidence`.

---

## Contoh pemakaian konseptual (bukan urutan wajib)

- Pertanyaan tanpa ID objek: AI dapat mulai dari `search_symbols`, `discover_business_process`, `search_object_source` atau `search_native_candidate_catalog`, lalu memverifikasi identitas lewat source.
- Kondisi/error posting: baca `get_procedure_source`, periksa `explain_condition`, `find_callers` / `find_callees`, gunakan `trace_process_recursive` bila relevan; pahami asal nilai dan branch sebelum mengklaim sebab-akibat.
- Candidate SQLite: jika search tidak menemukan evidence, jelajahi `list_native_candidate_sections` → `list_native_candidate_records` → `get_native_candidate_evidence` berdasarkan digest dan pagination.
- Rekonstruksi BPR hanya materi pendukung; jika incomplete atau tidak tersedia, AI bebas membaca original NAV source tanpa `orchestrate_business_process`.

## Referensi sumber dan pemeliharaan

- Registrasi API dan docstring: [`src/nav_ai/mcp_server.py`](src/nav_ai/mcp_server.py).
- Validasi argumen, error dan envelope: [`src/nav_ai/agent_contract.py`](src/nav_ai/agent_contract.py).
- Specialist agents: [`src/nav_ai/agent_tools.py`](src/nav_ai/agent_tools.py).
- Candidate knowledge/native catalog: [`src/nav_ai/candidate_knowledge.py`](src/nav_ai/candidate_knowledge.py) dan [`src/nav_ai/native_candidate_catalog.py`](src/nav_ai/native_candidate_catalog.py).
- Immutable snapshot dan trace: [`src/nav_ai/knowledge_snapshot.py`](src/nav_ai/knowledge_snapshot.py), [`src/nav_ai/investigation_trace.py`](src/nav_ai/investigation_trace.py).
- BPR: [`src/nav_ai/reconstruction_registry.py`](src/nav_ai/reconstruction_registry.py), [`src/nav_ai/reconstruction_search.py`](src/nav_ai/reconstruction_search.py), [`src/nav_ai/reconstruction_retrieval.py`](src/nav_ai/reconstruction_retrieval.py).

**Status AQ:** inventaris tool bukan acceptance Answer Quality; P2 multi-tool investigation, cross-session consistency dan untouched semantic holdout masih memerlukan verifikasi terpisah. Tidak ada perubahan `datascrip`, OAuth, staging, production, atau konfigurasi workflow melalui dokumen ini.
