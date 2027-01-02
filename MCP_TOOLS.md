# NAV2015 MCP — Complete Tool Reference (`MCP_TOOLS.md`)

**Sumber:** `src/nav_ai/mcp_server.py` pada branch `feature/nav-history-git-diff-20270102`. **Diperbarui:** 2 Januari 2027.

**Cakupan branch ini:** 50 implementasi tools: 33 terlihat oleh AI dan 17 hanya internal. Empat pembaca knowledge index monolitik tetap internal sampai dependensinya tersedia. Koneksi MCP yang sedang berjalan mungkin memakai versi deployment lebih lama; selalu verifikasi `tools/list` yang sesungguhnya.

## Temporal NAV source tools (branch ini — staging)

| Tool | Parameter | Fungsi dan batas verifikasi |
|---|---|---|
| `get_nav_source_history_status` | Tidak ada | Menampilkan database history privat, jumlah snapshot dan commit terakhir yang terindeks. Tidak mengklaim cocok dengan HEAD GitHub tanpa pembandingan langsung. |
| `search_nav_source_history` | `query?: str`, `object_key?: str`, `limit?: int`, `offset?: int` | Mencari metadata perubahan dan delta procedure/field secara tekstual. Bukan semantic retrieval penuh dan bukan bukti efek bisnis. |
| `get_nav_source_change_report` | `commit_sha?: str`, `limit?: int` | Laporan perubahan per snapshot Git; tanggal source NAV dan tanggal commit terpisah, tidak mengklaim perubahan telah di-deploy. |
| `get_nav_source_diff` | `before_commit: str`, `after_commit: str`, `object_key: str`, `procedure?: str`, `context_lines?: int` (0–20), `offset?: int`, `max_chars?: int` (200–12000) | Patch C/AL original berformat unified diff (`---`, `+++`, `@@`, `+`, `-`), SHA-256 sumber sebelum/sesudah dan line number absolut; untuk procedure tertentu atau seluruh object; paging `next_offset` jika panjang. Hanya original source, bukan diff buatan AI. Perubahan EOL/encoding saja dilaporkan eksplisit meski tidak ada hunk teks. |
| `get_nav_change_log` | `object_key?: str`, `limit?: int` (1–50), `offset?: int`, `include_diff?: bool`, `context_lines?: int` | Log kronologi terbalik untuk **perubahan antar-snapshot** (baseline dikecualikan). Menyertakan commit, parent commit, source SHA sebelum/sesudah dan jenis perubahan. `include_diff=true` hanya bila `object_key` diketahui dan `limit<=5`; tiap entri berisi patch terverifikasi dan pembatasan panjang. |
| `read_nav_historical_object_source` | `commit_sha: str`, `object_key: str`, `offset?: int`, `max_chars?: int` | Membaca C/AL original dari snapshot spesifik, memverifikasi hash source bytes, mengembalikan offset berikutnya jika dipotong. |
| `compare_nav_historical_object_versions` | `before_commit: str`, `after_commit: str`, `object_key: str`, `max_symbols?: int` | Membandingkan dua snapshot yang diindeks berdasarkan SHA source, menjelaskan perubahan procedure/field, CFG dan aliran data secara statis. Mengembalikan error jelas bila commit tidak dikenal, object hilang di kedua snapshot, atau hash source tidak valid. Tidak membuktikan runtime/deploy. |

| `trace_nav_historical_call_impact` | `before_commit: str`, `after_commit: str`, `object_key: str`, `procedure_name: str`, `max_depth?: int`, `max_candidates?: int` | Menelusuri kemungkinan pemanggil procedure hingga dua tingkat pada dua snapshot, hanya bila original-source SHA dan binding receiver/arity valid. Edge bukan bukti eksekusi runtime atau dampak bisnis aktual. |\n\nHistory database dikonfigurasi dari server melalui `NAV_HISTORY_DATABASE`; client MCP tidak boleh menentukan path filesystem. Sumber harus dipublikasikan ke storage privat dan hanya dapat dibaca oleh MCP yang telah terautentikasi. Jika belum dikonfigurasi, tools mengembalikan `NAV_HISTORY_UNAVAILABLE` (bukan berpura-pura source tersedia).

Snapshot pertama merupakan **baseline**, bukan perubahan object yang terjadi pada tanggal commit awal. Snapshot berikutnya dibaca dari ZIP Git commit sesudah baseline. Runtime execution, deployment, dan efek bisnis bersifat **Unknown** kecuali ditopang evidence tambahan.

## Prinsip desain

**Model AI mengendalikan investigasi**: memahami pertanyaan, memilih tool, iterasi pencarian, memeriksa source, dan menyusun jawaban. **MCP menyediakan evidence & analysis tools**; tidak mengharuskan urutan tool dan tidak mengambil alih penalaran model. `orchestrate_business_process` hanyalah helper opsional.

Seluruh tool menggunakan anotasi MCP `read_only_hint=True`, `open_world_hint=False`. Informasi static analysis, BPR, index hit, literal, CALL graph dan citations **bukan bukti runtime execution**. Validasi klaim dilakukan dari original C/AL source dan provenance; jika evidence belum memadai, nyatakan kondisi tersebut.

## Kontrak identifier NAV yang konsisten

Seluruh **14 source/graph tool** yang menerima `target` (atau `query` untuk `search_nav_object_source_previews`) menggunakan satu syntax normalizer dari `object_resolver.canonical_nav_identity`. Bentuk `Table291` dan `Table 291` identik; demikian pula `Codeunit80.Post` dan `Codeunit 80.Post`, `Page42.Release` dan `Page 42.Release`. Hasil diseragamkan ke bentuk `Type Number.Procedure` sebelum source/index lookup. Case nama procedure tidak diubah. Nama bisnis yang tidak memuat object type+ID tetap diselesaikan melalui symbol index; hasil ambigu tetap memerlukan identitas yang dipilih dari evidence. `candidate_id` bukan target NAV sehingga tidak diproses sebagai object ID.

## Vocabulary untuk AI baru (istilah bukan bagian dari NAV standar)

Konsep **candidate** dalam pipeline ini bukan NAV business entity atau object type. Ada dua penggunaan yang harus dipisahkan:

| Istilah | Definisi dan sumber identifier |
|---|---|
| `NAV object` | Table, Page, Codeunit, Report, dan object C/AL lain yang didefinisikan NAV. Identitas diperoleh dari symbol/source search. |
| `procedure` | C/AL function/trigger milik object; metadata terindeks dan implementasi source adalah dua jenis evidence berbeda. |
| `ranked entrypoint candidate` | Hipotesis lokasi source untuk proses yang sedang ditanyakan. Bukan hasil analisis yang sudah disimpan. |
| `analysis candidate` | Unit analisis internal pipeline yang dapat memiliki persisted evidence. **Bukan** jenis object/record NAV. |
| `candidate_id` | Kunci penyimpanan analysis candidate; diperoleh dari candidate registry/catalog/search, bukan dari field transaksi NAV. |
| `candidate result` | Hasil analisis statis yang disimpan untuk candidate tersebut; tidak berarti proses telah dieksekusi. |
| `Native Candidate SQLite` | Penyimpanan detail analisis per candidate, berisi section/member/payload. |
| `Global Candidate Catalog` | Indeks tipis lintas candidate; hasil pencarian bukan seluruh evidence. |
| `section` / `ordinal` | Kategori dan posisi member dalam penyimpanan evidence; bukan object type atau nomor procedure NAV. |
| `evidence_sha256` | Hash payload evidence tertentu; bukan hash original source. |
| `source_sha` | Fingerprint source material asal. |
| `analysis_fingerprint` | Identitas parameter/input yang membentuk hasil analisis. |
| `knowledge_generation` | Snapshot immutable yang mengikat original source, index, dan dependency. |
| `reconstruction` / BPR | Rekonstruksi statis bisnis dari evidence; bukan observasi runtime. |
| `CALL edge` / CFG | Hubungan pemanggilan / jalur kontrol yang *mungkin* ditempuh; bukan bukti runtime. |

