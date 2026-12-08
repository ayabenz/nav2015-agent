# Rencana Implementasi Incremental Source & Depth Tracing

Status dokumen: baseline rencana kerja  
Branch kerja: `feature/incremental-source-depth-tracing`  
Repository: `ayabenz/nav2015-agent`  
Base branch: `datascrip`  
Base commit yang ditetapkan saat branch dibuat: `b6801976db50092b5548ca308b5fa12d99509928`

Dokumen ini menjadi acuan utama agar implementasi tetap pada sasaran: **melanjutkan tracing tanpa mengulang pekerjaan yang masih valid**, baik ketika target depth dinaikkan maupun ketika source code berubah.

---

## 1. Tujuan akhir

Membangun pipeline candidate inventory yang mendukung tiga kemampuan:

1. **Depth resume** — jika kandidat sudah ditelusuri sampai depth 2 lalu target dinaikkan menjadi depth 5, proses melanjutkan dari frontier depth 2 untuk menemukan depth 3–5. Node dan evidence lama yang masih valid dipakai kembali.
2. **Incremental source invalidation** — jika source berubah, hanya kandidat dan bagian dependency yang terdampak yang dihitung ulang. Kandidat yang tidak terdampak tetap valid.
3. **Analyzer invalidation** — jika implementasi atau kontrak analyzer berubah sehingga hasil lama tidak kompatibel, hasil yang terdampak diinvalidasi secara terkontrol. Jangan memakai checkpoint yang tidak kompatibel.

Hasil akhir harus tetap deterministik, dapat diaudit, aman dari partial write, dan tidak membutuhkan full pipeline rerun untuk perubahan lokal yang dampaknya terbatas.

## 2. Prinsip arsitektur yang wajib dipertahankan

### 2.1 Fingerprint dan checkpoint memiliki fungsi berbeda

- **Fingerprint** menjawab: apakah data/hasil lama masih valid untuk digunakan?
- **Checkpoint** menjawab: dari titik mana pekerjaan dapat dilanjutkan?
- **Run policy** menjawab: seberapa jauh atau seberapa besar proses diminta berjalan pada eksekusi ini?

Jangan menjadikan target kedalaman sebagai identitas source atau analyzer. Jangan pula menganggap checkpoint yang ada otomatis valid hanya karena nama kandidat sama.

### 2.2 Pemisahan identitas

Rancang dan dokumentasikan fingerprint/identity secara terpisah:

| Identitas | Isi | Perubahan yang seharusnya memengaruhi |
|---|---|---|
| Source object fingerprint | Konten ternormalisasi atau hash byte source object sesuai kontrak | Perubahan object tersebut |
| Source snapshot fingerprint | Identitas snapshot source lengkap | Perubahan snapshot source |
| Analyzer fingerprint | Kode dan kontrak analyzer yang memengaruhi semantik hasil | Perubahan analyzer |
| Semantic configuration fingerprint | Opsi yang mengubah arti/isi hasil, misalnya aturan kondisi atau kedalaman interprocedural | Perubahan opsi semantik |
| Candidate dependency fingerprint | Kandidat dan himpunan dependency yang menjadi dasar hasil | Perubahan dependency kandidat |
| Run policy | Target `max_depth`, batas node, dan target eksekusi | Tidak mengubah identitas source/analyzer |

Catatan: `max_depth` harus menjadi target eksekusi, bukan bagian fingerprint identitas yang membuat hasil depth 2 dan depth 5 dianggap berasal dari input/analyzer berbeda. Batas seperti `max_nodes` perlu didefinisikan sebagai budget kumulatif dan disimpan sebagai metadata run. Opsi lain hanya boleh dikeluarkan dari fingerprint jika hasil turunannya dapat dihitung ulang secara aman.

### 2.3 Tidak boleh ada invalidasi global tanpa bukti dampak

Perubahan satu object tidak boleh otomatis membatalkan semua kandidat. Dampak harus dihitung melalui dependency index/graph, termasuk dependency tidak langsung dan relasi lintas kandidat.

### 2.4 Data lama tidak boleh hilang

- Hasil depth lebih tinggi tidak boleh ditimpa oleh hasil depth lebih rendah.
- Kegagalan saat menulis hasil baru tidak boleh merusak hasil valid terakhir.
- Penggabungan hasil harus atomik atau menggunakan pola staging lalu promote.
- Status `complete`, `partial`, `truncated`, dan `invalidated` harus dibedakan dengan jelas.

---

## 3. Inventaris kondisi awal yang sudah diketahui

Temuan berikut berasal dari pemeriksaan kode dan konteks pengerjaan sebelumnya. Semua lokasi dan asumsi harus diverifikasi kembali pada branch kerja sebelum perubahan kode dilakukan.

### 3.1 Fingerprint

File: `scripts/verify_inventory_fingerprint.py`

Temuan awal:
- Konstanta `CONFIG` pernah memuat `max_depth=2`, `max_nodes=500`, dan `max_interprocedural_depth=1`.
- `calculate_analyzer_fingerprint()` dan `calculate_fingerprint()` memasukkan konfigurasi tersebut ke payload fingerprint.
- Akibatnya perubahan target depth/node budget dapat mengubah fingerprint saat ini.
- `FINGERPRINT_CONTRACT_VERSION` yang tercatat saat audit adalah 2.
- Ada fingerprint Global Analysis yang memiliki compatibility anchor untuk mempertahankan key artifact yang telah dipublikasikan. Jangan mengubah kontrak ini tanpa audit consumer dan strategi kompatibilitas.

### 3.2 Tracing

File: `src/nav_ai/analysis/source_discovery.py`

Temuan awal:
- Fungsi `trace_call_graph(...)` membangun queue BFS baru untuk setiap pemanggilan.
- `depth_by_node` dan `parent_by_node` dibangun ulang.
- Tidak ditemukan mekanisme checkpoint/frontier persisten pada implementasi yang diperiksa.
- Ketika depth tercapai, node pada depth tersebut tidak diekspansi lebih jauh.
- Karena traversal dimulai ulang, kenaikan depth belum dapat melanjutkan dari frontier sebelumnya.

### 3.3 CLI inventory

File: `src/nav_ai/analysis/intelligence.py`

Argumen inventory yang pernah ditemukan:
- `--max-depth`
- `--max-nodes`
- `--max-interprocedural-depth`
- `--skip-conditions`
- parameter global analysis terkait.

Handler meneruskan opsi tracing ke generator business process inventory. Audit ulang semua pemanggil agar kontrak CLI dan library konsisten.

### 3.4 Merge dan workflow

File yang wajib diaudit:
- `scripts/run_candidate_inventory_shard.py`
- `scripts/workflows/merge_candidate_results.py`
- `.github/workflows/datascrip-candidate-inventory-hardened.yml`

Temuan awal:
- Merge memvalidasi fingerprint Global Analysis dan source.
- Metadata kandidat yang pernah diperiksa mensyaratkan `fingerprint_contract_version == 3` dan `analysis_fingerprint` yang cocok.
- Manifest mengelola status kandidat dan tidak memiliki konsep resume depth yang lengkap.
- Perlu dibuktikan bagaimana checkpoint/hasil kandidat dari workflow run sebelumnya dipulihkan. GitHub Actions artifact bersifat per-run dan tidak boleh diasumsikan tersedia otomatis pada run berikutnya.
- Implementasi resume belum boleh dianggap selesai sebelum persistence lintas-run benar-benar bekerja.

### 3.5 Ukuran dataset terdahulu (referensi, bukan jaminan kondisi terkini)

- Candidate inventory: 785 kandidat; laporan sebelumnya menyebut 785 completed.
- Source Object Cache: 4.696 NAV objects / 4.696 TXT files.
- Global invocation graph sebelumnya memiliki 29.271 roots, 52.123 static edges, 2.542 reached nodes, dan 27.271 roots belum ditelusuri.
- Angka ini perlu diverifikasi ulang dari artifact aktif sebelum dijadikan baseline pengujian atau klaim coverage.

---

## 4. Lingkup implementasi

### Tahap 0 — Baseline dan audit kontrak

1. Pastikan branch kerja dan base commit benar.
2. Ambil ulang versi terkini semua file yang disebut pada bagian 3.
3. Telusuri seluruh pemanggil fingerprint dan environment variable terkait:
   - source fingerprint
   - analyzer fingerprint
   - analysis fingerprint
   - Global Analysis fingerprint
   - validation fingerprint
