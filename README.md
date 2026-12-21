# NAV 2015 Agent — Datascrip Code Intelligence

Platform analisis Microsoft Dynamics NAV 2015 untuk memahami source C/AL, mencari hubungan antarobjek, menelusuri kondisi dan perubahan data, serta menyusun penjelasan proses bisnis dengan rujukan bukti. Input utamanya adalah **export source NAV berformat TXT**, termasuk kumpulan file di dalam ZIP.

Hasil proyek dapat digunakan melalui **CLI**, **MCP client/chat yang mendukung MCP**, atau **API Python untuk integrasi aplikasi AI**. Analisis inti bersifat deterministik dan dapat berjalan tanpa LLM maupun koneksi database NAV. Integrasi model AI, SQL snapshot, dan remote MCP merupakan lapisan opsional.

Repository: [ayabenz/nav2015-agent](https://github.com/ayabenz/nav2015-agent) · Branch kerja: **`datascrip`** · Python **3.11+**.

## Daftar isi

- [Ringkasan dan kegunaan](#ringkasan-dan-kegunaan)
- [Status dan batas kemampuan](#status-dan-batas-kemampuan)
- [Arsitektur dan alur data](#arsitektur-dan-alur-data)
- [Instalasi dan persiapan data](#instalasi-dan-persiapan-data)
- [Panduan penggunaan](#panduan-penggunaan)
- [Tools CLI dan fungsinya](#tools-cli-dan-fungsinya)
- [Tools MCP dan fungsinya](#tools-mcp-dan-fungsinya)
- [Koneksi MCP dan integrasi AI](#koneksi-mcp-dan-integrasi-ai)
- [Cara membaca hasil analisis](#cara-membaca-hasil-analisis)
- [Cache, incremental, dan workflow](#cache-incremental-dan-workflow)
- [Struktur direktori](#struktur-direktori)
- [Glosarium](#glosarium)
- [Troubleshooting](#troubleshooting)
- [Pengujian dan dokumentasi lanjutan](#pengujian-dan-dokumentasi-lanjutan)

## Ringkasan dan kegunaan

Proyek mengubah export NAV menjadi knowledge base yang dapat ditelusuri. Pengguna dapat memeriksa jawaban sampai ke identitas object/procedure, hubungan di dependency graph, laporan analisis, dan kutipan baris source yang tersedia.

| Kebutuhan pengguna | Kemampuan yang digunakan | Hasil yang diharapkan |
|---|---|---|
| Menemukan implementasi fitur | Pencarian simbol dan source | Object, procedure, lokasi source |
| Memahami posting Sales Order atau WMS | Orkestrasi proses bisnis | Rekonstruksi, graph, kutipan source, dan gap bukti |
| Menilai dampak perubahan Codeunit | Callers/callees dan impact analysis | Daftar dependensi langsung dan transitif untuk ditinjau |
| Memahami IF/ELSE/CASE | Condition dan data-lineage analysis | Kondisi, asal nilai/filter, efek cabang yang dapat dianalisis |
| Membandingkan NAV standar dengan kustomisasi | Semantic diff dan audit | Perubahan object/procedure dan klasifikasi kustomisasi |
| Menyelidiki masalah NAV | Specialist Debugging | Bukti dan petunjuk investigasi, dengan batasan yang eksplisit |
| Mendokumentasikan proses | Trace, document, inventory, rekonstruksi | Markdown/JSON dengan provenance dan batas cakupan |
| Menggunakan hasil melalui chat | MCP atau adapter AI | Akses tools read-only dari client/aplikasi yang sesuai |

**Bentuk produk saat ini:** paket Python, perintah CLI, server MCP, indeks SQLite, laporan Markdown/JSON/Excel, dan workflow GitHub Actions. Repository menyediakan komponen percakapan; penggunaan chat memerlukan client MCP atau aplikasi integrasi. CLI interaktif bukan UI web chat tersendiri.

Tools investigasi tidak otomatis mengedit, compile, import, atau memublikasikan object/report ke NAV. Usulan perubahan tetap memerlukan implementasi dan validasi terpisah di lingkungan yang sesuai.

## Status dan batas kemampuan

Ringkasan berikut berasal dari checkpoint **13 Desember 2026**, bukan hasil menjalankan ulang seluruh pipeline saat membaca README. Status terbaru ada di [EXECUTION_STATUS.md](EXECUTION_STATUS.md), [EXECUTION_STATE.json](EXECUTION_STATE.json), dan [bukti Stage14](reports/datascrip/runtime_validation/stage14/README.md).

| Area | Status yang tercatat |
|---|---|
| Source Datascrip | 4.696 object dan 20.293 procedure; paritas dengan graph diperiksa |
| Pemeriksaan lokasi pemanggilan | 12.540 catatan callsite cocok dengan baris source asli |
| Candidate inventory | Integritas dan status terminal 785 laporan historis diperiksa; bukan retrace seluruh candidate dengan analyzer terbaru |
| Rekonstruksi kanonis | Delapan keluarga: `sales_order`, `purchase_order`, `warehouse`, `sales_return`, `purchase_return`, `p2b`, `general_journal`, `cross_cutting` |
| Stage14 | 6/6 acceptance gate dalam ruang lingkup tahap terpenuhi |
| Full-source CI | [49005932443](https://github.com/ayabenz/nav2015-agent/actions/runs/49005932443): 1.071 test lulus, 0 skipped, 6.931 subtest |
| Remote MCP | Identitas deployment dan request terautentikasi diverifikasi pada [49006924522](https://github.com/ayabenz/nav2015-agent/actions/runs/49006924522); ini bukti pada revisi yang diuji |
| Gap source | 193 target dinamis dan sembilan implicit Query member masih belum terverifikasi |
| Runtime NAV/SQL | Belum terverifikasi pada lingkungan NAV yang sesuai |

Selesainya suatu tahap atau seluruh file candidate **tidak berarti seluruh proses bisnis sudah dipahami 100%**. Cakupan semua cabang, dispatch dinamis, kebenaran semantik umum, dan selective reuse seluruh indeks downstream belum terbukti. Parser/analyzer bukan compiler C/AL lengkap.

## Arsitektur dan alur data

```mermaid
flowchart TD
    S["Export TXT / ZIP"] --> P["Parser dan ingest"]
    P --> I["Symbol index dan dependency graph"]
    S --> A["Analisis source dan kondisi"]
    I --> A
    A --> R["Candidate reports dan rekonstruksi"]
    R --> O["Orkestrasi bukti bisnis"]
    I --> O
    S --> O
    O --> C["CLI, MCP, aplikasi AI"]
```

1. **Ingest** membaca object NAV menjadi data terstruktur. Baseline standar diperlukan jika ingin membandingkan kustomisasi.
2. **Indexing** menyediakan pencarian simbol dan graph hubungan object/procedure/table.
3. **Source analysis** memetakan entry point, panggilan, kondisi, filter, assignment, dan efek yang dapat dikenali secara statis.
4. **Candidate inventory** menghasilkan laporan per kandidat. Candidate bukan otomatis satu proses bisnis lengkap.
5. **Rekonstruksi** menggabungkan bukti menjadi keluarga proses kanonis. Laporan dan identitas sumbernya diverifikasi sebelum digunakan.
6. **Orkestrasi** mengambil rekonstruksi yang sudah ada terlebih dahulu, kemudian menghubungkannya dengan graph/source. Penelusuran tambahan dibatasi pada gap relevan.

Membaca laporan atau mengajukan pertanyaan tidak seharusnya memulai ulang full inventory. Akses SQL hanya terjadi melalui extractor opsional yang dikonfigurasi secara eksplisit.

## Instalasi dan persiapan data

### Prasyarat

| Komponen | Kapan diperlukan | Fungsi |
|---|---|---|
| Python 3.11+ dan pip | Semua penggunaan lokal | Menjalankan paket dan memasang dependensi |
| Git | Mengambil/memperbarui repository | Version control dan identitas revisi |
| `pandas`, `openpyxl` | Dipasang bersama paket inti | Pengolahan data dan laporan Excel |
| SQLite | Digunakan oleh paket | Menyimpan indeks; tidak membutuhkan server database terpisah |
| `pytest`, `ruff` | Pengembangan, extra `dev` | Pengujian dan pemeriksaan kode |
| `mcp==2.3.0` | Server MCP, extra `mcp` | Protokol tools untuk client AI |
| `uvicorn` | Menjalankan MCP HTTP lokal/container | ASGI server |
| `openai` | Adapter provider OpenAI-compatible opsional | Client API model; dipasang terpisah |
| `pyodbc` dan driver ODBC SQL Server | SQL snapshot, extra `sql` | Membaca snapshot melalui koneksi SQL yang disediakan |
| Docker / Railway | Deployment container opsional | Mengemas dan menjalankan server beserta data |
| GitHub Actions | Pipeline/validasi jarak jauh | Menjalankan job dan menyimpan artifact hasil |

### Instalasi Windows PowerShell

Setiap blok berikut berisi satu perintah yang dapat langsung ditempel. Jalankan dari direktori tempat proyek akan disimpan.

```powershell
git clone --branch datascrip https://github.com/ayabenz/nav2015-agent.git
```

```powershell
Set-Location nav2015-agent
```

```powershell
py -3.11 -m venv .venv
```

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev,mcp]"
```

Aktifkan virtual environment untuk contoh `python` dan `nav-intel` selanjutnya:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika aktivasi diblokir kebijakan PowerShell, gunakan `.\.venv\Scripts\python.exe` sebagai pengganti `python`; perintah `nav-intel` dapat diganti dengan `.\.venv\Scripts\python.exe -m nav_ai.analysis.intelligence`.

Di Linux/macOS, buat environment dengan `python3 -m venv .venv`, aktifkan dengan `source .venv/bin/activate`, lalu jalankan `python -m pip install -e '.[dev,mcp]'`.

### Data yang diperlukan

- Jalankan perintah dari root repository agar path relatif konsisten.
- Source company berada di `data/input/<company>/`; contoh Datascrip: `data/input/datascrip/datascrip.zip`.
- Source standar pembanding berada di `data/input/original/` untuk diff/audit.
- Input harus export **TXT C/AL**, bukan hanya file binary `.fob` atau source AL Business Central.
- ZIP Datascrip menggunakan file per object, misalnya `codeunit/Codeunit60000.txt`, `page/Page46.txt`, dan `table/Table36.txt`. Tidak perlu menggabungkannya menjadi `AllObjects.txt`.
- `datascrip` pada CLI adalah kunci dataset/path. Nama fisik company table SQL dipetakan tersendiri saat membuat snapshot.
- Jika indeks/laporan terverifikasi sudah tersedia, gunakan dahulu. Bangun ulang hanya bila input berubah atau hasil yang diperlukan belum tersedia.

## Panduan penggunaan

### 1. Mulai dari hasil yang sudah tersedia

Baca [laporan proses bisnis](reports/datascrip/business_process/README.md), atau sambungkan client MCP dan gunakan `orchestrate_business_process` untuk pertanyaan proses bisnis. Contoh argumen tool:

```json
{"company":"datascrip","query":"Jelaskan alur posting Sales Order di Datascrip beserta source dan gap buktinya"}
```

Untuk pertanyaan object yang spesifik, CLI deterministik dapat digunakan tanpa API model:

```powershell
python -m nav_ai.agent --company datascrip --json "Jelaskan Codeunit 80"
```

```powershell
python -m nav_ai.agent --company datascrip --json "Siapa yang memanggil Codeunit 80.PostItemJnlLine?"
```

```powershell
python -m nav_ai.agent --company datascrip --interactive
```

Ketik `exit` untuk keluar. Router CLI mengenali intent yang didukung dan memproses pertanyaan secara independen; jangan menganggapnya memiliki kemampuan bahasa alami atau memori percakapan seluas model AI.

### 2. Siapkan indeks jika belum tersedia

Ingest bersifat incremental secara default:

```powershell
python -m nav_ai.analysis.cli ingest datascrip
```

Bangun symbol index dari ZIP yang ditentukan:

```powershell
python -m nav_ai.analysis.search index --company datascrip --incremental data/input/datascrip/datascrip.zip
```

Jika baseline tersedia, buat diff dan audit:

```powershell
python -m nav_ai.analysis.semantic_diff --company datascrip --output diff.xlsx
```

```powershell
python -m nav_ai.analysis.audit --company datascrip --output audit.xlsx
```

Bangun dependency graph memakai diff tersebut:

```powershell
python -m nav_ai.analysis.depgraph --company datascrip --diff diff.xlsx --excel NAV_Dependency_Report.xlsx
```

Langkah pembangunan menghasilkan/mengganti output lokal. Untuk dataset produksi analisis, ikuti manifest dan pipeline terverifikasi di [panduan operasi](docs/PIPELINE_OPERATIONS.md), terutama saat graph harus terikat pada digest source yang tepat.

### 3. Cari dan telusuri objek

```powershell
nav-intel --company datascrip --json search Sales Header
```

```powershell
nav-intel --company datascrip --json object "Codeunit 80"
```

```powershell
nav-intel --company datascrip --json procedure "Codeunit 80.PostItemJnlLine"
```

```powershell
nav-intel --company datascrip --json impact "Codeunit 80.PostItemJnlLine"
```

```powershell
nav-intel --company datascrip --json table "Table 36"
```

Gunakan identitas `Jenis ID` atau `Jenis ID.Procedure`. `Codeunit 80` adalah object; `Codeunit 80.PostItemJnlLine` adalah procedure. Cari nama terlebih dahulu jika identitasnya belum diketahui.

### 4. Buat dokumentasi atau inventory bila diperlukan

Dokumentasi satu object beserta analisis kondisi:

```powershell
nav-intel --company datascrip document "Codeunit 80" --source-root "data/input/datascrip/datascrip.zip" --analyze-conditions --max-depth 5 --max-nodes 5000 --max-interprocedural-depth 2
```

Discovery dan pengelompokan kandidat:

```powershell
nav-intel --company datascrip --json discover --limit 200
```

```powershell
nav-intel --company datascrip --json map-processes --limit 200 --min-similarity 0.25 --max-depth 5 --max-nodes 5000
```

Inventory terbatas untuk satu batch; ini dapat lebih mahal daripada membaca hasil tersimpan:

```powershell
nav-intel --company datascrip inventory --source-root "data/input/datascrip/datascrip.zip" --offset 0 --limit 100 --max-depth 5 --max-nodes 5000 --max-interprocedural-depth 2
```

Output default inventory: `reports/datascrip/business_process/`, termasuk `process_inventory.md/.json`, laporan `objects/`, dan ringkasan `clusters/`. Status missing/ambiguous source dicatat per candidate.

| Parameter | Arti dan konsekuensi |
|---|---|
| `--company` | Memilih dataset dan lokasi indeks/output |
| `--json` | Menghasilkan data terstruktur; untuk `nav-intel`, letakkan sebelum subcommand |
| `--source-root` | TXT, ZIP, atau direktori source; dapat diberikan berulang pada command yang mendukung |
| `--offset`, `--limit` | Memilih rentang kandidat untuk batch, bukan ukuran kelengkapan proses |
| `--max-depth` | Membatasi jumlah edge CALL yang ditelusuri dari titik awal |
| `--max-nodes` | Membatasi banyak node yang dapat dikunjungi |
| `--max-interprocedural-depth` | Membatasi propagasi efek VAR lintas pemanggilan; berbeda dari kedalaman graph |
| `--analyze-conditions` | Mengaktifkan analisis kondisi pada trace/document |
| `--skip-conditions` | Melewati analisis kondisi pada inventory; hasil menjadi lebih terbatas |
| `--checkpoint-dir`, `--checkpoint-identity` | Lokasi dan identitas checkpoint untuk melanjutkan penelusuran yang kompatibel |
| `--global-analysis-only` | Membuat global analysis tanpa menelusuri candidate |
| `--skip-global-analysis`, `--global-analysis-dir` | Memakai global analysis tersimpan; identitas harus cocok |

Batas terlalu kecil dapat memotong jalur penting; batas lebih besar menambah biaya dan tidak otomatis menyelesaikan dynamic calls. Periksa `truncated`, unresolved targets, coverage gaps, dan continuation sebelum menyimpulkan kelengkapan.

## Tools CLI dan fungsinya

| Tool / modul | Fungsi | Prasyarat utama |
|---|---|---|
| `nav-ai` / `nav_ai.analysis.cli` | Ingest export dan membuat inventory/snapshot parser | Source TXT/ZIP |
| `nav-search` / `nav_ai.analysis.search` | `index` membangun indeks; `find` mencari simbol | Source untuk index; search DB untuk find |
| `nav-diff` / `nav_ai.analysis.semantic_diff` | Membandingkan struktur/isi semantik standar dan company | Baseline dan export company |
| `nav-audit` / `nav_ai.analysis.audit` | Membedakan perubahan nyata, whitespace, atau boundary artifact | Export pembanding |
| `nav-depgraph` / `nav_ai.analysis.depgraph` | Graph dependensi, klasifikasi object, laporan impact | Source company; diff untuk klasifikasi perubahan |
| `nav-intel search/object/procedure/callers/callees/impact/table` | Query bukti pada indeks yang sudah ada | Search DB dan/atau graph sesuai query |
| `nav-intel discover/map-processes` | Merangking entry candidate dan mengelompokkan penggunaan table | Dependency graph |
| `nav-intel trace/document/inventory` | Menelusuri source dan menghasilkan laporan | Graph serta source yang sesuai |
| `nav-intel conditions` | Analisis IF/ELSE/CASE; dapat menerima metadata table dan snapshot | `--source-file`; metadata/snapshot sesuai kebutuhan |
| `nav-intel snapshot-sql` | Ekstraksi SELECT-only untuk SourceTable/Record yang dipetakan | SQL extra, driver, kredensial dan mapping eksplisit |
| `python -m nav_ai.agent` | Tanya-jawab deterministik dan sesi CLI | Indeks/source sesuai intent |
| `python -m nav_ai.mcp_server` | Menyediakan tools melalui STDIO | Extra MCP dan data yang diperlukan |
| `python clean.py` | Menampilkan rencana cleanup lokal (dry-run) | Periksa daftar target sebelum memilih `--execute` |

Gunakan `--help` pada command/subcommand untuk parameter lengkap. Cleanup lokal tidak otomatis menghapus seluruh cache atau artifact GitHub; jangan jadikan cleanup langkah rutin setelah membangun knowledge base.

## Tools MCP dan fungsinya

Daftar berikut mengikuti registrasi di [mcp_server.py](src/nav_ai/mcp_server.py). Gunakan `tools/list` pada server yang benar-benar terhubung untuk memastikan versi deployment dan skema argumen; katalog MCP lebih luas daripada katalog specialist yang ditawarkan adapter AI.

| Tool | Fungsi dan waktu pemakaian |
|---|---|
| `describe_datascrip_source_inventory` | Mengenali dataset, bukti yang tersedia, dan cara query Datascrip |
| `orchestrate_business_process` | Titik awal pertanyaan proses bisnis; menggabungkan rekonstruksi, graph, source, dan gate bukti |
| `search_business_knowledge` | Menemukan rekonstruksi kanonis berdasarkan pertanyaan/alias |
| `retrieve_business_evidence` | Mengambil kutipan rekonstruksi terverifikasi, provenance, dan gap tanpa menjalankan trace |
| `search_reconstruction_sections` | Mencari bagian laporan dengan batas panjang dan nomor baris laporan |
| `list_reconstruction_artifacts` | Melihat katalog artifact rekonstruksi beserta provenance |
| `get_reconstruction_artifact` | Membaca artifact berdasarkan ID, dengan pagination |
| `get_business_process_reconstruction` | Membaca rekonstruksi berdasarkan nama proses kanonis |
| `get_analysis_coverage` | Memeriksa cakupan rentang kutipan source; bukan bukti runtime atau semua jalur |
| `discover_nav_entrypoint_candidates` | Menemukan entry point relevan jika object/proses belum diketahui |
| `analyze_nav_entrypoint_call_graph` | Analisis CALL flow dan table usage dengan batas tertentu |
| `search_nav_source_symbols` | Mencari identitas object/procedure/simbol terindeks |
| `lookup_nav_object_metadata` | Membaca metadata object dan bukti terkait |
| `lookup_nav_procedure_metadata` | Membaca detail procedure terindeks |
| `read_nav_object_cal_source` | Membaca source object asli dalam rentang/batas ukuran |
| `read_nav_procedure_cal_source` | Membaca source procedure yang teridentifikasi |
| `search_nav_object_source_previews` | Mencari teks pada source object |
| `inspect_nav_object_structure` | Audit source object dan bukti statis terkait |
| `find_nav_direct_callers` | Menemukan pemanggil langsung target |
| `find_nav_direct_callees` | Menemukan target yang dipanggil langsung |
| `trace_nav_transitive_callers` | Menelusuri pemanggil/dependensi transitif untuk penilaian dampak |
| `find_nav_table_references` | Membaca penggunaan table terindeks menurut jenis penggunaan |
| `analyze_nav_procedure_conditions` | Menjelaskan kondisi procedure dari analisis source |
| `trace_nav_bounded_call_paths` | Menelusuri alur statis dengan batas bawaan |
| `trace_nav_recursive_call_graph` | Penelusuran rekursif terbatas untuk gap yang masih memerlukan investigasi |
| `inspect_nav_call_graph_checkpoint` | Memeriksa status penelusuran dan kebutuhan kelanjutan |
| `list_nav_specialist_capabilities` | Menemukan specialist yang terdaftar dan kapabilitasnya |
| `delegate_nav_source_analysis` | Menjalankan specialist Code Intelligence dengan intent terstruktur |
| `delegate_nav_issue_diagnosis` | Menjalankan specialist Debugging untuk mengumpulkan bukti investigasi |
| `list_candidate_analysis_reports` | Menampilkan candidate tersimpan dengan filter dan pagination |
| `read_candidate_analysis_report` | Membaca detail dan laporan satu candidate tersimpan |

Dua specialist aktif adalah **Code Intelligence** dan **Debugging**. Keduanya menggunakan knowledge base bersama; istilah multi-agent di kode tidak berarti ada empat agent independen yang semuanya sudah diimplementasikan atau berjalan terus-menerus.

## Koneksi MCP dan integrasi AI

### MCP lokal: STDIO

```powershell
python -m nav_ai.mcp_server
```

Server menggunakan stdin/stdout untuk pesan protokol. Untuk client yang mendukung konfigurasi `mcpServers`, gunakan executable virtual environment dan path absolut:

```json
{
  "mcpServers": {
    "nav2015-agent": {
      "command": "C:\\Projects\\nav2015-agent\\.venv\\Scripts\\python.exe",
      "args": ["-m", "nav_ai.mcp_server"],
      "cwd": "C:\\Projects\\nav2015-agent"
    }
  }
}
```

Ganti path sesuai komputer. Dukungan `cwd` berbeda antarclient; bila tidak didukung, atur working directory pada launcher client. Data relatif harus mengarah ke root proyek. STDIO lokal tidak memakai header HTTP Bearer.

### MCP remote: Streamable HTTP

Adapter `nav_ai.mcp_http:create_http_app` digunakan untuk HTTP; Dockerfile menjalankannya dengan Uvicorn. Railway sudah memiliki bukti deployment pada checkpoint di atas. Entry point Vercel `api/index.py` juga tersedia, tetapi bukti Railway tidak membuktikan deployment Vercel.

Pasang server HTTP bila ingin menjalankannya lokal:

```powershell
python -m pip install uvicorn
```

Dengan `NAV_MCP_BEARER_TOKEN` sudah diatur melalui environment/secret manager:

```powershell
python -m uvicorn nav_ai.mcp_http:create_http_app --factory --host 127.0.0.1 --port 8000
```

Pada client atau MCP Inspector pilih **Streamable HTTP**, masukkan URL deployment yang benar, lalu sertakan `Authorization: Bearer <token>`. Untuk server lokal di atas, URL-nya `http://127.0.0.1:8000/`. Token harus sama dengan konfigurasi server dan tidak disimpan dalam Git.

| Konfigurasi | Fungsi |
|---|---|
| `NAV_MCP_BEARER_TOKEN` | Secret autentikasi wajib untuk HTTP |
| `PORT` | Port server container; Dockerfile memakai 8000 jika tidak disediakan |
| `OPENAI_API_KEY` | Kredensial adapter model opsional |
| `NAV_AI_MODEL` | Model untuk adapter OpenAI-compatible |
| `NAV_AI_BASE_URL` | Endpoint provider alternatif opsional |
| `NAV_AI_TIMEOUT` | Timeout adapter model |
| `NAV_SQL_CONNECTION_STRING` | Koneksi extractor SQL opsional; jangan dicetak atau di-commit |

HTTP mengembalikan 503 jika secret server tidak dikonfigurasi dan 401 jika kredensial tidak cocok. GET pada endpoint MCP stateless dapat menghasilkan 405; gunakan client MCP yang mengirim POST initialize/tools. Handshake berhasil belum membuktikan source, graph, dan laporan tersedia: uji satu pertanyaan yang benar-benar mengonsumsi bukti.

### Integrasi aplikasi AI

[AI orchestration](docs/AI_ORCHESTRATION.md) menyediakan `run_turn`, adapter OpenAI-compatible, dan `ConversationManager`. Adapter memilih specialist melalui tools terstruktur; hasil dikemas bersama bukti dan keterbatasannya. SDK `openai` bersifat opsional dan dipasang terpisah.

`ConversationManager` mempertahankan transcript per sesi di memori proses. Penyimpanan permanen/cross-process memerlukan implementasi store tambahan. API model dapat menimbulkan biaya dan mengirim konteks/evidence ke provider yang dikonfigurasi; pilih sumber data yang memang boleh digunakan pada integrasi tersebut.

## Cara membaca hasil analisis

### Tingkatan bukti

| Bukti | Yang dapat disimpulkan | Yang belum dapat disimpulkan |
|---|---|---|
| Source C/AL | Pernyataan/kondisi ada pada source dan baris tertentu | Baris tersebut dieksekusi |
| Dependency graph | Hubungan yang berhasil diekstrak dan diindeks | Semua dynamic dispatch atau trigger sudah tercakup |
| Control/data flow | Jalur kondisi, asal nilai, filter, atau efek statis yang didukung analyzer | Nilai aktual semua record saat transaksi |
| Configuration/SQL snapshot | Nilai yang diberikan/dibaca pada snapshot tertentu | Seluruh state atau hasil transaksi NAV |
| Runtime evidence | Perilaku yang benar-benar diamati pada kasus dan lingkungan yang diuji | Semua kasus lain otomatis benar |

Contoh: adanya `INSERT` atau `COMMIT` pada source tidak membuktikan transaksi berhasil diposting. Snapshot nilai suatu field dapat membantu evaluasi kondisi, tetapi tidak menggantikan eksekusi NAV lengkap.

| Field/label hasil | Cara membacanya |
|---|---|
| `answer_contract.ready` / `answer_gate.ready` | Syarat bukti wajib terpenuhi; bukan jaminan semua klaim semantik/runtime benar |
| `mandatory_unmet`, `next_actions` | Bukti wajib yang kurang dan langkah lanjut yang disarankan |
| `runtime_verified=false` / `runtime_executed=false` | Tidak ada klaim eksekusi NAV yang terverifikasi |
| `complete_process_coverage=false` | Jangan menyajikan hasil sebagai semua jalur proses |
| `truncated`, partial/continuation | Hasil dibatasi; lanjutkan secara terarah bila perlu |
| `unresolved`, ambiguous | Target/nilai belum dapat dipastikan; jangan ditebak |
| Citation / source span | Periksa apakah menunjuk source asli atau baris laporan; keduanya berbeda |
| Fingerprint / digest / provenance | Identitas input, analyzer, dan artifact untuk memeriksa kesesuaian |

Klasifikasi object membandingkan baseline dan hasil diff, bukan hanya `Modified=Yes` atau ID di atas 50000:

| Klasifikasi | Makna |
|---|---|
| `STANDARD_UNCHANGED` | Ada di baseline dan tidak berubah menurut pembanding |
| `MODIFIED_STANDARD` | Ada di baseline dan mengalami perubahan |
| `CUSTOM` | Hanya ada pada export company dibanding baseline yang dipakai |
| `ADDED` / `CHANGED` pada procedure | Procedure baru/berubah di object pembanding |

Domain hint seperti sales/warehouse dan role hint seperti posting/setup bersifat heuristik. Cluster menunjukkan kandidat yang terkait, bukan konfirmasi satu proses end-to-end.

## Cache, incremental, dan workflow

**Incremental ingest** memproses ulang source yang berubah. **Candidate reuse** memerlukan identitas source/analyzer, manifest, dependency proof, dan digest yang kompatibel. **Selective reuse indeks downstream** memiliki batasan tersendiri; keberhasilan incremental ingest tidak berarti semua indeks hanya dibangun parsial.

| Komponen | Fungsi |
|---|---|
| Source-object cache | Ekstraksi source per object untuk dipakai ulang; contoh `.cache/nav-source-objects/objects/codeunit/Codeunit60000.txt` |
| Analysis fingerprint | Membedakan hasil dari source/analyzer/konfigurasi yang berbeda |
| Global Analysis | Analisis lintas source yang dapat digunakan oleh banyak candidate |
| Candidate checkpoint | Melanjutkan candidate yang kompatibel tanpa mengulang hasil valid |
| Artifact GitHub Actions | Paket hasil job, laporan, manifest, atau bukti test; punya lifecycle retensi |
| Actions cache | Penyimpanan percepatan job; berbeda dari artifact hasil validasi |

Jika candidate diproses ulang, periksa fingerprint, perubahan analyzer, digest, schema, dan dependency proof. Nama file sama atau cache hit belum cukup untuk menerima hasil lama. Sebaliknya, perubahan README tidak membutuhkan retrace 785 candidate.

| Workflow/kelompok | Peran |
|---|---|
| NAV Agent Tests dan MCP Reconstruction Reader Tests | Validasi kode/kontrak sesuai trigger dan batch |
| NAV Datascrip Source Object Cache | Membuat snapshot source per object dan memverifikasi identitas |
| NAV Incremental Source Analysis | Ingest perubahan serta output indeks/analisis terkait |
| Datascrip Global Analysis | Menyediakan paket analisis global |
| Candidate-Level Business Process Inventory — Hardened | Perencanaan shard, trace, resume, merge, dan persist candidate |
| Datascrip Business Process Reconstruction | Rekonstruksi keluarga proses dari bukti yang tersedia |
| Static Coverage Closure / graph validation | Pemeriksaan source, graph, identitas, dan gap cakupan |
| Deployment attestation / remote MCP smoke test | Memeriksa transport, identitas deployment, dan konsumsi bukti |
| NAV Autonomous Project Runner | Orkestrasi pipeline manual sesuai gate; bukan ChatGPT yang selalu aktif |
| Cleanup workflows | Retensi/pembersihan artifact sesuai filter dan dry-run |

Definisi dan trigger aktual berada di [.github/workflows](.github/workflows). Push dokumentasi tidak menjamin suite penuh berjalan. Detail recovery queued run, retention, cache, dan dispatch ada di [Pipeline Operations](docs/PIPELINE_OPERATIONS.md).

Status pekerjaan disimpan dalam `EXECUTION_PLAN.md`, `EXECUTION_STATE.json`, dan `EXECUTION_LOG.md`; `MASTER_PLAN.md` menetapkan ruang lingkup proyek. `EXECUTION_STATUS.md`, `HANDOFF.md`, dan `WORKFLOW_FAILURES.md` menyimpan checkpoint dan riwayat operasional. Baca checkpoint terbaru sebelum checklist historis. GitHub Actions dapat berjalan setelah chat berakhir; ChatGPT tidak otomatis terus memantau di luar sesi aktif.

## Struktur direktori

| Path | Isi/fungsi |
|---|---|
| `src/nav_ai/analysis/` | Parser, ingest, diff, graph, trace, kondisi, lineage, snapshot |
| `src/nav_ai/agents/`, `src/nav_ai/core/` | Specialist dan registry/orchestrator |
| `src/nav_ai/mcp_server.py`, `src/nav_ai/mcp_http.py` | Transport STDIO dan HTTP |
| `src/nav_ai/business_process_orchestrator.py` | Penggabungan bukti proses bisnis dan gate kelengkapan |
| `data/input/<company>/` | Source export asli |
| `data/input/original/` | Baseline standar |
| `data/parsed/<company>/`, `data/snapshots/<company>/` | Output parser/ingest; bukan otomatis SQL runtime snapshot |
| `data/search/<company>/search.db` | Symbol index SQLite |
| `data/depgraph/<company>/depgraph.db` | Dependency graph SQLite |
| `reports/<company>/business_process/` | Candidate, registry, rekonstruksi, dan bukti bisnis |
| `reports/datascrip/runtime_validation/stage14/` | Bukti Stage14; nama folder tidak berarti NAV runtime terverifikasi |
| `scripts/`, `.github/workflows/`, `ci/` | Utilitas pipeline, workflow, konfigurasi validasi |
| `tests/` | Regression tests dan fixtures |
| `docs/`, `completed/`, `archive/` | Panduan teknis dan checkpoint historis |

## Glosarium

| Istilah | Penjelasan |
|---|---|
| NAV 2015 / C/AL | ERP Microsoft Dynamics NAV dan bahasa object yang dianalisis proyek ini |
| Object | Unit NAV seperti Table, Page, Codeunit, Report, XMLport, atau Query |
| Table / Record | Definisi tabel / variabel yang merepresentasikan record tabel |
| Page / Report | Antarmuka NAV / object pengolahan dan penyajian laporan |
| Codeunit | Object berisi logika bisnis dan procedure |
| XMLport / Query | Object pertukaran data / definisi pembacaan data terstruktur |
| Procedure / trigger | Routine bernama / routine yang dipanggil pada titik lifecycle NAV tertentu |
| SourceTable | Table sumber sebuah object seperti Page |
| Entry point | Titik awal analisis, misalnya action, trigger, atau procedure |
| Symbol | Nama/identitas terindeks: object, procedure, field, variabel, dan sebagainya |
| Caller / callee | Pemanggil / routine atau object yang dipanggil |
| Callsite | Lokasi baris source tempat pemanggilan ditulis |
| Dependency graph | Node dan edge yang merepresentasikan hubungan terindeks |
| CALL edge / reachability | Hubungan panggilan / keterjangkauan node lewat rangkaian edge |
| Impact analysis | Penelusuran dependensi yang berpotensi terdampak perubahan |
| Static analysis | Analisis source tanpa mengeksekusi NAV |
| Runtime validation | Pengujian perilaku aktual di lingkungan NAV yang sesuai |
| Control flow / branch | Urutan dan percabangan eksekusi, misalnya IF/ELSE/CASE |
| Data lineage / assignment | Asal dan perpindahan nilai / penetapan nilai pada variabel atau field |
| Record filter | Pembatas record seperti SETRANGE/SETFILTER yang memengaruhi pembacaan |
| VAR parameter | Parameter by-reference; perubahan dapat memengaruhi variabel pemanggil |
| Interprocedural | Analisis yang mengikuti efek/hubungan lintas procedure |
| Dynamic dispatch | Target pemanggilan bergantung nilai/configuration saat runtime |
| Event / Job Queue | Mekanisme event dan pekerjaan terjadwal NAV; deklarasi source bukan bukti pernah berjalan |
| Posting / ledger | Pemrosesan transaksi / catatan hasil pencatatan bisnis atau akuntansi |
| WMS | Warehouse Management System; konteks fitur gudang, termasuk kustomisasi |
| P2B | Label keluarga proses kustom pada registry Datascrip; makna bisnis rinci mengikuti bukti rekonstruksi, bukan singkatan yang diasumsikan |
| Cross-cutting | Logika bersama yang melintasi beberapa keluarga proses |
| Candidate / cluster | Kandidat titik masuk / kelompok kandidat berdasarkan kemiripan bukti |
| RBP / BPR | Istilah rekonstruksi proses bisnis di dokumen/workflow proyek; lihat keluarga proses kanonis |
| UKR | Unified Knowledge Retrieval; workstream pengambilan dan penggabungan bukti |
| Canonical | Identitas/laporan rujukan resmi pada registry proyek |
| Artifact / manifest | File hasil yang disimpan / metadata daftar, identitas, status, dan integritas hasil |
| SHA / SHA-256 / digest | Identitas commit/blob atau hash isi; jenis dan konteks harus dibedakan |
| Fingerprint | Identitas komposit input dan implementasi/config analisis untuk validitas reuse |
| Provenance / citation | Asal-usul bukti / rujukan lokasi yang mendukung hasil |
| Checkpoint / resume | Status tersimpan / melanjutkan pekerjaan dari status yang kompatibel |
| Incremental / full | Memproses perubahan dengan reuse / perhitungan ulang dalam cakupan yang dipilih |
| Fail closed | Menolak atau menandai hasil belum lengkap ketika bukti wajib tidak valid/tersedia |
| MCP / STDIO / Streamable HTTP | Protokol tools AI / transport proses lokal / transport HTTP |
| Bearer token | Secret yang dikirim dalam header autentikasi HTTP |
| LLM / adapter / orchestrator | Model bahasa / penghubung provider / pengatur pemilihan tools dan penggabungan hasil |
| CI / workflow run / shard | Pengujian otomatis / satu eksekusi workflow / bagian pekerjaan yang dibagi |
| Acceptance criteria | Syarat terukur untuk menyatakan ruang lingkup pekerjaan terpenuhi |

## Troubleshooting

| Gejala | Pemeriksaan dan tindakan |
|---|---|
| `No module named nav_ai` | Pastikan memakai Python virtual environment yang sudah menjalankan `pip install -e .` |
| `nav-intel` tidak ditemukan | Aktifkan environment atau gunakan `python -m nav_ai.analysis.intelligence` |
| Search DB/graph tidak ditemukan | Periksa working directory, `--company`, dan file indeks; restore hasil terverifikasi atau bangun komponen yang hilang |
| Source missing/ambiguous | Periksa ZIP, identitas object, duplikasi export, dan kecocokan source dengan indeks |
| Artifact stale/checksum mismatch | Cocokkan source/analyzer/manifest; jangan mengabaikan kegagalan integritas |
| Jawaban partial/truncated | Baca mandatory unmet/gap dan continuation; perluas batas hanya untuk bagian yang relevan |
| MCP HTTP 401 / 503 | Token client tidak cocok / token server belum dikonfigurasi |
| MCP GET 405 | Endpoint stateless menerima POST protokol; jangan menguji hanya dengan membuka URL di browser |
| MCP tersambung tetapi query gagal | Periksa keberadaan source, search DB, graph, report, serta identitas deployment |
| Remote timeout | Mulai dari rekonstruksi tersimpan, batasi query/trace, lalu periksa log dan latency aktual |
| Candidate berulang diproses | Periksa fingerprint, dependency proof, schema, dan manifest sebelum menyimpulkan cache rusak |
| IF/ELSE belum bisa dipastikan | Nilai record/config mungkin tidak tersedia; gunakan snapshot eksplisit bila sesuai dan tetap pisahkan runtime |
| Workflow queued | Periksa concurrency, runner, dan job aktif; ikuti panduan operasi sebelum membuat run tambahan |

## Pengujian dan dokumentasi lanjutan

Jalankan pengujian terfokus sesuai komponen yang berubah. Suite lengkap untuk validasi yang memang membutuhkannya:

```powershell
python -m pytest
```

Sebagian integrasi memerlukan source ZIP, graph, atau opt-in tertentu. Hasil skipped harus dilaporkan sebagai skipped; angka pada checkpoint historis bukan otomatis hasil test HEAD saat ini.

| Dokumen | Kapan dibaca |
|---|---|
| [MASTER_PLAN.md](MASTER_PLAN.md) | Ruang lingkup proyek dan acceptance criteria |
| [EXECUTION_PLAN.md](EXECUTION_PLAN.md), [EXECUTION_STATE.json](EXECUTION_STATE.json), [EXECUTION_LOG.md](EXECUTION_LOG.md) | Rencana aktif, status terstruktur, dan riwayat pekerjaan |
| [EXECUTION_STATUS.md](EXECUTION_STATUS.md), [HANDOFF.md](HANDOFF.md) | Checkpoint terbaru dan cara melanjutkan |
| [Stage14 evidence](reports/datascrip/runtime_validation/stage14/README.md) | Bukti validasi, identitas, dan batas klaim terbaru yang dirangkum di sini |
| [Code Intelligence](docs/CODE_INTELLIGENCE.md) | Query object/procedure/graph |
| [Agent Tool Contract](docs/AGENT_TOOL_CONTRACT.md) | Kontrak tools Python dan validasi argumen |
| [MCP Server](docs/MCP_SERVER.md) | Konfigurasi transport dan client; cocokkan katalog dengan `tools/list` versi aktif |
| [AI Orchestration](docs/AI_ORCHESTRATION.md) | Adapter provider, specialist, sesi, dan packaging bukti |
| [Incremental Analysis](docs/INCREMENTAL_ANALYSIS.md) | Identitas input dan reuse ingest |
| [Pipeline Operations](docs/PIPELINE_OPERATIONS.md) | Workflow, cache, artifact, resume, dan recovery |
| [Condition-to-Data Lineage](docs/CONDITION_TO_DATA_LINEAGE.md) | Kaitan kondisi dengan field/record |
| [Record Filter Value Lineage](docs/RECORD_FILTER_VALUE_LINEAGE.md) | Asal nilai filter dan keterbatasan resolusi |
| [Record Snapshot Contract](docs/RECORD_SNAPSHOT_CONTRACT.md) | Format snapshot eksplisit |
| [SQL Snapshot Extractor](docs/SQL_SERVER_SNAPSHOT_EXTRACTOR.md) | Mapping table, SELECT-only, dan konfigurasi SQL |
| [ChatGPT Autonomous Execution](docs/CHATGPT_AUTONOMOUS_EXECUTION.md) | Aturan eksekusi, checkpoint, dan batas sesi |

Beberapa dokumen menyimpan riwayat tahap lama. Untuk konflik status, gunakan checkpoint bertanggal terbaru dan bukti pada revisi yang sesuai; untuk nama/argumen tool, gunakan kode dan katalog server aktif.