### Perbandingan tool yang nama atau tujuannya mirip

| Kebutuhan evidence | Tool yang cocok | Perbedaan utama |
|---|---|---|
| Metadata object NAV | `lookup_nav_object_metadata` | Metadata/index identity; tidak dimaksudkan untuk membuktikan statement C/AL. |
| Implementasi object NAV | `read_nav_object_cal_source` | Membaca original C/AL, termasuk deklarasi dan trigger. |
| Metadata procedure NAV | `lookup_nav_procedure_metadata` | Identitas/index/references; bukan implementasi lengkap. |
| Statement procedure NAV | `read_nav_procedure_cal_source` | Source asli untuk IF/CASE/ERROR/VALIDATE/assignment/CALL. |
| Struktur lengkap satu object | `inspect_nav_object_structure` | Audit deklarasi dan member source dalam bentuk terstruktur. |
| Evidence asli dari persisted analysis | `read_native_candidate_evidence_by_ordinal` | Derived, stored analysis; bukan jaminan raw procedure source. |
| Symbol NAV asli | `search_nav_source_symbols` | Index native source, bukan candidate catalog. |
| Persisted candidate analysis | `search_native_candidate_catalog` | Index derived candidate evidence, bukan native NAV business record. |
| Incoming vs outgoing graph | `find_nav_direct_callers` vs `find_nav_direct_callees` | Caller → target vs target → callee; keduanya statis. |

### Apakah `data_dir` diperlukan?

Nama parameter **aktual adalah `data_dir`**, bukan `dir_data`. Parameter ini mempertahankan konfigurasi **root directory** bagi source NAV, symbol search index dan dependency graph—biasanya `data/`. Ia berguna ketika menjalankan CLI/server lokal dengan layout berbeda atau fixture unit/integration test. Ia **bukan** field bisnis NAV dan bukan parameter yang perlu diputuskan model ketika menjawab pertanyaan.

Pada immutable snapshot, `KnowledgeSnapshot.tool` me-resolve `data_dir` menjadi root dalam generation aktif serta **menolak path override berbeda**. Karena itu, model sebaiknya **menghilangkan argument `data_dir`** dari panggilan biasa dan membiarkan default `"data"`. Menghapus parameter sepenuhnya sekarang akan merusak pemanggil lama, local testing, serta kode yang masih memakai kontrak tersebut. Strategi aman adalah menganggapnya **advanced/internal compatibility parameter** sampai semua pemanggil diaudit dan API versi baru diputuskan.

Parameter `results_dir` dan `candidate_results_dir` juga merupakan lokasi penyimpanan backend, bukan parameter bisnis.

### Bagaimana model menemukan seluruh informasi ini?

`MCP_TOOLS.md` untuk manusia. Model membaca descriptions dan input schemas yang diiklankan oleh server pada `tools/list`; seluruh **40 docstring** sekarang menjelaskan **Use when**, **Contrast**, **Inputs**, **Returns**, dan **Evidence boundary**. `describe_datascrip_source_inventory` mengembalikan vocabulary lengkap dan guidance opsional bila dipanggil. Tidak ada urutan tool wajib.

## Transport, bentuk output dan error

**A. Contract-envelope tools** (fungsi melalui `agent_contract.call_tool`): respons biasanya mengandung `contract_version`, `tool_name`, `status`, `result`, `error`. `result` bersifat khusus per tool; `status=success` bukan semantic answer correctness. Error dapat mengandung `code`, `message`, `retryable`, `remediation`, dan `candidates`, mis. `NOT_FOUND`, `INDEX_UNAVAILABLE`, `AMBIGUOUS_NAV_TARGET`. Beberapa kegagalan validasi dipropagasikan sebagai MCP `isError`.

**B. Direct-return tools** (BPR, composite, candidate/native, context): mengembalikan dict top-level khusus masing-masing, tidak selalu mempunyai envelope `result`. Periksa `status`, `complete`, `truncated`, `next_offset`, `has_more`, serta kondisi partial/unavailable.

**C. Knowledge-bound provenance**: untuk deployment dengan immutable `KnowledgeSnapshot` aktif, respons ditambah `knowledge_generation`, `knowledge_snapshot`, serta `investigation_trace` dengan `schema_version=nav-mcp-tool-trace-v1`, `event_id`, nama tool, parameter aman, durasi, ringkasan status, dan hash yang tersedia. Query/path tidak disalin ke trace, `model_decision_rationale=not_observed_by_mcp`, `session_correlation=client_managed`, `trace_persisted=false`. Server legacy tanpa snapshot belum tentu memiliki trace.

**D. Proof boundary**: `answer_gate.ready` pada composite adalah legacy mandatory-evidence presence, bukan bukti semantik. Periksa `answer_contract.answer_semantically_verified` dan completeness. `runtime_verified=false` berarti analisis statis.

**E. Source of truth**: signature/default dan docstring di bawah berasal dari source registrasi. Ringkasan output berasal dari return contract/implementasi; **bukan output JSON Schema formal yang identik untuk setiap status**. Validasi rentang parameter khusus tool tetap berada di implementation/`agent_contract.py`.

## Kebijakan visibilitas model AI (AQ branch)

**39 implementasi tetap di source; hanya 31 tool muncul di MCP `tools/list`.** Delapan endpoint berikut disembunyikan melalui `@tool(expose=False)`, tidak dihapus:

- **7 direct BPR retrieval:** `search_reconstruction_sections`, `search_business_knowledge`, `retrieve_business_evidence`, `list_reconstruction_artifacts`, `get_reconstruction_artifact`, `get_analysis_coverage`, dan `get_business_process_reconstruction`.
- **1 BPR-dependent composite:** `orchestrate_business_process`, karena implementasinya otomatis memanggil `retrieve_business_evidence` dan dapat menjalankan discovery serta graph analysis berulang.

Semua backend helper dan original-source evidence tetap tersedia. Hidden tools tidak muncul pada `tools/list` atau sebagai endpoint `tools/call` pada server versi AQ yang baru. Ini **tidak** mengubah plugin yang sudah ter-deploy tanpa deployment terpisah.

### Evaluasi tiga tool yang fungsinya beririsan

| Tool | Visibilitas | Fungsi aktual | Risiko atau batasan |
|---|---|---|---|
| `discover_nav_entrypoint_candidates` | **Visible** | Menemukan dan memberi ranking kemungkinan entrypoint NAV dari symbol/source index, dengan graph hints satu-hop. | Hasil ranking hanya hipotesis; tidak memeriksa source lengkap, CFG, atau runtime. |
| `analyze_nav_entrypoint_call_graph` | **Visible** | **Menjalankan `discover_nav_entrypoint_candidates` lagi secara internal**, lalu traversal CALL graph dan agregasi Table usage dengan batas depth/nodes. | Jika AI memanggil discovery dulu, pencarian dapat diulang. Tool belum menerima target terpilih untuk menghindari re-discovery. |
| `orchestrate_business_process` | **Hidden (backend retained)** | Composite multi-step yang membaca BPR internal, dapat memanggil discovery, graph analysis, source readers, dan reasoning planner. | Mengulangi tool lain dan menjadikan BPR sebagai salah satu titik awal; tidak menjamin semantic correctness. |

**Keputusan:** pertahankan dua kemampuan yang berbeda (entity discovery dan bounded graph analysis) untuk AI. Sembunyikan composite yang bergantung pada BPR agar model tidak kembali ke alur BPR melalui endpoint lain. Internal BPR/report code tetap dapat digunakan dalam pengujian backend, tetapi bukan tool pilihan AI.