4. Petakan artifact producer/consumer, cache, manifest, dan cara restore data antar-run.
5. Petakan output kandidat dan semua metadata yang dibutuhkan untuk merge.
6. Catat format checkpoint/output saat ini (jika ada) dan kompatibilitasnya.
7. Buat diagram alur data dari source snapshot sampai candidate report final.

**Kriteria selesai:** tersedia peta dependensi fingerprint dan persistence lintas-run; belum ada perubahan semantik kode.

### Tahap 1 — Kontrak identitas dan invalidation

1. Definisikan schema/version untuk source object identity, analyzer identity, semantic config identity, candidate dependency identity, dan run policy.
2. Pisahkan `max_depth` dari fingerprint identitas.
3. Tentukan perlakuan `max_nodes` sebagai budget kumulatif.
4. Pertahankan kompatibilitas Global Analysis artifact yang sudah ada jika secara semantik masih valid.
5. Tentukan kapan perubahan analyzer mengharuskan invalidasi penuh dan kapan migrasi checkpoint aman.
6. Pastikan perubahan source object dapat diidentifikasi secara granular.
7. Buat fungsi perbandingan identity yang eksplisit dan memiliki alasan invalidasi yang dapat dilaporkan.

**Kriteria selesai:** perubahan target depth saja tidak mengubah identity fingerprint; perubahan source/analyzer/semantic config terdeteksi dengan benar; tidak ada silent reuse atas data yang tidak kompatibel.

### Tahap 2 — Dependency index dan impact analysis

1. Buat/validasi index yang memetakan source object ke prosedur, call edge, kandidat, dan dependency transitif.
2. Simpan hash per object agar perubahan dapat dideteksi secara granular.
3. Deteksi object baru, berubah, dan terhapus.
4. Hitung kandidat terdampak melalui reverse dependency traversal.
5. Tangani dependency yang tidak diketahui/unresolved secara konservatif: jangan menyatakan kandidat tidak terdampak jika bukti dependency belum lengkap.
6. Perbarui index secara deterministik dan dapat direkonstruksi.

**Kriteria selesai:** perubahan object yang terisolasi hanya menandai kandidat yang terbukti terdampak; unknown dependency menghasilkan invalidasi konservatif yang terdokumentasi, bukan false negative.

### Tahap 3 — Resumable depth tracing

1. Rancang schema checkpoint berversi dan tervalidasi.
2. Checkpoint minimal memuat:
   - candidate identity
   - source snapshot/object identity yang relevan
   - analyzer dan semantic config identity
   - completed depth
   - requested depth terakhir
   - node yang sudah dikunjungi dan depth masing-masing
   - frontier node yang outgoing edge-nya belum diekspansi
   - parent/path metadata jika dibutuhkan laporan
   - edge/evidence state atau referensi ke state yang dapat direkonstruksi
   - cumulative node count dan node budget
   - status truncation dan alasan
3. Implementasikan resume dari frontier, bukan dari start node.
4. Pastikan setiap layer depth diselesaikan secara konsisten sebelum `completed_depth` dinaikkan.
5. Simpan checkpoint secara atomik.
6. Terapkan cumulative `max_nodes`; jangan reset budget setiap kali depth dinaikkan.
7. Jika proses terhenti, checkpoint terakhir harus tetap dapat digunakan.
8. Jika depth target sama atau lebih rendah dari completed depth, proses menjadi no-op dan tidak menurunkan hasil.
9. Jika depth target dinaikkan, ekspansi dimulai dari frontier terdahulu.
10. Node/edge duplikat dan cycle tidak boleh menyebabkan infinite traversal.

**Kriteria selesai:** depth 2 → 5 hanya mengekspansi frontier depth 2 dan layer baru; hasil depth 0–2 dipertahankan; pengulangan depth 5 tidak mengerjakan ulang traversal.

### Tahap 4 — Recompute downstream dan merge

1. Pisahkan hasil traversal inti dari analisis turunan (interprocedural, condition analysis, evidence aggregation, ranking/summary).
2. Tentukan komponen yang dapat memakai cache dan komponen yang wajib dihitung ulang setelah graph bertambah.
3. Saat graph bertambah, gabungkan node/edge secara deterministik.
4. Hitung ulang agregasi downstream yang dipengaruhi graph baru tanpa menelusuri ulang node lama.
5. Upsert hasil kandidat berdasarkan identity, bukan append membabi buta.
6. Jangan biarkan hasil yang lebih dangkal menimpa hasil yang lebih dalam.
7. Terapkan staging + atomic promotion agar kegagalan merge tidak merusak data valid.
8. Pertahankan provenance: source revision, object hashes, analyzer identity, depth, node budget, dan checkpoint schema.

**Kriteria selesai:** hasil final merupakan gabungan konsisten dari state lama yang valid dan delta baru; tidak ada duplikasi atau kehilangan evidence.

### Tahap 5 — Persistence lintas workflow run

1. Tentukan storage yang benar-benar tersedia lintas-run.
2. Audit artifact retention dan mekanisme download artifact dari run terdahulu.
3. Jangan mengandalkan artifact sementara dari run yang sama untuk resume pada run berbeda.
4. Pilih persistence yang tahan lama dan memiliki integrity validation, misalnya artifact store yang dapat diambil berdasarkan run/identity atau penyimpanan checkpoint khusus yang disepakati.
5. Simpan pointer/manifest yang menghubungkan candidate identity ke checkpoint yang tepat.
6. Restore checkpoint sebelum menentukan kandidat yang perlu dijalankan.
7. Jika checkpoint hilang/rusak/tidak cocok, fallback ke invalidasi kandidat terkait saja, bukan otomatis seluruh inventory.
8. Pastikan shard worker tidak saling menimpa checkpoint kandidat yang sama.

**Kriteria selesai:** workflow run kedua dapat menemukan dan melanjutkan checkpoint run pertama secara otomatis tanpa input manual yang tidak perlu.

### Tahap 6 — Workflow orchestration

1. Tambahkan penentuan status kandidat:
   - up-to-date
   - depth-extension-needed
   - source-invalidated
   - analyzer-invalidated
   - checkpoint-missing/corrupt
   - completed
2. Kandidat up-to-date dilewati.
3. Kandidat depth-extension-needed hanya melanjutkan frontier.
4. Kandidat source-invalidated diproses ulang sesuai impact set.
5. Kandidat analyzer-invalidated diproses sesuai kompatibilitas analyzer/checkpoint.
6. Global Analysis dan Extended Validation hanya dijalankan jika dependency/kontraknya memang berubah atau artifact yang dibutuhkan tidak valid.
7. Pertahankan shard parallelism dan isolasi artifact.
8. Hindari menjalankan workflow penuh untuk perubahan dokumentasi atau perubahan yang hanya membutuhkan focused tests.
9. Workflow harus menampilkan alasan mengapa setiap kandidat dijalankan atau dilewati.

**Kriteria selesai:** workflow otomatis memilih pekerjaan minimal yang benar dan tidak memaksa pengguna mengisi nilai yang dapat diturunkan dari manifest/artifact.

### Tahap 7 — Migrasi data yang sudah ada

1. Audit apakah hasil kandidat depth lama memiliki cukup metadata untuk menjadi checkpoint awal.
2. Jika cocok, buat migrator dari hasil lama ke checkpoint schema baru.
3. Validasi source/global/analyzer identity sebelum migrasi.
4. Tandai state migrasi dengan provenance dan schema version.
5. Jika bukti tidak cukup, jangan mengklaim hasil lama aman untuk resume; invalidasi hanya kandidat terkait.
6. Jangan mengubah fingerprint lama secara diam-diam atau memalsukan identity baru.
7. Uji migrasi pada subset kandidat sebelum seluruh inventory.

**Kriteria selesai:** hasil terdahulu yang kompatibel dapat menjadi baseline depth yang sudah selesai, sehingga implementasi fitur tidak memaksa semua kandidat mengulang depth 0 sampai N.

### Tahap 8 — Pengujian dan verifikasi

Tambahkan focused unit/integration tests minimal untuk:

