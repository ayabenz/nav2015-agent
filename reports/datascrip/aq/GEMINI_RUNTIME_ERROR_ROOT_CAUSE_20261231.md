# Identifikasi dan perbaikan RuntimeError benchmark Gemini + MCP

**Tanggal:** 31 Desember 2026
**Branch:** `aq-universal-p0-p2-20261221`
**Status:** perbaikan klasifikasi/retry teruji; penyebab spesifik error historis tidak dapat dipastikan; evaluasi AQ secara keseluruhan masih PARTIAL / NOT ACCEPTED.

## Evidence baseline sebelum perbaikan

- Original candidate run [#52878591604](https://github.com/ayabenz/nav2015-agent/actions/runs/52878591604): 10/12 benar, **1 RuntimeError** (pertanyaan #11), satu jawaban source yang tidak lengkap (#9).
- Baseline lama [#52879098257](https://github.com/ayabenz/nav2015-agent/actions/runs/52879098257): 8/12 benar, **4 RuntimeError** (#9–12).
- Dalam artifact lama, exception disimpan sebagai `type(exc).__name__ == RuntimeError` saja, tanpa phase, status HTTP, retry attempts, maupun safe error reason. **Tidak mungkin membuktikan secara retrospektif** apakah sumber setiap exception adalah HTTP 429, HTTP 503, kegagalan koneksi, respons model kosong, atau MCP.
- Waktu kegagalan baseline lama konsisten dengan 2 jeda retry pendek; ini merupakan **indikasi** rate limit API, bukan konfirmasi.

## Root cause sistemik dan failure class

1. **Lossy error telemetry:** semua error dari provider, MCP dan model dipadatkan menjadi `RuntimeError` lalu diberi 0/6. Hal ini menyembunyikan penyebab infrastruktur dan mengaburkan perbandingan semantic answer correctness.
2. **Transient-error handling terlalu pendek:** Gemini API hanya mengulang 2 kali dengan 1.5 s dan 3 s, tidak menghormati header `Retry-After`, tidak membedakan HTTP 429/503 dan koneksi.
3. **Output model tidak selalu JSON valid:** ini berbeda dari kegagalan API; harus dilaporkan sebagai masalah format/answer, bukan provider `RuntimeError`.

## Perbaikan reusable

- `scripts/workflows/gemini_mcp_synthetic_smoke.py`: `GeminiTransportError` dengan `code`, `http_status`, `attempts`, dan `retryable` tanpa mengambil/menampilkan response body, secrets, atau source. Retry HTTP 429/500/502/503/504 dan timeout/URL error hingga 5 attempts dengan bounded backoff; hormati `Retry-After` numerik maksimal 45 detik, gunakan exponential bounded fallback untuk header yang tidak tersedia/invalid.
- `scripts/workflows/aq_independent_synthetic_answer_benchmark.py`: `BenchmarkStageError` membedakan `gemini_api`, `mcp_transport`, `model_response`, `model_tool_protocol` dan runner failure. Artifact menyimpan agregasi stage/code/status/attempts, tetapi **tidak pernah merekam token atau respons provider**. Error masih dihitung 0/6, tidak dikeluarkan dari penyebut skor.
- `tests/test_gemini_api_runtime_recovery.py`: regression simulasi 429 exhausted, 503 recovered, bad Retry-After, connectivity exhausted, stage-specific failure, dan invariant independent scoring; tidak menghubungi provider eksternal.

## Verifikasi aktual

- [Focused #52880252609](https://github.com/ayabenz/nav2015-agent/actions/runs/52880252609): **12/12 tests passed**, termasuk test provider sebelumnya dan strict synthetic gold scoring; 0 failures.
- [Real Gemini/MCP replay #52880419878](https://github.com/ayabenz/nav2015-agent/actions/runs/52880419878): **SUCCESS**; 10/12 pertanyaan benar lengkap, 60/72 fakta tepat (83,33%); **0 RuntimeError, 0 provider failure, 0 MCP transport failure**. Dua jawaban (#3/#4) tidak parseable sebagai JSON valid, **bukan RuntimeError**. Artifact [18295640222](https://github.com/ayabenz/nav2015-agent/actions/runs/52880419878/artifacts/18295640222).
- Semua 12 pertanyaan tersebut sudah termasuk regression terkontaminasi, **bukan untouched holdout**. Hasil satu replay **tidak membuktikan rate limit tidak akan pernah muncul lagi**, dan skor sintetik tidak membuktikan peningkatan semantik NAV Datascrip asli.

## Sisa pekerjaan

- Model output #3/#4: instrumentasikan finish reason dan format error secara source-free, lalu perbaiki handling output JSON secara generik bila dapat direproduksi. Jangan hardcode pertanyaan #3/#4.
- Terapkan pembatasan laju request jika konfigurasi kuota Gemini nyata menunjukkan perlu. Retry tidak dapat menambah quota layanan; persistent 429 harus dilaporkan sebagai provider infrastructure blocker.
- Lakukan beberapa A/B runs pada snapshot yang sama untuk memisahkan transport reliability dari semantic answer accuracy dengan question gold independen; pertanyaan Datascrip baru masih NOT MEASURED.

**Tidak ada perubahan Railway, image GHCR atau branch `datascrip`.**