**Catatan generalisasi:** masalah ranking di discovery tidak diselesaikan hanya dengan menyembunyikan tool. `analyze_nav_entrypoint_call_graph` juga mewarisi kelemahan discovery internal. Perbaikan berikutnya sebaiknya mendukung explicit source-verified root untuk graph analysis, tanpa mapping pertanyaan spesifik.

## Ringkasan tool

| Kelompok | Jumlah | Tool |
|---|---:|---|
| Dataset & discovery | 4 | `describe_datascrip_source_inventory`, `search_nav_source_symbols`, `discover_nav_entrypoint_candidates`, `search_nav_object_source_previews` |
| Original source & object inspection | 5 | `lookup_nav_object_metadata`, `lookup_nav_procedure_metadata`, `read_nav_object_cal_source`, `read_nav_procedure_cal_source`, `inspect_nav_object_structure` |
| CALL, CFG & impact | 9 | `find_nav_direct_callers`, `find_nav_direct_callees`, `trace_nav_transitive_callers`, `find_nav_table_references`, `analyze_nav_procedure_conditions`, `trace_nav_bounded_call_paths`, `trace_nav_recursive_call_graph`, `inspect_nav_call_graph_checkpoint`, `analyze_nav_entrypoint_call_graph` |
| Business reconstruction & composite evidence | 8 | `search_reconstruction_sections`, `search_business_knowledge`, `retrieve_business_evidence`, `orchestrate_business_process`, `list_reconstruction_artifacts`, `get_reconstruction_artifact`, `get_analysis_coverage`, `get_business_process_reconstruction` |
| Specialist agents | 3 | `list_nav_specialist_capabilities`, `delegate_nav_source_analysis`, `delegate_nav_issue_diagnosis` |
| Persisted candidate & knowledge | 6 | `list_candidate_analysis_reports`, `read_candidate_analysis_report`, `search_indexed_candidate_evidence`, `list_indexed_candidate_sections`, `read_indexed_candidate_evidence_by_digest`, `list_indexed_candidate_records` |
| Native candidate SQLite | 4 | `search_native_candidate_catalog`, `list_native_candidate_sections`, `list_native_candidate_records`, `read_native_candidate_evidence_by_ordinal` |
| **Total** | **39** | |

---

## Detail seluruh tool


## Dataset & discovery

### 1. `describe_datascrip_source_inventory`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Describe the available Datascrip dataset, evidence indexes, candidate domains and provenance. Optional orientation tool; the AI may directly select any other appropriate MCP tool. For multi-part questions, continue investigating unresolved caller/callee, branches, lineage, enumeration and active configuration as relevant; assess_nav_evidence_sufficiency optionally audits original-source references but does not decide when the model stops. Dataset readiness does not establish a business answer. Use when: Need dataset readiness, source availability or definitions of internal terms before selecting evidence tools. Contrast: Unlike a source reader, this returns orientation, not a procedure implementation. Inputs: No arguments. Returns: Dataset availability, source/index summary, terminology and optional capability hints. Evidence boundary: Never treat availability as proof of business behavior.

**Signature:**

```python
describe_datascrip_source_inventory() -> dict[str, Any]
```

**Parameter:**

Tidak ada parameter.

**Output / respons:** Metadata dataset, indeks evidence, domain kandidat, orientasi source dan status ketersediaan; bukan business answer.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `describe_datascrip_source_inventory`.

### 2. `assess_nav_evidence_sufficiency`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Audit independently re-read original NAV C/AL source locations against client-supplied proof requirements and identify remaining evidence gaps. Optional verification aid; the AI remains investigation controller and chooses its own tool order and stop decision. Use when: Check whether claims or question subparts have grounded source references and what still needs investigation. Contrast: Unlike read_nav_object_cal_source it audits a set of references; unlike analyze_nav_procedure_conditions it does not establish CFG or causal execution. Inputs: Provide company, unique requirements with evidence_kind, observations with requirement_id, original-source object or qualified Object.Procedure target (copy the read_nav_procedure_cal_source target unchanged; procedure lines are verified against its exact scope), absolute line, source_sha256 and exact statement, optional unresolved gaps; data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Returns: Independently source-attested citation coverage, unresolved requirements, and optional next-tool suggestions. Optional structural_claim on an observation supports kind=guarded_call with exact condition, Boolean outcome, receiver, and procedure; it checks only an original-source CFG guard at the specified qualified procedure CALL line and returns Verified/Contradicted/Unknown for that narrow structural relation. This does not verify the model's business conclusion. Evidence boundary: An attested line is not a semantically verified claim, complete enumeration, runtime execution or active configuration; NEVER treat coverage as approval to stop.

**Signature:**