- depth 2 → 5: hanya node frontier dan layer baru yang diekspansi;
- depth 5 → 5: no-op;
- depth 5 → 2: hasil depth 5 tidak turun;
- source object berubah: kandidat terdampak diinvalidasi;
- source object tidak terkait berubah: kandidat lain tetap valid;
- object dihapus/ditambah: dependency index dan impact set diperbarui;
- dependency transitif dan shared object;
- unresolved dependency: invalidasi konservatif;
- analyzer fingerprint berubah: checkpoint tidak kompatibel ditolak atau dimigrasikan secara eksplisit;
- semantic config berubah: hanya hasil yang bergantung pada konfigurasi itu yang dihitung ulang;
- max_nodes tercapai: status truncated benar dan dapat dilanjutkan bila budget dinaikkan;
- crash saat save/merge: checkpoint dan hasil valid terakhir tetap utuh;
- shard paralel: tidak ada race atau lost update;
- workflow run terpisah: checkpoint berhasil direstore;
- determinisme: urutan input/worker tidak mengubah hasil akhir.

Jalankan test suite yang relevan secara terfokus. Jangan menjalankan Hardened/Global Analysis penuh hanya untuk memvalidasi perubahan kecil. Jika perubahan analyzer memang mengubah fingerprint, rencanakan validasi pipeline penuh sebagai tahap terpisah setelah unit/integration tests dan migrasi dinyatakan aman.

**Kriteria selesai:** seluruh test kritis lulus, workflow YAML tervalidasi, dan simulasi dua workflow run membuktikan resume lintas-run.

---

## 5. Aturan keputusan untuk skenario utama

| Skenario | Perilaku wajib |
|---|---|
| Depth 2 → 5, semua identity cocok | Lanjut dari frontier depth 2 |
| Depth 5 → 5 | No-op |
| Depth 5 → 2 | Pertahankan hasil depth 5 |
| Source object berubah | Hitung kandidat terdampak; invalidasi granular |
| Source object tidak terkait berubah | Kandidat yang tidak terdampak tetap dipakai |
| Analyzer berubah | Validasi kompatibilitas; invalidasi/migrasi secara eksplisit |
| Semantic config berubah | Recompute komponen yang bergantung pada konfigurasi |
| max_nodes dinaikkan | Lanjutkan dari frontier dengan budget kumulatif baru |
| Checkpoint rusak/hilang | Rebuild kandidat terkait saja bila memungkinkan |
| Workflow gagal di tengah layer | Gunakan checkpoint layer terakhir yang committed |
| Global Analysis artifact tidak cocok | Jangan memakai artifact tersebut; tentukan ulang scope dependency yang terdampak |

---

## 6. Batasan dan hal yang tidak boleh dilakukan

- Jangan mengubah branch `datascrip`; seluruh implementasi dilakukan di branch fitur.
- Jangan mengubah Global Analysis fingerprint/artifact key tanpa memahami seluruh consumer dan menyediakan strategi kompatibilitas.
- Jangan menghapus cache/artifact lama sebelum migrasi dan verifikasi selesai.
- Jangan menjalankan ulang 785 kandidat hanya karena target depth berubah.
- Jangan menganggap perubahan satu source object selalu berdampak pada satu kandidat; shared/transitive dependency harus dihitung.
- Jangan menggunakan checkpoint jika source/analyzer/semantic identity tidak cocok.
- Jangan menaikkan completed depth jika seluruh node pada layer sebelumnya belum diproses.
- Jangan menganggap artifact workflow tersedia lintas-run tanpa mekanisme restore yang telah diuji.
- Jangan menyatakan workflow selesai hanya karena YAML valid; buktikan perilaku resume.
- Jangan mengorbankan validitas hasil demi menghindari re-run. Recompute hanya bagian yang benar-benar tidak kompatibel.

---

## 7. Status pekerjaan

### Sudah dilakukan

1. Menetapkan kebutuhan utama: depth dapat dinaikkan secara incremental tanpa menelusuri ulang depth sebelumnya.
2. Menetapkan kebutuhan tambahan: perubahan source harus menginvalidasi hanya kandidat/hasil yang terdampak.
3. Menetapkan kebutuhan analyzer invalidation agar hasil dari implementasi analyzer yang tidak kompatibel tidak digunakan kembali.
4. Menyepakati prinsip bahwa target depth tidak boleh mengubah fingerprint identitas source/analyzer.
5. Mengidentifikasi lokasi kode awal untuk audit: fingerprint verifier, source discovery, inventory CLI, shard runner, merge script, dan workflow hardened.
6. Membuat branch kerja `feature/incremental-source-depth-tracing` dari base `datascrip` pada commit `b6801976db50092b5548ca308b5fa12d99509928`.
7. Menambahkan dokumen rencana ini sebagai acuan implementasi.

### Belum dilakukan

- Belum ada perubahan implementasi tracing/checkpoint.
- Belum ada pemisahan fingerprint dalam kode.
- Belum ada dependency index atau impact analysis baru.
- Belum ada persistence checkpoint lintas workflow run yang dibuktikan.
- Belum ada migrasi hasil kandidat lama.
- Belum ada perubahan workflow orchestration.
- Belum ada focused test baru atau hasil test yang dapat diklaim lulus.
- Belum ada full pipeline run untuk fitur ini.

Status keseluruhan: **branch dan rencana kerja tersedia; implementasi belum dimulai.**

---

## 8. Urutan kerja yang harus diikuti

Urutan wajib agar tidak membangun fitur di atas asumsi yang salah:

1. Audit baseline dan persistence lintas-run (Tahap 0).
2. Finalisasi identity/fingerprint contract (Tahap 1).
3. Implementasi dependency index dan impact analysis (Tahap 2).
4. Implementasi checkpoint dan resume BFS (Tahap 3).
5. Implementasi downstream recompute dan merge (Tahap 4).
6. Implementasi persistence lintas-run (Tahap 5).
7. Integrasikan workflow orchestration (Tahap 6).
8. Migrasikan hasil lama yang terbukti kompatibel (Tahap 7).
9. Jalankan seluruh focused tests dan verifikasi workflow (Tahap 8).

Jangan melompat langsung mengubah workflow sebelum kontrak identity, format checkpoint, dan persistence ditetapkan.

## 9. Definition of Done

Fitur baru hanya boleh dinyatakan selesai jika semua poin berikut terbukti:

- [ ] Depth 2 → 5 melanjutkan dari frontier, bukan start node.
- [ ] Depth 5 → 5 tidak melakukan traversal ulang.
- [ ] Depth yang lebih rendah tidak menurunkan/menghapus hasil yang lebih dalam.
- [ ] Perubahan satu object hanya memproses ulang kandidat yang terdampak menurut dependency graph.
- [ ] Kandidat yang tidak terdampak tetap menggunakan hasil sebelumnya.
- [ ] Perubahan analyzer terdeteksi dan ditangani melalui invalidasi/migrasi eksplisit.
- [ ] Checkpoint memiliki schema version dan identity validation.
- [ ] Checkpoint bertahan lintas workflow run dan dapat direstore otomatis.
- [ ] Node budget kumulatif dan status truncation benar.
- [ ] Merge atomik, deterministik, dan tidak kehilangan evidence.
- [ ] Workflow melaporkan alasan kandidat diproses/dilewati.
- [ ] Focused tests lulus, termasuk skenario crash, concurrency, dan resume lintas-run.
- [ ] Tidak ada klaim keberhasilan berdasarkan YAML validation saja.
- [ ] Branch fitur siap direview tanpa mengubah branch `datascrip`.

---

## 10. Format laporan progres berikutnya

Setiap pembaruan progres implementasi harus mencantumkan:

1. **Tahap:** tahap dan subtask yang sedang dikerjakan.
2. **File:** file yang diperiksa/diubah.
3. **Perubahan nyata:** perilaku atau kontrak yang sudah berubah.
4. **Verifikasi:** test/command yang benar-benar dijalankan dan hasil aktual.
5. **Belum selesai:** risiko, blocker, dan pekerjaan tersisa.
6. **Dampak pipeline:** apakah perubahan memengaruhi fingerprint, artifact, atau perlu menjalankan workflow tertentu.

Laporan harus membedakan dengan tegas antara rencana, sudah diubah, sudah dites, dan sudah terbukti di workflow.


---

## 11. Hasil audit aktual Tahap 0 (pemeriksaan branch fitur)

