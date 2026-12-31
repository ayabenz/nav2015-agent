## 2026-12-31 — Keputusan baseline sumber (terverifikasi)

Pengguna menetapkan baseline HARUS `datascrip.zip` CURRENT yang sudah
di-split per object. Baseline immutable saat branch dibuat:
`9eadb760223298fd619a389d4ef7b165328026da` (HEAD `datascrip`).
Dilarang membaca ulang ZIP dari commit sebelum baseline, termasuk export
lama `AllObjects.txt`. `original.zip` hanya opsi jika baseline utama
tidak tersedia atau tidak layak, tidak digunakan sekarang.

Implementasi `index_history(... baseline_commit=...)` membaca baseline
tersebut dan commit yang mengubah ZIP setelahnya. Workflow manual dipicu
melalui `.github/manual-triggers/nav-zip-history.trigger`.

**[Run #52958709028](https://github.com/ayabenz/nav2015-agent/actions/runs/52958709028):
SUCCESS**: 11 focused tests lulus, ref sumber valid, baseline ZIP berhasil
diindeks, 1 snapshot terindeks, SQLite integrity check lulus.
Semantic impact masih false (structural-only); incremental updates setelah
baseline, private storage, tool MCP, dan staging runtime belum dibuktikan.
Status P0–P21: **PARTIAL / NOT ACCEPTED**.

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
