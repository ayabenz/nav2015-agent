# AQ P1 — cohort baru, belum dinilai independen

**Status: QUESTION-ONLY / NOT ACCEPTED.**

- Engine source freeze: `e00282ec6264a6b2ce82a475251ad9962b840166`, image aplikasi GHCR Public `onnx-e00282ec6264a6b2ce82a475251ad9962b840166`.
- Pertanyaan saja (20, 8 domain), dikomit lebih dahulu pada `8bec0b6d5296302690ecdade2716e431543e916c`. Belum ada gold source, observed answers, reviews, atau nilai akurasi.
- **Jangan** jalankan sebagai acceptance sebelum independent gold diperiksa terhadap original NAV C/AL dan disegel pada commit immutable yang mendahului output model.
- Dua pertanyaan dirancang meminta data operasional saat ini, bukan statis, tetapi status answerable/unanswerable **harus diputuskan evaluator independen** dan tidak boleh ditetapkan otomatis dari desain pertanyaan.
- Railways's independent Claude Sonnet evaluator sebelumnya tersedia melalui automations terpisah, tetapi run baru generator [6677dfe9-183c-400a-ae37-d94f955ef30a] gagal dengan `Agent usage limit reached`. Jangan mengulangi run berbayar tanpa kapasitas yang terverifikasi.
- Setelah gold source tertutup, jalankan model investigation secara blind terhadap source generation yang sama dan simpan exact answer bytes + tool trace + latency. Lalu minta reviewer lain menilai langsung dari original source dan segel review bytes.
- Scoring wajib melalui `scripts/workflows/run_aq_holdout_evaluation.py` dan gate `src/nav_ai/aq_holdout_gate.py`. Minimum 20 kasus, 8 domain, 2 unanswerable, semantic >=90%, causal/completeness, 0 unsupported critical claims, predeclared p95 performance.
- Jangan gunakan pertanyaan ini untuk memperbaiki engine sampai first blind evaluation disegel. Setelah dievaluasi, perlakukan sebagai **spent regression**, bukan untouched ulang.