Pemeriksaan dilakukan terhadap file pada branch fitur setelah dokumen rencana dibuat. Temuan berikut merupakan kondisi kode yang benar-benar terlihat pada snapshot audit ini.

### 11.1 Kontrak fingerprint kandidat saat ini

File: `scripts/workflows/inventory_utils.py`

- `compute_analysis_fingerprint(global_fingerprint)` memasukkan hash banyak file analyzer dan workflow ke `candidate_analyzer_code`.
- Konfigurasi fingerprint secara eksplisit memuat `max_depth: 2`, `max_nodes: 500`, `max_interprocedural_depth: 2`, `analyze_conditions: true`, dan `include_standard: false`.
- Karena itu perubahan target depth atau node budget saat ini mengubah `analysis_fingerprint`, sehingga artifact kandidat lama tidak dapat dipakai ulang.
- Fingerprint ini juga memasukkan file orchestration seperti shard runner, planner, validator, merger, summary builder, dan workflow YAML. Ini membuat perubahan mekanik workflow berpotensi menginvalidasi hasil kandidat meskipun semantik tracing tidak berubah.
- `compute_execution_fingerprint()` sudah ada untuk konfigurasi eksekusi worker/shard, tetapi belum menggantikan konfigurasi depth/node pada analysis fingerprint.

File: `scripts/verify_inventory_fingerprint.py`

- `CONFIG` masih memuat `max_depth=2` dan `max_nodes=500`.
- `calculate_analyzer_fingerprint()` dan `calculate_fingerprint()` memasukkan `CONFIG`.
- Global Analysis artifact discovery memilih artifact berdasarkan fingerprint tersebut. Perubahan konfigurasi tidak boleh dilakukan sebelum dampak ke producer, consumer, dan compatibility anchor dipetakan.

### 11.2 Perilaku worker saat ini

File: `scripts/run_candidate_inventory_shard.py`

- Worker menjalankan setiap kandidat sebagai proses `nav-intel inventory` terpisah.
- Argumen tracing saat ini ditulis tetap: `--max-depth 2`, `--max-nodes 500`, `--max-interprocedural-depth 2`.
- Setiap kandidat memulai output directory kerja baru; direktori `_work` lama dihapus saat worker memulai kandidat.
- Worker memvalidasi satu kandidat selesai, melakukan compaction, membuat ZIP, lalu mengunggah result ZIP dan manifest.
- Manifest yang ada mengikat kandidat ke Global Analysis fingerprint dan analysis fingerprint, tetapi belum menyimpan checkpoint BFS/frontier.
- Debug metadata/heartbeat yang ada adalah telemetry proses, bukan traversal checkpoint dan tidak bisa dipakai untuk resume.

### 11.3 Mekanisme reuse antar-run yang sudah tersedia

File:
- `.github/workflows/datascrip-candidate-inventory-hardened.yml`
- `scripts/workflows/validate_reusable_manifests.py`
- `scripts/workflows/plan_candidate_matrix.py`
- `scripts/workflows/download_reusable_zips.py`
- `scripts/workflows/merge_candidate_results.py`

Yang sudah tersedia:
- Workflow memindai run terdahulu dari workflow Candidate Inventory dan mencari artifact `candidate-manifest-*` serta `candidate-result-*` yang belum expired.
- Validator mengunduh manifest terbaru per kandidat, memvalidasi Global Analysis fingerprint, analysis fingerprint, artifact ID, nama, ukuran, SHA-256, dan required files.
- ZIP hasil kandidat yang valid dapat diunduh ulang dan dimasukkan ke agregasi run saat ini.
- Planner melewati kandidat yang memiliki artifact reusable atau record completed yang cocok.
- Merge menyimpan `candidate_manifest.json` dan laporan kandidat ke repository.

Batasan reuse saat ini:
- Yang dipulihkan adalah **hasil kandidat yang sudah selesai**, bukan state traversal yang belum selesai.
- Validator manifest mewajibkan status `completed`; tidak ada kontrak checkpoint `partial`/frontier.
- Manifest reuse saat ini mensyaratkan analysis fingerprint yang sama persis. Karena fingerprint memasukkan depth, perubahan depth memaksa retrace.
- Registry kandidat yang committed adalah snapshot agregasi, bukan sumber kebenaran tunggal untuk reuse; validator artifact memeriksa setiap manifest secara independen.
- Artifact ZIP/manifest mengikuti retention GitHub Actions dan bisa expired. Jika artifact tidak tersedia, sistem tidak dapat menganggap hasil tersebut reusable.
- Cache `.cache/nav-artifacts` mempercepat download, tetapi key cache memuat run id/attempt dan restore prefix; ini cache download, bukan durable checkpoint traversal.

### 11.4 Risiko branch safety yang harus ditangani sebelum workflow diuji

Workflow yang diperiksa memiliki beberapa referensi literal ke branch `datascrip`:
- discovery Global Analysis dibatasi ke run pada branch `datascrip`;
- discovery Candidate Inventory dibatasi ke run pada branch `datascrip`;
- validasi provenance mengharuskan Extended Validation berasal dari branch `datascrip`;
- tahap commit melakukan push hasil ke `refs/heads/datascrip`.

Konsekuensi: workflow fitur yang dijalankan dari branch fitur berpotensi membaca artifact branch utama dan, yang lebih berbahaya, mem-push laporan/registry ke `datascrip`. Sebelum menjalankan workflow dari branch fitur, perilaku ini harus dibuat branch-aware dan aman. Pengujian awal sebaiknya tidak menjalankan workflow tersebut sampai guard ini selesai.

### 11.5 Temuan tambahan pada planner dan merger

- Planner memutuskan reusable/completed berdasarkan Global Analysis fingerprint dan analysis fingerprint yang sama, tanpa membandingkan requested depth dengan completed depth.
- Candidate registry tidak menyimpan `completed_depth`, `requested_depth`, `node_count`, atau checkpoint reference.
- Merge melakukan upsert record kandidat dari ZIP baru, tetapi belum menerapkan aturan “hasil depth lebih rendah tidak boleh menimpa hasil lebih tinggi”.
- Merge mempertahankan record yang cocok dari registry sebelumnya dan mengharuskan seluruh katalog kandidat terwakili sebelum publish.
- Ini merupakan fondasi reuse hasil final, tetapi belum cukup untuk depth resume.

### 11.6 Kesimpulan Tahap 0

**Reuse hasil kandidat lintas-run sudah ada, tetapi resumable traversal belum ada.** Pipeline sekarang dapat melewati kandidat yang sudah selesai pada fingerprint yang sama; pipeline belum dapat melanjutkan kandidat yang sama dari frontier depth terdahulu.

Desain implementasi harus memanfaatkan mekanisme artifact discovery yang sudah ada, tetapi memperluas artifact kandidat agar membawa checkpoint/state yang dapat divalidasi. Jangan membangun ulang mekanisme artifact discovery dari nol.

Sebelum implementasi:
1. Pisahkan semantic analysis identity dari run policy dan workflow implementation hash.
2. Tambahkan depth metadata serta checkpoint schema pada artifact kandidat.
3. Perluas validator artifact untuk mengenali checkpoint yang valid dan hasil completed pada depth tertentu.
4. Perluas planner agar membedakan up-to-date, depth extension, source invalidation, dan analyzer invalidation.
5. Tambahkan branch-aware guard agar workflow fitur tidak pernah menulis ke `datascrip` tanpa instruksi eksplisit.


## 12. Status setelah audit Tahap 0

**Tahap 0 — Audit baseline dan persistence lintas-run: SELESAI pada level inspeksi kode.**

Bukti yang diperiksa:
- `scripts/verify_inventory_fingerprint.py`
- `scripts/workflows/inventory_utils.py`
- `src/nav_ai/analysis/source_discovery.py`
- `src/nav_ai/analysis/intelligence.py`
- `src/nav_ai/analysis/business_inventory.py`
- `scripts/run_candidate_inventory_shard.py`
- `scripts/workflows/validate_reusable_manifests.py`
- `scripts/workflows/plan_candidate_matrix.py`
- `scripts/workflows/merge_candidate_results.py`
- `scripts/workflows/download_reusable_zips.py`
- `.github/workflows/datascrip-candidate-inventory-hardened.yml`

