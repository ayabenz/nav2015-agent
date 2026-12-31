# Verifikasi P0–P3 — NAV2015 MCP (30 Desember 2026)

## Keputusan

**P0–P3 teknis: COMPLETED untuk perbaikan failure class yang diuji.** **Acceptance P1/AQ keseluruhan: PARTIAL / NOT ACCEPTED.** Tidak ada skor semantic accuracy atau independent untouched holdout baru yang dapat diklaim.

## P0 — Audit dan akar masalah

- Source: `src/nav_ai/analysis/dynamic_dispatch.py`.
- Failure class umum: pemanggilan `Execute`, `Print`, atau `SaveAs` pada variabel bertipe Codeunit/Page/XMLport dapat keliru dikenali sebagai native Report dispatch. Ini berpotensi menciptakan calon hubungan CALL yang tidak didukung original C/AL.
- Root cause: type/method compatibility diperiksa pada receiver builtin (`REPORT.EXECUTE`) tetapi belum pada receiver variabel bertipe object.
- Perbaikan: gunakan pemeriksaan kesesuaian method dan jenis object juga untuk receiver variabel bertipe object. Tetap pertahankan `CodeunitVar.Run`, `PageVar.RunModal` dan native `REPORT.EXECUTE`. Tidak ada hardcode question/object ID NAV bisnis.

## P1 — Integrasi penalaran umum

- Resolusi `VAR` menggunakan scope procedure aktif, type Record dan signature aktual.
- Indirect `CODEUNIT.RUN`, `REPORT.EXECUTE`, `OnRun`, candidate assignment ID dan source-attested `TableNo` Rec field tetap terhubung ke `trace_nav_recursive_call_graph(include_dynamic_calls=true)`.
- Potensi efek tidak dinaikkan menjadi fakta runtime. Target dinamis dari Record field yang membutuhkan data database tetap **Unknown**.
- Perbaikan P0 mengurangi kemungkinan false-positive native dynamic dispatch tanpa mengubah pemrosesan source/SQLite dan tanpa pertanyaan khusus.

## P2 — Tes terfokus

- Workflow manual [#52731401907](https://github.com/ayabenz/nav2015-agent/actions/runs/52731401907): **181 passed, 0 failed**, kode + regresi lintas CALL, `VAR`, CFG, Record/trigger, provenance, dan recursive MCP tool.
- Kasus baru: `Worker.Execute` pada variabel Codeunit dan `Screen.Print` pada variabel Page **bukan** dispatch native Report; `Worker.Run`, `Screen.RunModal`, `REPORT.EXECUTE` tetap dikenali.
- Ini adalah development/regression, **bukan untouched holdout**.

## P3 — Original NAV source dan Railway staging

- Image aplikasi publik bebas proprietary source/SQLite: `ghcr.io/ayabenz/nav2015-agent-mcp-public:onnx-0e4aec837633d97ae3bfb348414a7b463b8766f1`.
- OCI digest: `sha256:d48eeb3454abd91ad422eff3a636f7e915abe161ca34061c1cc098b22febf50e`; ukuran unpacked **640,931,387 byte**. Build manual [#52731651868](https://github.com/ayabenz/nav2015-agent/actions/runs/52731651868) **SUCCESS** dengan pemeriksaan tidak ada source/SQLite proprietari.
- Railway staging deployment `035d3a8a-b80a-473c-814b-a40b10067b92` **SUCCESS**, hanya image aplikasi berubah, tidak ada perubahan database/volume/bucket yang destruktif.
- Authenticated original NAV E2E [#52732338712](https://github.com/ayabenz/nav2015-agent/actions/runs/52732338712) **SUCCESS**.
- Perbandingan terhadap baseline E2E [#52723911859](https://github.com/ayabenz/nav2015-agent/actions/runs/52723911859): **sama** pada 39.788 source units, 80 semantic candidates, 11 source-bound CALL edges, 11 indirect dispatch candidates (11 tetap unresolved karena runtime), 1 TableNo Record field origin, Native SQLite `sealed_zip_lazy` dan SHA evidence `0a00920f4907941a436fda82dad634971ef09c2652d8bb2c71a5bc5fe4992bf3`, original-source hash verification, serta status semantic index `ready`. Tidak ada bukti berkurangnya evidence yang diuji. Penurunan potensi false-positive telah dibuktikan di regresi sintetik; belum ada angka presisi/recall komprehensif untuk original data.
- Coverage gaps tetap dilaporkan: `bounded_graph_edge_selection` dan `unresolved_source_call_edges`.

## Batas pekerjaan dan acceptance

- Production Railway deployment `bf7ee253-f3e4-4210-afe2-ffadd3f8dca7` pada branch `datascrip` **tidak diubah**. OAuth, private Bucket, original NAV source, immutable SHA dan Native SQLite **tidak diubah**. Tidak menjalankan Hardened rebuild ataupun full test suite.
- **Belum diterima:** end-to-end dynamic runtime target yang bergantung pada nilai database tidak bisa dipastikan dari static C/AL. Perlu sumber runtime berizin untuk menjawab nilainya. Transitive CALL/trigger path feasibility menyeluruh belum terbukti.
- **Belum dinilai:** untouched holdout semantic accuracy >=90%, causal correctness, completeness, unsupported-claim rate, dan performance threshold dengan independent gold. Jangan mengklaim Answer Quality meningkat dari CI hijau.