```python
assess_nav_evidence_sufficiency(company: str, requirements: list[dict], observations: list[dict], unresolved: list[dict] | None = None, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset source NAV. |
| `requirements` | `list[dict]` | Wajib | 1–24 sub-kebutuhan dengan `id` unik, `evidence_kind` (source_statement, branch_condition, call_relation, data_lineage, mutation, enumeration, configuration, runtime). |
| `observations` | `list[dict]` | Wajib | Maksimal 48 observasi dengan `requirement_id`, `target` canonical object, `line` absolut, `source_sha256`, dan potongan `statement` persis dari source. |
| `unresolved` | `list[dict] \| None` | `None` | Gap yang diketahui, tiap entri punya `requirement_id` dan `reason`. |
| `data_dir` | `str` | `"data"` | Backend source root; immutable snapshot membatasi override. |

**Output / respons:** Status atestasi source per requirement, hasil pemeriksaan original line/hash, `unresolved`, alat investigasi lanjutan yang opsional, `independent_semantic_answer_verified=false`, dan `stop_decision=model_owned`.

**Batasan:** Audit ini **hanya** memvalidasi lokasi dan isi source per baris, bukan kecukupan semantik klaim, CFG transitive, hasil runtime, atau kelengkapan requirement yang disusun model. Jangan menginterpretasi coverage 100% sebagai jawaban yang benar.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `assess_nav_evidence_sufficiency`.

### 3. `retrieve_nav_source_body_evidence`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Retrieve source-backed C/AL procedure-body condition/effect statements using an immutable full original-source FTS5 index, without symbol-based object prefiltering. Use when: Entry-point name discovery misses causal source or a business question asks for conditions, assignments, validation, errors, return values or data changes without naming a procedure. Contrast: Unlike discover_nav_entrypoint_candidates this reads original C/AL procedure bodies and retains exact SHA-256/line citations; unlike analyze_nav_procedure_conditions it retrieves possible procedure identities, it does not verify CFG or variable propagation. Inputs: Company and natural-language question; data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Optional budgets max_objects (1..32, legacy fallback), limit (1..20), plus search_terms (up to 12 model-generated search expressions for multilingual retrieval, not business mappings; preserve the original question and supply short source-language noun/verb concept groups, including alternative translations when uncertain; terms are hypotheses, not asserted source facts), and candidate_offset (bounded original-source candidate pagination for evidence expansion; follow next_candidate_offset when incomplete). Returns: Bounded ranked original-source matches, verified index-source digest, scan gaps, and per-hit next_tool_arguments that can be passed unchanged to original-source and object-structure readers; qualified procedure readers, callers/callees, and condition tools are offered only for source-resolved procedures, not ambiguous triggers. For identity-only matches inspect direct callees and callers; no matching executable statement was established. Evidence boundary: A source statement overlapping the question is only a candidate; not proof of branch execution, business classification, complete corpus coverage or causal answer. Original-source scan limits are explicit; AI may perform further tool calls freely.

**Signature:**

```python
retrieve_nav_source_body_evidence(company: str, query: str, data_dir: str = "data", max_objects: int = 24, limit: int = 10, search_terms: list[str] | None = None, candidate_offset: int = 0) -> dict[str, Any]
```

**Output:** Immutable full original-source FTS5 procedure/trigger search with source digest verification and bounded original C/AL statement evidence with absolute C/AL line references, SHA-256, indexed pool coverage, extraction gaps and explicit `question_answer_verified=false`. Does not claim complete CFG, runtime execution or semantic answer proof.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `retrieve_nav_source_body_evidence`.

### 4. `analyze_nav_semantic_claims`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Analyze original C/AL record filter predicates, FIND/EXIT relationships, optional caller effects and narrow semantic claims without inferring entity classification from process selection. Use when: A NAV answer depends on SETFILTER, SETRANGE, record selection, boolean return, caller or classification claims. Contrast: Unlike analyze_nav_procedure_conditions this returns normalized filter polarity and claim assessment, not general CFG; unlike assess_nav_evidence_sufficiency it examines semantic relations rather than citation coverage. Inputs: Company, canonical procedure target, optional structured claims (kind, field, value, line), optional canonical caller object target; data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Returns: Source-backed predicates, record operations, caller relations, claim status Verified/Contradicted/Unknown and limitations. Evidence boundary: Predicate selection does not establish business category, which branch ran, exhaustive configuration or runtime effects.

**Signature:**

```python
analyze_nav_semantic_claims(company: str, target: str, claims: list[dict] | None = None, caller_target: str | None = None, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Source NAV terpilih. |
| `target` | `str` | Wajib | Identitas `ObjectTypeID.Procedure` yang sudah ditemukan dari evidence. |
| `claims` | `list[dict] \| None` | `None` | Maksimal 24 klaim terstruktur dengan `kind`, `field`, `value`, optional `line` dan `claim_id`; jenis `selected_by_filter`, `excluded_by_filter`, `entity_classification`, `caller_effect`. |
| `caller_target` | `str \| None` | `None` | Object/procedure caller untuk ditelusuri pada original source; tidak diasumsikan otomatis. |
| `data_dir` | `str` | `"data"` | Root original source server, dibatasi immutable snapshot. |

**Output:** Normalisasi predicate `SETFILTER/SETRANGE`, record operasi `FINDFIRST/ISEMPTY`, keluaran Boolean yang tampak, relasi caller, dan verifikasi klaim sempit `Verified`, `Contradicted`, atau `Unknown`.

**Batasan:** Seleksi record tidak membuktikan klasifikasi entitas bisnis; unsupported filter, missing caller/source, dan runtime effect tidak diklaim terverifikasi. Analyzer bersifat bounded; tidak menggantikan penyelesaian CFG/interprocedural penuh.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `analyze_nav_semantic_claims`.

### 5. `search_nav_source_symbols`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Look up indexed NAV object, field, variable and procedure symbols and source locations. Suitable for entity discovery; returned names are candidate identities, not verified causal or runtime effects. Continue with original source tools when evidence is insufficient. Use when: Find NAV object/field/procedure names and canonical identity from text. Contrast: Unlike read_nav_procedure_cal_source, an index hit does not include the exact implementation. Inputs: Pass company and a descriptive query; data_dir is optional backend storage root. Returns: Indexed symbol candidates and source locations. Evidence boundary: Verify the relevant original C/AL before causal claims. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides.

**Signature:**

```python
search_nav_source_symbols(company: str, query: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `query` | `str` | Wajib | Teks pencarian/pertanyaan; hindari menyimpulkan fakta hanya dari hasil ranking. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: simbol terindeks, canonical identities dan lokasi original source. Hit pencarian belum membuktikan relevansi kausal.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_nav_source_symbols`.

### 6. `discover_nav_entrypoint_candidates`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Discover ranked possible NAV business-process entrypoints, graph references and source limitations from a natural-language query. This is identity discovery only (with possible one-hop graph hints), not a deep graph analysis. Useful for unknown entities, but not a compulsory starting point; inspect original source to confirm relevance. Use when: Find potential NAV business entrypoints without knowing an object ID. Contrast: Unlike search_business_knowledge, this discovers source-indexed objects rather than only reports. Inputs: Supply company and natural-language query; data_dir optional index root. Returns: Ranked entrypoint candidates, matched symbols and structural limits. Evidence boundary: Candidate ranking is not verified flow or executed behavior. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. Terminology: a ranked entrypoint candidate is a possible target hypothesis; it is not automatically a persisted analysis candidate or verified answer.

**Signature:**

```python
discover_nav_entrypoint_candidates(company: str, query: str, data_dir: str = "data", candidate_results_dir: str | None = None) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `discover_nav_entrypoint_candidates`.

### 7. `search_nav_object_source_previews`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Find canonical NAV source objects with bounded original source preview. Use when: Locate canonical NAV objects and obtain bounded previews of original source. Contrast: Unlike search_nav_source_symbols it returns source snippets; unlike read_nav_object_cal_source it searches rather than opens a known target. Inputs: Supply company/query plus optional pagination. Returns: Matches, canonical object references and bounded source preview. Evidence boundary: Confirm precise procedure/source spans before causal conclusions. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
search_nav_object_source_previews(company: str, query: str, data_dir: str = "data", limit: int = 10, offset: int = 0, max_chars: int = 16000) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_nav_object_source_previews`.


## Original source & object inspection

### 8. `lookup_nav_object_metadata`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Inspect indexed NAV object identity and metadata by canonical target or indexed name. For unknown names, use any suitable symbol/source discovery tool; ambiguous names require source-backed disambiguation before causal claims. Use when: Identify a NAV object and inspect indexed metadata, dependencies and structure. Contrast: Unlike read_nav_object_cal_source it is a metadata lookup, not exact C/AL statements. Inputs: Get canonical object target from search_nav_source_symbols/discover_nav_entrypoint_candidates or known NAV object identity. Returns: Indexed object identity, available attributes and dependencies. Evidence boundary: Use read_nav_object_cal_source/inspect_nav_object_structure when exact declarations, assignments or triggers matter. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
lookup_nav_object_metadata(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: metadata identitas objek dan dependency terindeks.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `lookup_nav_object_metadata`.

### 9. `lookup_nav_procedure_metadata`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Get indexed details and source evidence for one NAV procedure. Use when: Identify a NAV C/AL procedure and inspect its indexed metadata and references. Contrast: Unlike read_nav_procedure_cal_source it is metadata/index evidence, not the exact executable body. Inputs: Provide canonical procedure target found from indexed object/symbol discovery. Returns: Indexed procedure identity, structural references and source pointers. Evidence boundary: Use read_nav_procedure_cal_source to verify IF/CASE, assignments, ERROR, VALIDATE and data mutations. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
lookup_nav_procedure_metadata(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: identitas procedure, metadata dan indexed source evidence.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `lookup_nav_procedure_metadata`.

### 10. `read_nav_object_cal_source`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Read original NAV object source. Requested lines are relative to the object; citations use absolute export lines. Use when: Read the original C/AL text of an NAV object, including its declarations and triggers. Contrast: Unlike lookup_nav_object_metadata it exposes exact statements, not just indexed metadata. Inputs: Pass company/object target; start_line/end_line are object-relative; use max_chars for bounded reads. Returns: Original source excerpt, absolute export citations, source hash and pagination. Evidence boundary: A source excerpt may omit relevant procedure lines; paginate or use read_nav_procedure_cal_source. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
read_nav_object_cal_source(company: str, target: str, data_dir: str = "data", start_line: int = 1, end_line: int | None = None, max_chars: int = 16000) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `read_nav_object_cal_source`.

### 11. `read_nav_procedure_cal_source`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Read exact NAV procedure source, signature, line citation and source hash. Use when: Read the exact original C/AL implementation of one NAV procedure. Contrast: Unlike lookup_nav_procedure_metadata it exposes IF/CASE, assignment, ERROR, VALIDATE and CALL statements for verification. Inputs: Pass company and canonical procedure target obtained via symbol/discovery tools. Returns: Procedure signature/body, original-source lines, provenance, and when present source-backed predicate/record-operation semantics. Evidence boundary: Source code establishes possible logic, not a specific runtime branch being executed. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
read_nav_procedure_cal_source(company: str, target: str, data_dir: str = "data", max_chars: int = 16000) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `read_nav_procedure_cal_source`.

### 12. `inspect_nav_object_structure`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Audit NAV source structure, fields, keys, triggers, variables, procedures, declarations and source provenance. Use when: Enumerate original-source declarations, fields, keys, triggers and procedures of one NAV object. Contrast: Unlike lookup_nav_object_metadata it audits the underlying C/AL structure; unlike read_nav_object_cal_source it organizes extracted members. Inputs: Provide verified NAV object target. Returns: Source-audited structure, signatures, counts and provenance. Evidence boundary: Extracted structure must not be mistaken for execution order. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
inspect_nav_object_structure(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: source audit atas fields, keys, triggers, variables, procedures, sections, counts, dependency dan provenance.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `inspect_nav_object_structure`.


## CALL, CFG & impact

### 13. `find_nav_direct_callers`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Find direct CALL edges into an object or procedure. Use when: Discover direct callers of a known NAV object/procedure. Contrast: Unlike find_nav_direct_callees it searches incoming CALL edges; unlike trace_nav_transitive_callers it is not transitive. Inputs: Provide canonical object or procedure target from a source-backed search. Returns: Incoming direct edges with source references where available. Evidence boundary: An edge means possible invocation, not confirmed runtime execution. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
find_nav_direct_callers(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: incoming direct CALL edges; bukan runtime calls.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `find_nav_direct_callers`.

### 14. `find_nav_direct_callees`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Find direct CALL edges from an object or procedure. Use when: Discover direct callees invoked by a known NAV object/procedure. Contrast: Unlike find_nav_direct_callers it follows outgoing CALL edges; unlike trace_nav_recursive_call_graph it is single-hop. Inputs: Provide canonical target and company. Returns: Outgoing direct CALL edges and indexed references. Evidence boundary: Resolve variable dispatch and branch conditions before inferring effects. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
find_nav_direct_callees(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: outgoing direct CALL edges; bukan runtime calls.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `find_nav_direct_callees`.

### 15. `trace_nav_transitive_callers`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Find transitive callers affected by an object or procedure. Use when: Find possible transitive upstream callers affected by a source change. Contrast: Unlike find_nav_direct_callers it expands beyond one hop; unlike forward execution analysis it does not prove data mutation. Inputs: Provide canonical source target. Returns: Transitive caller/dependency results and scope. Evidence boundary: A potential dependency is not guaranteed production impact. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
trace_nav_transitive_callers(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: transitive callers/dependencies dan potensi impact statis.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `trace_nav_transitive_callers`.

### 16. `find_nav_table_references`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Find indexed READ/WRITE usage for a NAV Table. Use when: Find source-indexed READ/WRITE references to a NAV Table. Contrast: Unlike lookup_nav_object_metadata it describes operations referencing the table, not its field schema. Inputs: Provide Table target (canonical NAV object identity) and company. Returns: Indexed READ/WRITE references and source locations. Evidence boundary: Indexed usage does not prove a committed database write. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
find_nav_table_references(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: indexed Table READ/WRITE usage; bukan bukti perubahan data runtime.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `find_nav_table_references`.

### 17. `analyze_nav_procedure_conditions`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Statically explain IF/ELSE/CASE structure for one procedure. Use when: Inspect static IF/ELSE/CASE paths of an identified NAV procedure. Contrast: Unlike read_nav_procedure_cal_source it provides interpreted control structure rather than the raw exact body. Inputs: Pass canonical procedure target; obtain it from source/symbol discovery. Returns: Condition branches and static control-flow observations, plus a bounded source-backed explanation showing assignment origins, input parameters, possible CALL target/bindings, branch guards and potential effects. Set include_source_lineage=true to request deeper bounded evidence without changing the normal fast condition response; optional focus_symbol restricts variable/field origin evidence; optional caller_target requests original-source argument binding from a specified caller Object.Procedure. Optional source_claims is a list of 1..16 arbitrary procedure-level claims, each with claim_kind=assignment|if_condition|formal_by_reference|guarded_call|var_assignment, source_role=caller|callee, expression and for guarded_call an explicit condition. Guarded-call and VAR-assignment witnesses show possible syntax/CFG relationships only, not feasible or executed runtime paths. They are checked against independently reread original caller/callee procedure sources and SHA-256. A VerifiedSourceStatement means the literal C/AL statement was found, never that its path is feasible, it executed, or the business conclusion is correct. The model chooses investigation depth and whether other tools are necessary. Evidence boundary: The tool cannot know live values or which branch executed. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
analyze_nav_procedure_conditions(company: str, target: str, data_dir: str = "data", include_source_lineage: bool = False, focus_symbol: str | None = None, caller_target: str | None = None, source_claims: list[dict] | None = None) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |
| `include_source_lineage` | `bool` | `False` | Aktifkan pemeriksaan original-source assignment, CALL, parameter VAR, guard dan potensi efek tanpa mengubah jalur default. |
| `focus_symbol` | `str \\| None` | `None` | Opsional: batasi penjelasan asal nilai pada simbol/field yang relevan. |
| `caller_target` | `str \\| None` | `None` | Opsional: identitas caller berbasis original source untuk binding argumen ke formal callee. |
| `source_claims` | `list[dict] \\| None` | `None` | Opsional: 1–16 klaim original source bertipe assignment/if_condition/formal_by_reference/guarded_call/var_assignment; guarded_call memerlukan condition. Hasil guarded_call atau var_assignment merupakan kandidat relasi sintaktis/CFG, bukan bukti kelayakan jalur maupun eksekusi runtime. |

**Output / respons:** Envelope umum, `result`: static IF/ELSE/CASE observations pada procedure; kondisi eksekusi perlu dibuktikan.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `analyze_nav_procedure_conditions`.

### 18. `trace_nav_bounded_call_paths`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** Trace bounded static CALL paths from an object or procedure. Use when: Inspect bounded static CALL paths from a known NAV target. Contrast: Unlike find_nav_direct_callees it expands call paths; unlike trace_nav_recursive_call_graph it has a simpler bounded traversal contract. Inputs: Provide canonical object/procedure target. Returns: Static paths and traversal limits. Evidence boundary: A path is possible, not an observed runtime trace. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
trace_nav_bounded_call_paths(company: str, target: str, data_dir: str = "data") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `company` | `str` | Wajib | Dataset NAV/company (umumnya `datascrip`). |
| `target` | `str` | Wajib | Canonical object/procedure atau indexed name; identitas ambigu perlu di-resolve. |
| `data_dir` | `str` | `"data"` | Root data source/index; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: bounded static CALL paths dan coverage.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `trace_nav_bounded_call_paths`.

### 19. `trace_nav_recursive_call_graph`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Trace source-backed static CALL edges with bounded depth, nodes and time, and compatible checkpoint reuse. Requires a grounded object/procedure target; discover it using any suitable tool if unknown. Static reachability is not proof of executed branches or runtime behavior. Use when: Expand deeper, source-backed CALL relationships with budget/checkpoint controls. Contrast: Unlike find_nav_direct_callees it expands through multiple CALL levels with dispatch resolution and optional condition/source analysis. Inputs: Get canonical target from source/symbol tools; max_depth, max_nodes, timeout_seconds limit work. Returns: Recursive graph, checkpoint/continuation indicators, provenance and partial status. Evidence boundary: Truncation or unresolved dispatch requires further investigation; static paths are not executed paths. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
trace_nav_recursive_call_graph(company: str, target: str, data_dir: str = "data", max_depth: int = 5, max_nodes: int = 5000, analyze_conditions: bool = False, include_source: bool = False, resolve_object_dispatch: bool = True, reuse_checkpoint: bool = True, max_chars: int = 16000, timeout_seconds: int = 60) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `trace_nav_recursive_call_graph`.

### 20. `inspect_nav_call_graph_checkpoint`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** Inspect a compatible persistent recursive traversal checkpoint. Use when: Check whether a prior recursive CALL analysis checkpoint can be reused. Contrast: Unlike trace_nav_recursive_call_graph it reports checkpoint compatibility rather than starting graph traversal. Inputs: Provide target and matching analyze_conditions/resolve_object_dispatch settings. Returns: Checkpoint availability, identity and compatibility status. Evidence boundary: Checkpoint existence says nothing about answer correctness. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key.

**Signature:**

```python
inspect_nav_call_graph_checkpoint(company: str, target: str, data_dir: str = "data", analyze_conditions: bool = False, resolve_object_dispatch: bool = True) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `inspect_nav_call_graph_checkpoint`.

### 21. `analyze_nav_entrypoint_call_graph`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Analyze bounded static CALL flow and Table usage for candidate business entrypoints. This tool performs its own discover_nav_entrypoint_candidates call for the supplied query, so an earlier discovery call is optional and does not pass a selected candidate into this tool. The AI may use this directly or alongside independent source tools; no orchestrator is required. Graph edges are potential paths, not observed runtime execution. Use when: Inspect bounded CALL and Table usage associated with business entrypoint candidates. Contrast: Unlike orchestrate_business_process, this focuses on static graph usage rather than mixing persisted reports. Inputs: Provide company/query and depth/node/result budgets. Returns: Static CALL paths, Table usage and coverage status. Evidence boundary: Static reachability is not execution evidence. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. Terminology: a ranked entrypoint candidate is a possible target hypothesis; it is not automatically a persisted analysis candidate or verified answer.

**Signature:**

```python
analyze_nav_entrypoint_call_graph(company: str, query: str, data_dir: str = "data", max_depth: int = 3, max_nodes: int = 100, limit: int = 5) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `analyze_nav_entrypoint_call_graph`.


## Business reconstruction & composite evidence

### 22. `search_reconstruction_sections`

**Visibilitas MCP:** Hidden from `tools/list` (retained internally).

**Deskripsi resmi dari docstring:** Search bounded, digest-verified sections of an existing canonical reconstruction. Useful for locating historical process evidence; source snippets or report presence do not prove runtime behavior or answer completeness. Use when: Find relevant passages inside an existing, checksum-checked business reconstruction. Contrast: Unlike source readers, this searches persisted report text, not the current source implementation. Inputs: Provide query; artifact_id identifies an existing reconstruction; limits cap excerpts. Returns: Matching report sections, snippet locations and digest references. Evidence boundary: A report passage is static secondary evidence and may be incomplete. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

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

### 23. `search_business_knowledge`

**Visibilitas MCP:** Hidden from `tools/list` (retained internally).

**Deskripsi resmi dari docstring:** Search available canonical process reconstructions by topic; optionally inspect matches with get_reconstruction_artifact. This is one retrieval option, not a mandatory first step; missing or partial reports should not prevent original-source investigation. Use when: Find which persisted reconstructed business-process reports may contain evidence. Contrast: Unlike discover_nav_entrypoint_candidates, it searches known reports, not arbitrary NAV source entrypoints. Inputs: Provide question/query; use returned artifact_id with get_reconstruction_artifact if useful. Returns: Ranked report references and status. Evidence boundary: If no report matches, original-source tools remain independently useful. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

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

### 24. `retrieve_business_evidence`

**Visibilitas MCP:** Hidden from `tools/list` (retained internally).

**Deskripsi resmi dari docstring:** Retrieve bounded, checksum-verified canonical business evidence, source pointers and unresolved gaps, without tracing. This is optional supporting evidence; inspect original source or graph when the claim requires it. Use when: Retrieve verified report evidence and gaps without tracing any new CALL path. Contrast: Unlike orchestrate_business_process it does not run composite analysis. Inputs: Provide topic query and optional report bounds. Returns: Canonical evidence, source pointers, hashes and unresolved gaps. Evidence boundary: Static evidence alone does not prove runtime execution. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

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

### 25. `orchestrate_business_process`

**Visibilitas MCP:** Hidden from `tools/list` (retained internally).

**Deskripsi resmi dari docstring:** Optional bounded composite investigation helper for NAV/Datascrip business questions. It may internally retrieve persisted BPR reports and invoke both discovery and bounded graph analysis, so choosing this together with discover_nav_entrypoint_candidates and analyze_nav_entrypoint_call_graph can repeat work. For source-first needs, direct source/symbol/CALL tools avoid BPR report anchoring. It is NOT a mandatory entry point and does NOT control an AI client's subsequent tool selection. Inspect answer_contract.answer_semantically_verified and completeness: answer_gate.ready indicates only legacy mandatory evidence presence, not verified semantic correctness. Conditional findings, lexical matches, citations, CALL edges and provisional explanations do not prove execution, causal behavior or complete answers. When partial or unresolved, the AI may independently use search, source, CFG, data-flow and caller/callee tools; preserve source hashes, limits and unresolved gaps. Use when: Request an optional bounded combination of existing reports, source snippets, and graph candidates. Contrast: Unlike direct source tools, its answer may be partial and is not the mandatory tool for a business question. Inputs: Provide query; optional company, max_steps, max_source_reads and inspect_source govern only this call. Returns: answer_contract, candidate hypotheses, evidence, provenance and unfulfilled proof obligations. Evidence boundary: The AI may follow up with any independent source or CALL tool; never equate legacy answer_gate.ready with semantic correctness. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. Terminology: a ranked entrypoint candidate is a possible target hypothesis; it is not automatically a persisted analysis candidate or verified answer. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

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

### 26. `list_reconstruction_artifacts`

**Visibilitas MCP:** Hidden from `tools/list` (retained internally).

**Deskripsi resmi dari docstring:** List checksum-verified Datascrip business reconstruction artifacts and their provenance without tracing. Use when: Enumerate persisted business-process reconstructions and their identifiers. Contrast: Unlike list_candidate_analysis_reports, it lists process reports, not per-analysis target results. Inputs: Optional results_dir selects a report storage location. Returns: Available artifact_id values, provenance and checksum status. Evidence boundary: Missing report coverage says nothing conclusive about original source. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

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

### 27. `get_reconstruction_artifact`

**Visibilitas MCP:** Hidden from `tools/list` (retained internally).

**Deskripsi resmi dari docstring:** Read a verified business reconstruction artifact by canonical ID with bounded pagination; static source evidence only. Use when: Read a known persisted business-process report by artifact_id. Contrast: Unlike read_nav_object_cal_source, it reads a derived narrative/evidence report rather than original C/AL. Inputs: Get artifact_id from search_business_knowledge or list_reconstruction_artifacts; use offset/max_chars to paginate. Returns: Report content, checksum, status and truncation indicators. Evidence boundary: Derived report is not a runtime trace. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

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

### 28. `get_analysis_coverage`

**Visibilitas MCP:** Hidden from `tools/list` (retained internally).

**Deskripsi resmi dari docstring:** Get bounded, checksum-verified source citation coverage for one canonical Datascrip process. This is source-static evidence, NOT graph reachability or NAV runtime execution. Use when: Inspect verified citation-span coverage of an available process reconstruction. Contrast: Unlike analyze_nav_entrypoint_call_graph it checks citation spans, not semantic reachability. Inputs: process is a canonical registry key, not a natural-language query; max_citations caps scanning. Returns: Checked citation counts, verified/unverified source spans and coverage flags. Evidence boundary: Source span existence does not prove business interpretation. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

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

### 29. `get_business_process_reconstruction`

**Visibilitas MCP:** Hidden from `tools/list` (retained internally).

**Deskripsi resmi dari docstring:** Read an existing verified, persisted business-process reconstruction when a matching process exists. Optional static report evidence, not a required first step, full process coverage, or proof of runtime execution. An unavailable report is not evidence the behavior is absent. Use when: Fetch one canonical persisted business-process reconstruction by process key. Contrast: Unlike get_reconstruction_artifact it accepts a process name rather than artifact_id. Inputs: Use a supported process key; optional max_chars limits the response. Returns: Stored report or invalid/unavailable status and source metadata. Evidence boundary: Unavailability should not stop source-based investigation. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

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

### 30. `list_nav_specialist_capabilities`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** List registered NAV specialist agents and their declared capabilities. Use when: Discover declared specialized NAV analysis agents. Contrast: Unlike delegate_nav_source_analysis/delegate_nav_issue_diagnosis it lists capabilities, not task results. Inputs: No parameters. Returns: Agent registry and supported task categories. Evidence boundary: An agent description is not evidence of source truth.

**Signature:**

```python
list_nav_specialist_capabilities() -> dict[str, Any]
```

**Parameter:**

Tidak ada parameter.

**Output / respons:** Registry specialist agents, metadata capability/intent yang didukung.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_nav_specialist_capabilities`.

### 31. `delegate_nav_source_analysis`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** Delegate NAV source-code questions to Agent 1 — Code Intelligence. Use when: Delegate a source-analysis question to a specialized code intelligence agent. Contrast: Unlike direct source tools it returns an agent's interpreted result, not necessarily raw source. Inputs: Provide company and intent; supply query or target as appropriate. Returns: Specialist agent status, answer/evidence and error envelope. Evidence boundary: Verify causal claims with original-source citations; delegation is optional. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides.

**Signature:**

```python
delegate_nav_source_analysis(company: str, intent: str, query: str | None = None, target: str | None = None, data_dir: str = "data") -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `delegate_nav_source_analysis`.

### 32. `delegate_nav_issue_diagnosis`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** Delegate a reported NAV issue to Agent 3 — Debugging Agent. Use when: Delegate a reported NAV issue plus known target for debugging analysis. Contrast: Unlike analyze_nav_procedure_conditions it combines investigation hints; unlike direct source reads it may synthesize hypotheses. Inputs: Provide company, issue text and target; target should be source-backed. Returns: Agent diagnostic outcome and evidence references. Evidence boundary: Agent hypotheses and runtime causes need independent verification. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides.

**Signature:**

```python
delegate_nav_issue_diagnosis(company: str, issue: str, target: str, data_dir: str = "data") -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `delegate_nav_issue_diagnosis`.


## Persisted candidate & knowledge

### 33. `list_candidate_analysis_reports`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** List validated Candidate Results with pagination and evidence-aware filters. Use when: Find stored analysis results for NAV source-analysis units called candidates. Contrast: Unlike NAV business records, a candidate is an internal analysis target; unlike list_native_candidate_sections this lists high-level results. Inputs: Optional domain/type/status and pagination; no candidate_id required. Returns: Candidate identities, registry metadata and result status. Evidence boundary: Candidate is NOT a native NAV object type or a customer/vendor record. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

**Signature:**

```python
list_candidate_analysis_reports(results_dir: str = "reports/datascrip/business_process", limit: int = 1000, offset: int = 0, candidate_type: str | None = None, status: str | None = None, analysis_kind: str | None = None, evidence_class: str | None = None, domain: str | None = None) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_candidate_analysis_reports`.

### 34. `read_candidate_analysis_report`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Read one persisted Candidate Result and its evidence report. Use when: Read a persisted result for one internal NAV analysis candidate. Contrast: Unlike lookup_nav_object_metadata it reads derived pipeline analysis, not native NAV metadata. Inputs: Obtain candidate_id from list_candidate_analysis_reports or candidate catalog/search. Returns: Persisted analysis report, evidence links and status. Evidence boundary: Candidate Result may be incomplete or stale; verify provenance and original source. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value.

**Signature:**

```python
read_candidate_analysis_report(candidate_id: str, results_dir: str = "reports/datascrip/business_process") -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str` | Wajib | Identitas kandidat persisted yang persis. |
| `results_dir` | `str` | `"reports/datascrip/business_process"` | Direktori artefak/report/candidate; immutable generation membatasi path override. |

**Output / respons:** Envelope umum, `result`: persisted Candidate Result dan evidence report jika tersedia.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `read_candidate_analysis_report`.

### 35. `search_indexed_candidate_evidence`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** Retrieve bounded static analysis evidence from the configured read-only knowledge index; not runtime proof. Use when: Search stored static-analysis evidence attached to internal NAV analysis candidates. Contrast: Unlike search_nav_source_symbols it searches derived evidence, not directly the NAV source symbol index. Inputs: Use free-text query; candidate_id and section are optional filters obtained from search/list tools. Returns: Evidence hits with candidate_id, section, digest, preview and source fingerprints. Evidence boundary: A candidate is an internal analysis unit; FTS may omit relevant records, so browse sections when needed. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction.

**Signature:**

```python
search_indexed_candidate_evidence(query: str, candidate_id: str | None = None, section: str | None = None, limit: int = 20) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `search_indexed_candidate_evidence`.

### 36. `list_indexed_candidate_sections`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** Enumerate ALL indexed evidence sections and record counts for a candidate; not limited to full-text matches. Use when: List stored evidence sections for one internal candidate from the knowledge index. Contrast: Unlike search_indexed_candidate_evidence it enumerates sections without keyword matching. Inputs: Get candidate_id from candidate search/result catalog; optional limit. Returns: Section names, record counts and provenance. Evidence boundary: A section is an analysis-storage category, not an NAV object section. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction.

**Signature:**

```python
list_indexed_candidate_sections(candidate_id: str, limit: int = 100) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str` | Wajib | Identitas kandidat persisted yang persis. |
| `limit` | `int` | `100` | Batas jumlah hasil, mungkin divalidasi/dibatasi kembali di implementasi. |

**Output / respons:** `status`, `candidate_id`, `sections[]` (`section`,`records`), `has_more_sections`, hashes dan `runtime_verified=false`.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_indexed_candidate_sections`.

### 37. `read_indexed_candidate_evidence_by_digest`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** Retrieve immutable candidate evidence by exact digest, page by page, with checksum and source provenance. Use when: Read an immutable stored analysis evidence payload by digest. Contrast: Unlike read_nav_procedure_cal_source it returns derived evidence, not necessarily raw C/AL. Inputs: Obtain candidate_id and evidence_sha256 from search_indexed_candidate_evidence or list_indexed_candidate_records; paginate via offset. Returns: Payload chunks, digest, source fingerprints and completion flags. Evidence boundary: Evidence SHA-256 identifies payload, not source or analysis fingerprint; verify before business claims. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction.

**Signature:**

```python
read_indexed_candidate_evidence_by_digest(candidate_id: str, evidence_sha256: str, offset: int = 0, max_chars: int = 16000) -> dict[str, Any]
```

**Parameter:**

| Parameter | Tipe | Wajib / default | Penjelasan |
|---|---|---|---|
| `candidate_id` | `str, evidence_sha256: str` | Wajib | Identitas kandidat persisted yang persis. |
| `offset` | `int` | `0` | Posisi awal pagination dalam satuan khusus tool (karakter atau record). |
| `max_chars` | `int` | `16000` | Batas panjang potongan source/evidence. |

**Output / respons:** `status`, `candidate_id`, `section`, `ordinal`, `evidence_sha256`, `payload_chunk`, `offset`, `next_offset`, `total_chars`, `complete` dan hashes.

**Batasan:** Output bersifat source/index-backed sesuai capability; jangan menyimpulkan validasi proses runtime hanya dari status sukses. Jika ada `truncated` / `next_offset` atau evidence tidak cukup, lakukan inspeksi lanjutan menggunakan tool terkait.

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `read_indexed_candidate_evidence_by_digest`.

### 38. `list_indexed_candidate_records`

**Visibilitas MCP:** Hidden (internal backend only).

**Deskripsi resmi dari docstring:** Browse every indexed evidence digest in a section, including content not included in full-text search. Use when: Enumerate indexed evidence digests in one candidate section. Contrast: Unlike FTS search it lists non-text-matching records; unlike read_indexed_candidate_evidence_by_digest it does not fetch the whole payload. Inputs: Obtain candidate_id and section through candidate searches/section listing. Returns: Record ordinals and evidence digests with pagination. Evidence boundary: Record ordinal is an index position, not an NAV object ID. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction.

**Signature:**

```python
list_indexed_candidate_records(candidate_id: str, section: str, offset: int = 0, limit: int = 50) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `list_indexed_candidate_records`.


## Native candidate SQLite

### 39. `search_native_candidate_catalog`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Search indexed NAV candidate evidence, using exact terms first and generic partial-term recovery when exact results are insufficient. Use when: Discover candidate IDs, section/ordinal pointers and explicit NAV source identities. Contrast: Unlike search_nav_source_symbols this searches derived candidate-analysis metadata, not the full original C/AL symbol index. For Indonesian business questions, AI should formulate relevant source concepts and may combine this with search_nav_source_symbols or retrieve_nav_source_body_evidence; do not assume this lexical index understands all synonyms. Inputs: query; optional candidate_id/section and limit. Returns: matched terms, search coverage, candidate_id, section, ordinal, referenced_source_targets and next_tool_arguments usable unchanged by list_native_candidate_sections, list_native_candidate_records and read_native_candidate_evidence_by_ordinal. read_nav_procedure_cal_source arguments are present only for an unambiguous qualified procedure reference; no procedure is guessed from candidate_id. Evidence boundary: Hits describe indexed analysis metadata, not proof of a business rule; verify details and relevant original C/AL source. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction.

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

### 40. `list_native_candidate_sections`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** List candidate section names and counts directly from the integrity-checked Global Candidate Catalog without extracting a large per-candidate SQLite. Use when: After search_native_candidate_catalog, follow next_tool_arguments.list_native_candidate_sections unchanged. Contrast: Unlike list_native_candidate_records, this shows section metadata only; unlike read_native_candidate_evidence_by_ordinal it does not open or verify the candidate payload. Inputs: candidate_id returned by catalog search (not a procedure target). Returns: Section names/counts, catalog provenance, expected detail SHA-256 and candidate_file_verified=false. Evidence boundary: Section metadata does not prove candidate file integrity or NAV business behavior; use read_native_candidate_evidence_by_ordinal to verify actual payload SHA-256 and original C/AL reader for source claims. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction.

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

### 41. `list_native_candidate_records`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Browse every member in the original native candidate SQLite without omitting any details. Use when: List members of one native SQLite analysis section without loading full payloads. Contrast: Unlike read_native_candidate_evidence_by_ordinal it returns ordinals, names, sizes and hashes only. Inputs: Use candidate_id and section from native catalog/section listing; paginate offset/limit. Returns: Record members, ordinal, evidence digest, count and next_offset. Evidence boundary: Ordinals are native storage positions, not procedure IDs. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction.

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

### 42. `read_native_candidate_evidence_by_ordinal`

**Visibilitas MCP:** Exposed via `tools/list`.

**Deskripsi resmi dari docstring:** Read exact original evidence pages, bound to the candidate ZIP SHA-256 and native file hash. Use when: Read exact persisted evidence for one analysis candidate section/member. Contrast: Unlike read_nav_procedure_cal_source it reads saved static-analysis evidence, not necessarily original C/AL. Inputs: Obtain candidate_id, section and ordinal from native catalog/record listing; expected_sha256 may verify payload; use offset/max_chars to page. Returns: Payload chunk, digest, source/analysis/candidate ZIP hashes, completion flag. Evidence boundary: Candidate is a pipeline analysis unit, not a NAV entity; checksum mismatch is an error, and evidence is not runtime proof. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction.

**Signature:**

```python
read_native_candidate_evidence_by_ordinal(candidate_id: str, section: str, ordinal: int, offset: int = 0, max_chars: int = 16000, expected_sha256: str | None = None) -> dict[str, Any]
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

**Source:** [`mcp_server.py`](src/nav_ai/mcp_server.py) — `read_native_candidate_evidence_by_ordinal`.

---

## Contoh pemakaian konseptual (bukan urutan wajib)

- Pertanyaan tanpa ID objek: AI dapat mulai dari `search_nav_source_symbols`, `discover_nav_entrypoint_candidates`, `search_nav_object_source_previews` atau `search_native_candidate_catalog`, lalu memverifikasi identitas lewat source.
- Kondisi/error posting: baca `read_nav_procedure_cal_source`, periksa `analyze_nav_procedure_conditions`, `find_nav_direct_callers` / `find_nav_direct_callees`, gunakan `trace_nav_recursive_call_graph` bila relevan; pahami asal nilai dan branch sebelum mengklaim sebab-akibat.
- Candidate SQLite: jika search tidak menemukan evidence, jelajahi `list_native_candidate_sections` → `list_native_candidate_records` → `read_native_candidate_evidence_by_ordinal` berdasarkan digest dan pagination.
- Rekonstruksi BPR hanya materi pendukung; jika incomplete atau tidak tersedia, AI bebas membaca original NAV source tanpa `orchestrate_business_process`.

## Cara mengevaluasi model AI baru (cold-start)

Pengujian dimulai dengan sesi tanpa history proyek; model hanya melihat pertanyaan pengguna dan `tools/list` pada generation yang sama. Nilai (a) pemilihan jenis evidence/tool, (b) perolehan identifier yang benar, (c) recovery jika evidence tidak cukup, (d) provenance dan semantik jawaban. Periksa trace yang benar-benar terjadi; **tes docstring/contract tidak membuktikan bahwa model dapat memilih tool**. Pertanyaan holdout dan expected answers tetap independen dari perubahan source ini.

## Referensi sumber dan pemeliharaan

- Registrasi API dan docstring: [`src/nav_ai/mcp_server.py`](src/nav_ai/mcp_server.py).
- Validasi argumen, error dan envelope: [`src/nav_ai/agent_contract.py`](src/nav_ai/agent_contract.py).
- Specialist agents: [`src/nav_ai/agent_tools.py`](src/nav_ai/agent_tools.py).
- Candidate knowledge/native catalog: [`src/nav_ai/candidate_knowledge.py`](src/nav_ai/candidate_knowledge.py) dan [`src/nav_ai/native_candidate_catalog.py`](src/nav_ai/native_candidate_catalog.py).
- Immutable snapshot dan trace: [`src/nav_ai/knowledge_snapshot.py`](src/nav_ai/knowledge_snapshot.py), [`src/nav_ai/investigation_trace.py`](src/nav_ai/investigation_trace.py).
- BPR: [`src/nav_ai/reconstruction_registry.py`](src/nav_ai/reconstruction_registry.py), [`src/nav_ai/reconstruction_search.py`](src/nav_ai/reconstruction_search.py), [`src/nav_ai/reconstruction_retrieval.py`](src/nav_ai/reconstruction_retrieval.py).

**Status AQ:** inventaris tool bukan acceptance Answer Quality; P2 multi-tool investigation, cross-session consistency dan untouched semantic holdout masih memerlukan verifikasi terpisah. Tidak ada perubahan `datascrip`, OAuth, staging, production, atau konfigurasi workflow melalui dokumen ini.