Kesimpulan teknis:
1. Pipeline sudah memiliki reuse artifact **hasil kandidat completed** lintas-run.
2. Pipeline belum memiliki checkpoint traversal atau resume frontier.
3. Target depth dan max_nodes saat ini ikut menentukan analysis fingerprint, sehingga depth-only extension membuat artifact lama ditolak.
4. Worker selalu memulai direktori kerja kandidat dari kondisi kosong dan memakai depth/node budget tetap.
5. Workflow saat ini memiliki hardcoded branch `datascrip` pada discovery dan push; branch safety wajib dibereskan sebelum workflow fitur dapat diuji.
6. Global Analysis fingerprint harus dipertahankan kompatibel selama tidak ada perubahan semantik Global Analysis; jangan mengubahnya hanya untuk menampung run policy candidate tracing.

**Tahap berikutnya: Tahap 1 — Finalisasi identity/fingerprint contract.**

Urutan subtask Tahap 1:
- 1A. Petakan seluruh pemanggil `compute_analysis_fingerprint` dan `verify_inventory_fingerprint.py`.
- 1B. Definisikan fingerprint semantic candidate tracing yang tidak memuat target `max_depth` dan `max_nodes`.
- 1C. Definisikan run policy metadata untuk depth/node budget dan completed depth.
- 1D. Definisikan kompatibilitas artifact lama: migrasi hanya jika metadata dan hasil lama cukup membuktikan kesesuaian; jika tidak, invalidasi terarah.
- 1E. Pastikan Global Analysis fingerprint/artifact key tidak berubah akibat perubahan run policy candidate tracing.
- 1F. Tambahkan unit tests untuk identity stability dan invalidation.

**Peringatan implementasi:** perubahan file analyzer memang mengubah code hash yang dipakai saat ini. Jangan menghapus hash kode analyzer demi mempertahankan reuse. Desain harus memisahkan perubahan mekanisme checkpoint dari perubahan semantik hasil, dengan versi kontrak/migrasi yang eksplisit. Artifact lama hanya boleh diadopsi sebagai baseline checkpoint depth lama setelah lolos validasi; tidak boleh sekadar diberi fingerprint baru.

Status keseluruhan diperbarui: **Tahap 0 selesai; Tahap 1 belum dimulai. Tidak ada source code analyzer atau workflow yang diubah dalam audit ini.**


## 13. Audit lanjutan Tahap 1 — seluruh pemanggil dan risiko kompatibilitas

### 13.1 Pemanggil fingerprint yang terkonfirmasi

- `scripts/workflows/plan_candidate_matrix.py` memanggil `compute_analysis_fingerprint(global_fingerprint)` untuk memutuskan apakah candidate report dalam registry dapat dilewati.
- `scripts/workflows/validate_reusable_manifests.py` memanggil fungsi yang sama untuk memvalidasi artifact lintas-run.
- `scripts/run_candidate_inventory_shard.py` menerima `ANALYSIS_FINGERPRINT` dari workflow dan menuliskannya ke manifest artifact.
- `scripts/workflows/merge_candidate_results.py` memvalidasi fingerprint pada metadata hasil kandidat dan registry sebelum publish.
- `scripts/workflows/inventory_utils.py` juga menyediakan `compute_execution_fingerprint(config)`, yang didokumentasikan sebagai diagnostic identity worker/shard dan tidak digunakan untuk gating reuse.

### 13.2 Kontrak yang berjalan saat audit

`compute_analysis_fingerprint()` saat ini meng-hash:
- `pyproject.toml`;
- source object cache action dan script;
- shard runner dan instrumentation;
- utility, planner, validator, merger, summary builder, downloader;
- seluruh `src/nav_ai/analysis/*.py`;
- workflow Candidate Inventory;
- Global Analysis fingerprint;
- konfigurasi literal `max_depth=2`, `max_nodes=500`, `max_interprocedural_depth=2`, `analyze_conditions=true`, `include_standard=false`.

Dampaknya:
- perubahan depth/node budget mengubah fingerprint;
- perubahan file orchestration, termasuk workflow YAML, juga mengubah fingerprint;
- perubahan analyzer modules mengubah fingerprint;
- `max_interprocedural_depth`, `analyze_conditions`, dan `include_standard` memang mengubah hasil dan harus tetap dianggap semantic config sampai ada mekanisme recompute terpisah.

### 13.3 Dua lapisan fingerprint yang tidak boleh dicampur

Keputusan desain untuk implementasi:
1. **Candidate semantic fingerprint**: Global Analysis identity + hash kode yang benar-benar menghasilkan candidate trace/evidence + semantic options. Tidak memasukkan target depth, cumulative node budget, shard settings, atau workflow orchestration.
2. **Candidate run policy**: requested depth, cumulative max_nodes, shard/worker settings, retry policy. Disimpan sebagai metadata artifact/run dan tidak digunakan untuk menyatakan semantic incompatibility.

Global Analysis fingerprint dari `verify_inventory_fingerprint.py` tetap kontrak terpisah. Jangan mengubah `CONFIG` global hanya untuk membuat candidate depth incremental karena itu akan mengganti Global Analysis key yang sudah dipublikasikan.

### 13.4 Keputusan kompatibilitas sebelum mengubah fungsi aktif

Mengubah `compute_analysis_fingerprint()` langsung akan membuat fingerprint baru. Artifact lama dengan fingerprint lama akan ditolak oleh validator, meskipun source dan analyzer semantics tidak berubah. Itu berisiko memicu retrace seluruh kandidat dan bertentangan dengan tujuan menghindari pekerjaan ulang.

Karena itu implementasi harus dilakukan sebagai transisi kompatibel:
- Introduce explicit fingerprint contract version dan fungsi baru untuk semantic identity.
- Pertahankan kemampuan menghitung/mengenali legacy identity selama masa migrasi.
- Validator harus dapat mengadopsi artifact legacy hanya jika Global Analysis fingerprint, source revision/object identity, semantic options, required files, ZIP integrity, dan provenance dapat diverifikasi.
- Migrator mengubah manifest/metadata menjadi schema baru tanpa mengubah isi trace lama, dan mencatat bahwa state lama hanya baseline hasil completed pada depth yang tercatat/terbukti.
- Jika artifact lama tidak menyimpan depth atau provenance yang cukup, jangan menebak nilainya; artifact itu tidak boleh dipakai sebagai checkpoint resume.
- Jangan memperbarui semua artifact hanya dengan menyalin fingerprint baru ke manifest. Itu bukan migrasi yang sah.
- Setelah migrasi selesai dan terukur, legacy acceptance dapat dihapus pada versi kontrak berikutnya.

### 13.5 Status Tahap 1

- Audit pemanggil utama fingerprint selesai untuk planner, reusable manifest validator, worker producer, dan merger.
- Keputusan pemisahan semantic identity/run policy terdokumentasi.
- Risiko invalidasi massal akibat perubahan fingerprint langsung teridentifikasi.
- **Belum ada perubahan kode fingerprint** karena jalur migrasi legacy belum diimplementasikan. Mengubah fungsi aktif sebelum migrator/validator siap akan membuat artifact lama tidak reusable.
- Berikutnya: implementasikan fungsi fingerprint versi baru dan metadata run policy secara additive, kemudian migrator/validator kompatibel sebelum mengganti gating planner.

Status: **Tahap 1 — audit dan desain kontrak selesai; implementasi kode belum selesai.**


## 14. Implementasi awal Tahap 1 — fingerprint additive

Commit implementasi:
- `6857d5318dd16e3746b5d90a17015435bd016ea6`: menambahkan `compute_candidate_semantic_fingerprint()`, `compute_legacy_analysis_fingerprint()`, dan `candidate_run_policy()` di `scripts/workflows/inventory_utils.py`.
- `bda68fb9668f74ef5c9471d9b79c1defaf232371`: menambahkan `tests/test_candidate_fingerprint_contract.py`.

Kontrak yang ditambahkan:
- Semantic fingerprint mengikat Global Analysis fingerprint, hash kode `src/nav_ai/analysis/*.py`, instrumentation, `pyproject.toml`, dan opsi semantic.
- `max_depth` dan `max_nodes` hanya masuk metadata run policy yang divalidasi, bukan semantic fingerprint.
- Fungsi fingerprint lama tetap tersedia tanpa perubahan perilaku sebagai jalur legacy.

