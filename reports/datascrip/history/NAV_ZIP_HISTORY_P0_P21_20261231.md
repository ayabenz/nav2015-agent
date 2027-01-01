## 2027-01-01 — Incremental history resume + zero duplicate SQLite when ZIP unchanged

Root cause umum: staging workflow dahulu membangun ulang SQLite setiap run,
walau `datascrip.zip` tidak berubah. SQLite berubah byte-level akibat inisialisasi
database; content-hash filename berbeda sehingga upload ulang besar dan
cleanup berulang. Tidak ada ZIP baru dari pengguna.

Implementasi pada branch `feature/nav-source-history-20261231`:

- Restore checkpoint SQLite privat *sebelum* `index_history()`; jika belum
  ada checkpoint, inisialisasi baseline seperti biasa.
- `index_history()` memvalidasi exact Git ZIP commit/blob lineage dan
  menolak checkpoint yang ahead/stale terhadap ref. Bila semua source
  ZIP snapshots sudah terindeks pada schema 2 dan FTS/source integrity cocok,
  jalur **read-only**: tidak membuka SQLite untuk schema write sama sekali.
- `private_store.publish()` mengenali immutable generation dengan SHA,
  size, source commit dan private manifest identik, memverifikasi remote
  bytes, lalu **tidak mengunggah ulang** file SQLite.
- Current source commit untuk publikasi dihitung dari snapshot terakhir
  yang benar-benar mengubah ZIP, bukan commit `datascrip` HEAD yang boleh
  berisi perubahan non-ZIP.
- Regression tambahan: re-run SHA SQLite identik, perubahan non-ZIP bukan
  snapshot baru, checkpoint ahead ditolak, remote corrupt ditolak, no
  duplicate upload. **Tidak memanggil Gemini/Vertex AI berbayar.**