Batas aman tahap ini:
- Pemanggil aktif planner, validator, worker, dan merger **belum dialihkan** ke fingerprint baru. Dengan demikian belum ada perubahan keputusan reuse artifact produksi dan tidak ada risiko artifact lama mendadak dianggap tidak valid akibat transisi parsial.
- Manifest worker belum menulis semantic fingerprint/run policy baru.
- Legacy artifact belum dimigrasikan atau diterima sebagai checkpoint resume; hanya jalur penghitungan legacy yang dipertahankan.
- Belum menjalankan pytest atau workflow GitHub Actions pada tahap ini. File test sudah ditambahkan, tetapi statusnya belum terverifikasi lewat eksekusi.

Status: **Tahap 1 — helper additive dan test awal ditambahkan; integrasi consumer serta verifikasi runtime masih tertunda.**


## 15. Integrasi transisi fingerprint dan metadata artifact

Perubahan:
- `d161b3c` dan `e47ea81`: legacy fingerprint direproduksi dari seluruh file input pada commit baseline `b6801976db50092b5548ca308b5fa12d99509928`, bukan dari file yang sedang berubah. Jika commit baseline tidak tersedia, fungsi gagal tertutup.
- `43ace24`: worker menulis `semantic_fingerprint`, versi kontraknya, dan `run_policy` ke `candidate_metadata.json` serta candidate manifest. Field legacy `analysis_fingerprint` dan versi kontrak lama tetap dipertahankan.
- `1e86fae`: reusable manifest validator membandingkan fingerprint lama dengan hasil rekonstruksi historis. Jika manifest memiliki semantic fingerprint, nilainya juga harus cocok. Manifest lama tanpa field semantic ditandai `legacy_completed_only=true` pada validated index.
- `f6d435f`: planner memakai legacy fingerprint untuk mempertahankan kompatibilitas registry dan mengeluarkan semantic fingerprint sebagai output terpisah.
- Perbaikan newline/syntax dan test: `0d804c3`, `0b69f01`, `b356cd9`, `2339ea9`.

Batas kompatibilitas:
- Legacy artifact dapat dipakai sebagai hasil completed pada kontrak lama jika semua pemeriksaan validator yang ada lolos.
- Legacy artifact tidak dianggap memiliki BFS checkpoint dan tidak boleh dipakai untuk resume depth.
- Artifact baru menyimpan semantic identity dan run policy, tetapi worker masih menjalankan depth 2/node budget 500. Resume frontier belum diimplementasikan.
- Planner belum menggunakan semantic fingerprint untuk menganggap hasil berbeda analyzer kompatibel; legacy fingerprint tetap menjadi gating hasil completed selama transisi.

Verifikasi:
- File test diperbarui untuk memeriksa determinisme fingerprint legacy dan validasi run policy.
- **Belum menjalankan pytest atau GitHub Actions**; hasil runtime belum terverifikasi.
- Perlu verifikasi bahwa workflow checkout menyediakan commit baseline melalui Git history. Workflow checkout saat ini memakai `fetch-depth: 0` pada tahap persiapan; jika checkout lain menjalankan helper ini, persyaratan history harus dipenuhi juga.

Status: **Tahap 1 — transisi metadata dan validasi legacy diimplementasikan secara additive; verifikasi runtime dan pengaktifan semantic fingerprint sebagai gating belum selesai.**


## 16. Tahap 2 — dependency impact analysis (implementasi awal)

Perubahan kode:
- `61b5e92`: menambahkan `build_reverse_call_dependencies()` untuk membangun reverse index object-level dari edge CALL.
- `8e39b07`: menambahkan pemetaan source label ke object NAV melalui tabel `symbols`, serta helper `affected_candidates_for_source_changes()`.
- `d679bed`: memperluas reverse index agar turut menangani CALL dari object scope dan trigger scope, bukan hanya procedure-to-procedure.
- Test awal di `2676493` menguji pemetaan source filename ke kandidat terdampak melalui rantai caller.

Kontrak:
- File source yang berubah dipetakan ke object type/id berdasarkan `symbols.source_file`.
- Kandidat terdampak adalah object yang berubah ditambah seluruh caller transitif melalui CALL edges.
- Traversal cycle-safe dan deterministik.
- Helper hanya menyimpulkan dampak berdasarkan static CALL graph. Dynamic RUN, trigger implisit, external event, dan objek yang tidak tercatat di symbol index tidak boleh dianggap sudah tercakup.

Batas yang masih tersisa:
- Helper sudah tersedia, tetapi **belum menjadi planner gate**. Planner belum menerima daftar changed source labels dari diff source archive/commit.
- Global Analysis fingerprint masih menjadi syarat exact-match pada reusable validator. Perubahan source yang mengganti Global Analysis fingerprint saat ini tetap dapat menolak artifact lama secara massal sebelum impact filter dapat mengadopsi hasil yang tidak terdampak.
- Untuk menyelesaikan invalidasi lintas source revision dengan aman, pipeline perlu menyimpan dependency snapshot per kandidat dan membandingkan old/new source-object identities serta graph edges. Helper saat ini adalah fondasi algoritmik, bukan klaim bahwa invalidasi selektif lintas revision sudah aktif.

Status Tahap 2: **helper reverse-dependency dan source-to-object tersedia; integrasi planner dan cross-revision reuse belum selesai.**

## 17. Tahap 3 — BFS checkpoint dan depth extension

Perubahan kode:
- `44d03e1`: `trace_call_graph()` menerima `checkpoint` dan `checkpoint_identity`, menyimpan depth map, parent map, expanded nodes, frontier, visited count, truncation state, requested depth, dan cumulative node budget.
- `5ce70f4`, `5ea97a8`, `a1683bc`, `ae1c5d5`: inventory menyimpan checkpoint per kandidat secara atomic, memvalidasi identity, dan mengekspos CLI `--checkpoint-dir` serta `--checkpoint-identity`.
- `ded63d0`, `ccb716d`, `7c2704c`: worker menerima max depth/node budget, mengemas checkpoint ke ZIP, serta mencatat completed depth dan checkpoint path dalam manifest.
- `3fa00aa`, `441365e`, `3cce74f`, `785b7b5`, `7f42e7a`: workflow/planner menerima requested depth, mendeteksi artifact yang memerlukan depth extension, dan menandai kandidat yang memiliki checkpoint kompatibel.
- `f88f21e`, `5cbfe34`, `972150c`: worker mengunduh hanya artifact yang diperlukan shard, memulihkan checkpoint, dan menolak resume jika identity/start tidak cocok.
- `56a6d6b`, `f23abab`: merger mencatat depth metadata dan menolak hasil yang lebih dangkal ketika registry sudah memiliki completed depth yang lebih tinggi.
- Test dasar BFS resume dan checkpoint identity ada di `6f83d34`; path normalization diperbaiki pada `96d8d2c`.

Semantik BFS:
- `completed_depth` adalah layer terdalam yang seluruh node-nya sudah diekspansi. Node di batas requested depth tetap berada di frontier.
- Depth 2 menghasilkan frontier depth 2; run depth 5 dapat melanjutkan frontier tersebut.
- Node budget bersifat kumulatif karena checkpoint mempertahankan seluruh visited node; menaikkan `max_nodes` membuka ruang untuk node baru tanpa mengulang visited set.
- Identity mismatch, graph node yang tidak dikenal, schema checkpoint yang tidak didukung, atau checkpoint hilang saat planner meminta resume menyebabkan kegagalan tertutup, bukan fallback diam-diam.
- Workflow dispatch kini memiliki input `max_depth` dan `max_nodes`.

Batas dan risiko:
- Legacy artifact tanpa checkpoint diperlakukan sebagai completed depth 2 berdasarkan legacy fingerprint yang mengikat konfigurasi historis depth 2; depth extension dari artifact tersebut dijadwalkan fresh, bukan resume palsu.
- Checkpoint disimpan dalam candidate ZIP dan dapat dipulihkan oleh worker untuk kandidat yang planner tandai `resume_checkpoint`.
- Source revision berbeda masih ditolak oleh Global Analysis fingerprint gate. Resume yang diaktifkan saat ini ditujukan untuk depth/node-budget extension dengan Global Analysis dan semantic identity yang sama.
- Guard merger melindungi record yang sudah memiliki `completed_depth`. Record registry lama yang tidak memiliki field depth tidak dapat membuktikan kedalaman terdahulunya.
- Object/UI-only trace yang tidak menghasilkan BFS checkpoint tidak dapat dilanjutkan sebagai BFS; planner akan menjadwalkan retrace jika depth diminta lebih tinggi.
- Branch safety workflow yang sudah diaudit pada Tahap 0 belum diperbaiki di rangkaian perubahan ini. Jangan dispatch workflow fitur sampai hardcoded branch discovery/push ditangani.

Verifikasi:
- Test baru mencakup reverse dependency, source-file mapping, BFS depth-boundary resume, dan checkpoint identity mismatch.
- **Belum menjalankan pytest, static type check, YAML validation, atau GitHub Actions.** Perubahan workflow belum terbukti berjalan end-to-end.
- Container sesi ini tidak memiliki akses jaringan untuk clone repo; tidak ada klaim test runtime berhasil.

Status Tahap 3: **mekanisme BFS checkpoint, metadata artifact, planner depth-extension, worker restore, dan merger depth guard telah ditulis; verifikasi runtime dan branch-safety masih wajib sebelum workflow dapat dijalankan.**


### 17.1 Integrasi lintas-run tambahan dan koreksi setelah audit

- `972150c`: worker mengunduh reuse index dan ZIP hanya untuk kandidat shard yang memiliki `resume_checkpoint=true`.
- `3fa00aa` + `e177bc5`: workflow dispatch menerima `max_depth` dan `max_nodes`; planner mengeluarkan kedua run policy tersebut.
- `3cce74f` + `7f42e7a`: planner menjadwalkan depth extension dari run policy artifact; legacy artifact tanpa checkpoint memakai baseline depth 2 dan diproses fresh jika target lebih tinggi.
- `5cbfe34` + `cb2d67e`: worker memulihkan checkpoint dari ZIP, lalu memvalidasi schema, semantic identity, dan candidate start sebelum menyimpannya ke working directory.
- `bc7d7bf` + `441365e`: validated artifact index mengekspos completed depth, checkpoint schema/path, dan prior run policy.
- `56a6d6b` + `f23abab`: merger mempertahankan record yang sudah diketahui lebih dalam ketika artifact masuk lebih dangkal.
- Koreksi newline/sparse checkout dan metadata: `46a5243`, `69a77c0`, `71a94ec`, `9469a17`, `9a5f90d`, `32d3218`, `52a8bd3`, `716d347`.
- Test dependency dan resume diperbarui pada `4aed010`; belum dieksekusi.

**Catatan penting:** planner dan worker sekarang memiliki jalur kode untuk depth extension lintas-run pada Global Analysis + semantic fingerprint yang sama. Ini belum berarti seluruh Tahap 2 selesai: source-change impact belum dipakai untuk menerima artifact dari Global Analysis fingerprint yang berbeda. Tahap 2 masih membutuhkan dependency snapshot/diff dan planner gate. Workflow tetap tidak boleh dijalankan sampai branch-safety guard dan verifikasi runtime diselesaikan.


## 18. Branch isolation and automated checks

- `257c0d4` and `121cb90`: Candidate Inventory concurrency key is scoped to the dispatch ref; candidate artifact discovery now searches runs on the dispatch branch; aggregate publication rebases and pushes only to `GITHUB_REF_NAME`. Global Analysis and Extended Validation discovery intentionally remain pinned to `datascrip`, because those are the authoritative upstream producers for the Datascrip source snapshot.
- `ccb2d32`: added a focused GitHub Actions check workflow for Python compilation, workflow YAML parsing, and incremental tracing/fingerprint tests.
- `84590d3`: added a regression test that rejects hardcoded publication to `refs/heads/datascrip` and asserts discovery/publish use the dispatch branch.
- The workflow was not manually dispatched. The new CI run must be observed before treating the tests as passed.

## 19. Remaining Stage 2 limitation

Branch isolation and automated checks are now committed, but **selective reuse across changed Global Analysis fingerprints is not yet complete**. The reusable-manifest validator still requires exact Global Analysis and legacy analysis fingerprints. The dependency-impact helpers are not yet connected to artifact acceptance/planner decisions, and artifacts do not yet carry a verified per-candidate source/dependency snapshot suitable for cross-revision impact comparison. Therefore source changes still invalidate reuse conservatively; no cross-revision selective-reuse guarantee is made.


## 20. Follow-up hardening and verification (2026-12-09)

- `179d228`: corrected JavaScript regex escaping in branch-scoped artifact discovery. The expression now parses as `/^refs\/heads\//` and strips the Git ref prefix correctly.
- `6965084`: fixed the missing `compute_analysis_fingerprint` import in the fingerprint contract test.
- `2770d44`: completed the in-memory SQLite graph fixture with the `table_usage` table required by the tracing path.
- `3b79783`, `09292db`, `7562018`, `56233c1`: added deterministic candidate dependency snapshots to newly produced manifests, validates the snapshot schema/identity, and tests object/edge/source-label capture. Snapshots contain reached object nodes, CALL edges, and resolved source labels.
- Focused CI run `48116268020` passed after the regex, import, and graph-fixture corrections: Python compilation, YAML syntax, and 8 focused tests succeeded.
- A new focused CI run was triggered after adding dependency snapshots; its result must be checked before considering the snapshot additions validated.

## 21. Exact remaining limitation

Dependency snapshots are now persisted and validated, but the source-change impact decision is **not yet wired into artifact acceptance and the candidate planner**. The planner still requires exact Global Analysis/legacy analysis fingerprints, so source changes continue to invalidate reuse conservatively. The next implementation step is to diff the old and new source archive members, intersect changed source labels with each prior candidate snapshot, verify that the analyzer semantic fingerprint and dependency footprint remain compatible, and schedule only affected candidates. Until that gate is implemented and tested, do not claim selective source-change reuse.

- `e8b6a14`: the Hardened provenance gate now explicitly allows the two focused test modules and the focused CI workflow; these files do not alter Global Analysis semantics. A regression assertion checks this allowlist.
- The focused CI run `48116741488` passed after dependency snapshot persistence was added (compileall, YAML parsing, and 9 focused tests).

- Final focused CI run `48117008850` passed after adding regression assertions for the provenance allowlist. All steps completed successfully, including compileall, YAML parsing, and the focused pytest set.


## 22. Pemisahan analyzer semantics dari source-bound checkpoint

Perubahan terbaru:
- 2bfe0b6: menambahkan hash per anggota source ZIP dan diff label yang mendeteksi file ditambah, dihapus, atau dimodifikasi.
- dddeed3: menambahkan test diff archive dan evaluasi dampak snapshot; snapshot yang tidak lengkap gagal tertutup.
- d647390: memperketat normalisasi nama anggota ZIP dan menolak path ambigu/traversal.
- 72580d0 dan b258481: semantic fingerprint kandidat kini hanya mengikat kode/konfigurasi analyzer, bukan Global Analysis fingerprint. Kontrak semantic dinaikkan ke versi 2.
- 8a8b1db: planner menggunakan semantic fingerprint baru.
- 25d2522 dan ae84511: worker menulis kontrak semantic v2; pemeriksaan checkpoint tetap mengikuti identity yang dibuat oleh NAV tracer. Source revision masih dilindungi oleh exact Global Analysis fingerprint gate, jadi checkpoint tidak diterima lintas source revision.
- 95bf0ef: test memastikan semantic identity tidak bergantung pada depth/node policy dan helper trace identity membedakan Global Analysis identity.

Verifikasi:
- CI run 48117854863 sukses: compileall, YAML parsing, dan focused tests.
- CI run 48119542727 sukses pada HEAD ae8451165d338ba9a1731e0cfd564a0235f5d271: compileall, YAML parsing, dan focused tests.

Batas yang masih berlaku:
- Validator masih menolak manifest dengan Global Analysis fingerprint berbeda.
- Merger masih mensyaratkan Global Analysis fingerprint dan legacy analysis fingerprint exact-match.
- Source archive diff dan impact assessment baru tersedia sebagai primitive teruji; belum menjadi keputusan reusable-artifact acceptance.
- Dengan demikian selective reuse lintas source revision belum aktif. Perubahan source tetap menyebabkan invalidasi konservatif sampai proof kompatibilitas lintas-revisi diintegrasikan secara konsisten ke validator, planner, downloader, merger, registry, dan summary.