[First staging #53093551566](https://github.com/ayabenz/nav2015-agent/actions/runs/53093551566)
SUCCESS 28+18+4 focused tests, source/MCP/S3 integrity, tetapi
`storage_reused=false` karena SQLite masih berubah dari init path; satu
generation baru dipublikasikan dan replika lama dibersihkan. Temuan ini
menjadi dasar perbaikan read-only secara umum, bukan special case snapshot.

[Final staging #53093726323](https://github.com/ayabenz/nav2015-agent/actions/runs/53093726323)
**SUCCESS 28+18+4 focused tests; 4 MCP stdio tools, private S3 install**.
Log publikasi: `storage_reused=true`; tidak ada upload ulang SQLite ketika
source tidak berubah. Retention `delete_keys=[]`,
`reclaim_bytes=0`, `total_bytes=390512640` (dua generation dipertahankan).
Tidak ada pertumbuhan bucket historical SQLite pada run final.

**Scope**: current source still 4.696 objects / 1 baseline; tidak ada
source ZIP terbaru, sehingga multi-snapshot real delta belum diterima.
P12/P13 full Native/current evidence, Railway HTTP deployment dan
independent real-source semantic QA tetap **PARTIAL / NOT ACCEPTED**.
Production dan branch `datascrip` tidak diubah.

---

## 2026-12-31 — Optimasi kapasitas SQLite History pada Railway staging

**Selesai dan diuji khusus staging**, belum delta-only. Akar pemborosan:
`private_store.publish()` selalu menambahkan file SQLite immutable lengkap
tanpa mekanisme menghapus replika recovery lama. Source historis tetap berada
dalam SQLite terbaru melalui tabel snapshot, source hashes dan mapping object.

Perbaikan: `plan_generation_retention()` (dry-run) dan `prune_generations()`
dengan retensi dasar dua generation, perlindungan manifest `active.json`
dan `checkpoint.json` beserta `previous_database_key`, listing berpaginasi,
fail-closed ketika ref tidak ada/berubah, opt-in `NAV_HISTORY_PRUNE_ENABLED=1`,
dan pembatasan namespace `history/staging`. Verifikasi SQLite juga
menolak snapshot dengan mapping/object source yang hilang.

[Workflow staging #52987034820](https://github.com/ayabenz/nav2015-agent/actions/runs/52987034820)
SUCCESS: focused tests, SHA/readback, empat tool MCP stdio dan dry-run;
potensi pembersihan 558.112.768 byte.
[Workflow cleanup #52987419765](https://github.com/ayabenz/nav2015-agent/actions/runs/52987419765)
**SUCCESS**: seluruh pengujian/integrasi source MCP dan S3, lalu menghapus
**3 SQLite generation tak terpakai (753.369.088 byte / 718,5 MiB)**.
Dari 1.143.881.728 byte ke **390.512.640 byte** di namespace history staging.
Setelah cleanup, dry-run menghasilkan `delete_keys=[]` dengan dua generation
yang masih dirujuk/ditahan; primary `history/`, current NAV evidence dan
production tidak disentuh. ZIP tidak diunggah ke bucket history oleh pipeline ini.

[Focused safety probe #52987759945](https://github.com/ayabenz/nav2015-agent/actions/runs/52987759945) **SUCCESS**: 16 relevant storage tests including namespace isolation and damaged-history rejection, Railway bucket read-only probe success. Latest patch tidak mengubah source NAV atau history manifests.

Ini **bounded full-generation retention**, **belum content-addressed delta-only
publishing**: upload satu SQLite lengkap saat update masih terjadi, tetapi
replika lama yang tidak dirujuk tidak lagi bertumbuh tanpa batas di namespace
staging. Belum terverifikasi pada update ZIP asli pasca-baseline atau deployed
Railway MCP HTTP. Full acceptance P0–P21 tetap **PARTIAL / NOT ACCEPTED**.

---

# NAV Source History P0–P21 — checkpoint terverifikasi 31 Desember 2026

**Status keseluruhan: PARTIAL / NOT ACCEPTED.** Technical source-history staging
telah teruji; full daily push → pembaruan SELURUH current evidence →
authenticated Railway staging runtime → akurasi jawaban independen belum
memenuhi acceptance. Source branch `datascrip`, production, OAuth, dan
original evidence tidak dimodifikasi.

## Baseline dan hasil E2E aktual

- Branch kerja: `feature/nav-source-history-20261231`.
- Baseline immutable (snapshot pertama, bukan 4.696 object baru):
  `9eadb760223298fd619a389d4ef7b165328026da`.
- Original current split-per-object ZIP: **4.696 NAV object**; **1 snapshot**
  pada baseline. Tidak membaca source dari commit sebelum baseline.
- [GitHub staging #52964702399](https://github.com/ayabenz/nav2015-agent/actions/runs/52964702399)
  SUCCESS: 26 indexed-source regression, 10 storage tests, 4 runtime tests;
  S3 private `history/staging` write+readback, SHA/SQLite verified; **4
  history tools dipanggil melalui MCP stdio** terhadap database yang dipulihkan.
- Database awal 363.798.528 byte; optimized contentless FTS mengurangi ukuran
  menjadi **194.314.240 byte (−46,6%)**.
- [Optimized staging #52965258273](https://github.com/ayabenz/nav2015-agent/actions/runs/52965258273)
  SUCCESS: 4.696 object, 1 snapshot, private S3 upload/readback, SQLite
  integrity and four real MCP stdio tools. Tidak ada current MCP deployment.

## P0–P21 status terperinci

| Tahap | Status | Evidence dan pembatasan |
|---|---|---|
| P0 audit baseline | VERIFIED scoped | Original ZIP split object terindeks 4.696, SHA dan commit pin. |
| P1 automatic push trigger | IMPLEMENTED / UNACTIVATED | Definisi workflow di feature branch; belum diterapkan di `datascrip`. |
| P2 commit recovery | PARTIAL | First-parent blob transitions, S3 checkpoint dan idempotent replay ada; belum diuji beberapa ZIP nyata pasca-baseline. |
| P3 ZIP source validation | VERIFIED scoped | Reject non-split/duplicate/corrupt, SHA identity, original source scanner. |
| P4 historical object versions | VERIFIED scoped | Snapshot/object fingerprints, deleted source retained, original SHA. |
| P5 modification timeline | VERIFIED scoped | NAV Date/Time/Modified/Version List dan Git metadata dibedakan. |
| P6 semantic diff | PARTIAL | C/AL token changes vs formatting/comments; bukan semantic runtime correctness. |
| P7 historical CFG | PARTIAL | Source-backed bounded CFG per changed procedure; unknown feasible path. |
| P8 historical data flow | PARTIAL | Reuse bounded assignment flow; no full transitive runtime proof. |
| P9 historical CALL graph | PARTIAL | Static calls and optional old/new graph closure; dynamic resolution incomplete. |
| P10 change impact | PARTIAL | Conservative old+new reverse dependency graph; missing graph = full invalidation. |
| P11 historical retrieval | PARTIAL | Original source FTS5 + metadata search; multilingual semantic embeddings absent. |
| P12 incremental Hardened | OPEN | Belum re-integrasi Native SQLite/semantic source generation per new ZIP. |
| P13 current evidence update | OPEN | Existing pipeline terpisah belum di-attest menjadi satu current generation. |
| P14 historical SQLite | VERIFIED scoped | Immutable source hashes, contentless FTS, migration and SQLite integrity. |
| P15 private publication | VERIFIED staging | S3 generation under `history/staging`, SHA readback, no source published publicly. |
| P16 MCP runtime refresh | PARTIAL | Optional source-SHA matched installer + rollback; belum deployment Railway. |
| P17 history MCP tools | VERIFIED local staging | Empat real MCP stdio tools dipanggil pada restored private DB. |
| P18 recovery and rollback | PARTIAL | Corrupted download, source mismatch, CAS ancestry tested; post-baseline live failures untested. |
| P19 change report | IMPLEMENTED / PARTIAL | Source-backed object and procedure report, no independently verified business effects. |
| P20 independent answer quality | OPEN | Belum ada untouched real-NAV historical question cohort dan expected answers independen. |
| P21 E2E acceptance | PARTIAL | Git source → private S3 → MCP stdio success; active Railway, production, runtime QA not verified. |

## Keputusan keamanan dan data

Repository public, source/SQLite proprietary. Jangan upload history SQLite
sebagai GitHub public artifact atau ke GHCR public. Namespace staging
`history/staging` terpisah dari `history/active.json` dan current source
`nav2015/active.json`. Primary publication diberi gate
`NAV_HISTORY_REQUIRE_CURRENT_SOURCE=1`: historical ZIP SHA harus sama dengan
current evidence aktif sebelum pointer history dipublikasikan. Production tetap
manual/disabled. Jangan menganggap static CALL edge atau git timestamp sebagai
eksekusi NAV maupun tanggal deployment NAV.

## Pekerjaan masih harus diselesaikan

1. Generalized semantic and dependency impact lintas versi terhadap original
   NAV source; bukan daftar object atau jawaban hardcoded.
2. Private evidence pipeline untuk current NAV source, source semantic vectors,
   Native SQLite, depgraph dan history harus satu source generation dan
   diuji sebelum current MCP activation.
3. Uji real push dari ZIP **baru setelah baseline**: no skipped commits,
   actual changed procedure/field/source, fail-retry and checkpoint restore.
4. Railway staging image baru dan authenticated MCP HTTP E2E dengan source
   SHA attestation + rollback, tanpa mengubah production.
5. Independent untouched NAV history questions beserta expected answers source
   verified, semantic/causal accuracy, unsupported claims, abstention and
   performance; threshold ditetapkan sebelum observasi.
6. Setelah semua acceptance terpenuhi, definisi trigger push dapat dipromosikan
   ke `datascrip` hanya dengan otorisasi branch eksplisit.

---

# NAV ZIP History — status dan acceptance 2026-12-31

## Scope

Input tunggal adalah Git commit yang memuat `data/input/datascrip/datascrip.zip`.
Export, pembuatan ZIP, dan push dari PC lokal di luar scope. Branch sumber
`datascrip` tidak boleh dimodifikasi sebagai efek pekerjaan pengembangan.

## Hasil pada branch feature/nav-source-history-20261231

- Implementasi awal indeks historis `src/nav_history/zip_history.py`.
- Query struktural `src/nav_history/query_history.py`.
- Regression tests terfokus `tests/test_nav_zip_history.py`.
- Workflow staging `.github/workflows/nav-zip-history.yml`.
- Source ZIP dibaca dari Git object; object type/ID dan metadata Date, Time,
  Modified, Version List dicatat bersama provenance commit.
- SHA-256 source terpisah dari hash source tanpa metadata.
- Added, removed, changed dan metadata-only dicatat secara konservatif.
- ZIP member dibaca in-memory tanpa filesystem extraction.
- ZIP invalid, object duplicate dan historical LFS pointer yang belum
  terselesaikan ditolak; checkpoint tidak dipromosikan.
- Tidak ada klaim bahwa perubahan struktural sama dengan dampak runtime.

## Penting: batasan aktivasi workflow

File workflow yang baru berada di branch pengembangan. Push ke `datascrip`
TIDAK otomatis menjalankan workflow hanya karena definisinya ada di branch lain.
Untuk trigger push `datascrip`, perlu deployment definisi workflow yang sesuai
pada ref yang dievaluasi GitHub untuk event tersebut, setelah quality gates.
Tidak ada perubahan branch `datascrip` pada tahap ini.

## Kendala desain dan pekerjaan tersisa

1. P0 audit ZIP Git lengkap: belum ada hasil faktual jumlah snapshot, kapasitas,
   validitas historis dan LFS; tool GitHub belum menjalankan audit repo nyata.
2. P1 trigger otomatis: workflow staged, belum diaktifkan/diuji pada datascrip.
3. P2 recovery antar-workflow: belum ada durable private checkpoint;
   proses saat ini replay semua snapshot tiap run.
4. P3-5 parsing NAV dan metadata: implementasi awal, belum divalidasi pada
   variasi source nyata atau object dengan banyak export formats.
5. P6 semantic diff: saat ini HANYA structural hints, bukan semantic proof.
6. P7-10: historical CFG, data flow, CALL graph, impact BELUM diimplementasi.
7. P11: temporal hybrid semantic index BELUM diimplementasi.
8. P12-14: integrasi incremental hardened/current evidence dan history
   manifest privat BELUM diimplementasi.
9. P15-16: bucket publishing serta runtime MCP refresh BELUM diimplementasi.
10. P17: MCP exposed history tools BELUM diimplementasi; query CLI tersedia.
11. P18: durable recovery, snapshot deletion dan multi-branch topology belum
    menyeluruh.
12. P19: report structural JSON awal tersedia, bukan business change report.
13. P20: independent NAV semantic correctness BELUM diuji.
14. P21: actual push-to-MCP staging E2E BELUM diuji.

## Verifikasi

Belum ada GitHub Actions run maupun live NAV ZIP processing yang terverifikasi
pada branch ini. Test script sudah dibuat tetapi tidak boleh dinyatakan lulus.
Status keseluruhan: PARTIAL / NOT ACCEPTED.

## Risiko keamanan

ZIP dan source NAV milik perusahaan harus tetap privat. SQLite hasil indexing
dapat memuat nama object/procedure dan metadata sensitif; jangan publish ke
public image atau artifact yang dapat diakses publik. Promotion evidence hanya
boleh setelah bucket privat, verifikasi hash, authenticated staging E2E dan
rollback generation terbukti bekerja.

## Acceptance wajib sebelum deployment

- Audit original Git ZIP + seluruh LFS history yang relevan.
- Indexed source, object count, Date/Time, metadata sama dengan original.
- No skipped commits, atomic private checkpoints and retry.
- Version-aware source, symbols, CFG/call/dataflow, verified change impact.
- Query MCP yang benar source-backed dan nonregression pada existing MCP.
- Untouched new questions, independent expected answers, security tests.
- Trigger aktif dan authenticated staging refresh yang terbukti; production
  deployment tetap manual sampai diotorisasi.