## 23. Integrasi selective reuse lintas source revision

Perubahan implementasi:
- Worker kini meneruskan CANDIDATE_MAX_DEPTH dan CANDIDATE_MAX_NODES ke argumen nav-intel. Sebelumnya metadata/log mencatat nilai dispatch, tetapi command tracer masih hardcoded ke depth 2 dan node budget 500.
- Candidate metadata dan manifest kini menyimpan source_commit_sha; semantic fingerprint contract pada manifest diselaraskan ke versi 2 seperti metadata dan validator.
- Validator membaca source archive pada commit lama dan commit Global Analysis aktif melalui Git, menghitung SHA-256 setiap anggota ZIP, lalu membangun proof per kandidat.
- Cross-revision reuse hanya diterima jika semantic fingerprint sama, source commit berbeda, himpunan nama anggota ZIP tetap sama, dependency snapshot lengkap, dan tidak ada source label kandidat yang berubah.
- Penambahan/penghapusan anggota ZIP, source commit yang tidak tersedia, semantic mismatch, snapshot hilang/tidak lengkap, atau perubahan pada source dependency menyebabkan artifact ditolak dan kandidat dijadwalkan ulang.
- Source label NAV berasal dari basename file, bukan selalu path anggota ZIP. Impact assessment sekarang membandingkan path dan basename secara case-insensitive untuk mencegah perubahan file lolos karena perbedaan representasi label.
- Planner menggunakan artifact yang lolos proof seperti reusable artifact biasa. Bila depth target lebih tinggi dan checkpoint valid tersedia, planner dapat menjadwalkan depth extension; kandidat yang terdampak atau tidak memiliki proof akan ditrace ulang.
- Merger memverifikasi kembali proof terhadap candidate ID, source commit lama/baru, Global Analysis fingerprint lama, semantic fingerprint, legacy analysis fingerprint, serta SHA-256 dependency snapshot. Registry hanya membawa record lintas revisi jika proof cocok dengan provenance record sebelumnya dan laporan masih tersedia.
- Perbaikan normalisasi path source ZIP memastikan separator Windows dinormalisasi satu backslash dengan benar.

Batas keamanan yang disengaja:
- Artifact sebelum penambahan source_commit_sha tidak dapat dipakai untuk reuse lintas revisi; artifact tersebut harus ditrace ulang sekali agar provenance baru tersimpan.
- Perubahan penambahan/penghapusan anggota ZIP belum dioptimalkan secara selektif. Semua kandidat yang menggunakan proof tersebut ditolak untuk kasus ini karena file baru dapat membuat referensi yang sebelumnya tidak ter-resolve menjadi ter-resolve.
- Tidak ada fallback yang menerima artifact lintas revisi hanya berdasarkan kemiripan fingerprint atau registry.

Verifikasi:
- CI 48120625875 sukses untuk perbaikan worker depth/node dispatch dan source provenance assertion.
- CI 48121464945, 48121552145, 48121720649, dan 48121747056 sukses untuk normalisasi ZIP, proof validator, pemeriksaan merger, basename source-label matching, compileall, YAML parsing, dan focused pytest.
- CI 48120586799 dan 48121306765 sempat gagal pada assertion test yang kemudian diperbaiki; kegagalan tersebut bukan hasil akhir. Run setelah koreksi pada HEAD 74e72d9e7ce76df8c9a93d36778a526016090c57 sukses.

Status:
- Selective source-change reuse kini terintegrasi di validator, planner (melalui validated artifact index), downloader (melalui daftar artifact tervalidasi), merger, dan registry.
- Summary tetap membaca registry/ZIP hasil agregasi yang sudah lolos gate merger; tidak ada jalur bypass di summary.
- Belum dilakukan dispatch workflow Hardened atau uji end-to-end terhadap dataset produksi. Jangan menganggap perilaku lintas-revisi produksi terbukti sebelum simulasi/workflow terkontrol dijalankan.



## 24. Dependency coverage gate untuk selective reuse

Audit lanjutan terhadap output tracer menemukan bahwa dependency snapshot harus membedakan source mapping yang lengkap dari CALL graph yang tidak sepenuhnya dapat ditelusuri. Snapshot schema 2 sekarang menyimpan coverage metadata:
- Semua procedure yang dicapai harus memiliki source status resolved dan source label.
- Trace tidak boleh truncated.
- unresolved_call_targets harus kosong.
- object_dispatch_targets harus kosong.
- Impact assessment menolak snapshot schema lama atau coverage yang tidak lengkap untuk cross-revision reuse. Snapshot schema 1 tetap dapat dipakai untuk reuse pada Global Analysis fingerprint yang sama.
- Proof mencantumkan scope static CALL graph. Dynamic dispatch, triggers, dan implicit calls tetap tidak diinferensikan oleh tracer; reuse tidak memperluas klaim evidence melampaui batas tersebut.

Verifikasi:
- CI run 48122596352 sukses setelah pembaruan fixture dan coverage gate: compileall, YAML parsing, dan seluruh focused tests.
- Kegagalan CI sementara pada run 48122464036, 48122483922, dan 48122547456 berasal dari fixture test lama yang belum memiliki metadata coverage schema 2; fixture diperbarui, lalu run 48122596352 sukses.

Status terbaru:
- Source-change reuse bersifat konservatif: kandidat dengan source resolution tidak lengkap, trace terpotong, unresolved CALL target, object dispatch, source member additions/deletions, atau dependency yang berubah akan ditrace ulang.
- Belum ada dispatch Hardened. End-to-end pada artifact produksi masih menjadi tahap verifikasi berikutnya.


## 25. Pemulihan BFS depth dan node budget

- Worker sekarang menulis completed_depth, checkpoint_schema_version, checkpoint_file, dan visited_node_count ke candidate manifest. Field tersebut sebelumnya dihitung/dibaca saat packaging tetapi tidak pernah dimasukkan ke manifest, sehingga planner tidak dapat mengenali checkpoint untuk resume.
- Planner memvalidasi checkpoint hanya jika schema/path, semantic fingerprint, completed depth, dan visited node count tersedia.
- Ekstensi dijadwalkan jika requested max-depth atau max_nodes lebih tinggi daripada run policy artifact sebelumnya.
- Checkpoint hanya dipulihkan jika node budget baru lebih besar daripada jumlah node yang sudah dikunjungi; jika tidak, worker tidak mengklaim resume yang tidak memiliki kapasitas node tambahan.
- Legacy artifact menggunakan baseline kebijakan historis depth 2 dan 500 nodes, tetapi tidak dianggap memiliki checkpoint; ekstensi dilakukan fresh trace.

Verifikasi:
- CI run 48122831368 sukses untuk assertion metadata checkpoint di worker.
- CI run 48122920701 dan 48123046398 sukses untuk planner policy extension.
- CI run 48123073228 menjalankan compileall, YAML validation, dan focused pytest untuk helper depth/node policy; run 48123073228 selesai sukses, termasuk seluruh focused pytest.


## 26. Filter reusable ZIP pada agregasi

- Planner kini mengeluarkan pending_candidate_ids sebagai output tambahan.
- Job aggregate meneruskan daftar tersebut ke download_reusable_zips.py.
- Aggregate hanya mengunduh ZIP reusable untuk kandidat yang tidak sedang ditrace ulang. Kandidat pending akan memakai ZIP baru dari worker.
- Worker tetap memakai SHARD_CANDIDATES untuk mengunduh hanya checkpoint ZIP kandidat yang ditandai resume_checkpoint.
- Ini mencegah merger menerima ZIP lama dan ZIP baru untuk candidate ID yang sama, sekaligus mengurangi download artifact yang tidak diperlukan.
- Jika pending list kosong, aggregate tetap mengunduh seluruh ZIP tervalidasi untuk jalur zero-work aggregation.

Verifikasi:
- CI run 48123888831 sukses untuk test seleksi ZIP reusable pada kandidat pending dan checkpoint-resume.
- CI run 48123860349, 48123812308, 48123782238, dan 48123752368 sukses untuk helper seleksi, filter downloader, workflow env, serta planner output.
- CI run 48123997951 memverifikasi perubahan akhir pada validator exact Global Analysis identity; hasil final masih perlu dipastikan.
