# Perbaikan JSON tidak valid — Gemini + MCP NAV2015

**Tanggal:** 31 Desember 2026
**Branch:** `aq-universal-p0-p2-20261221`
**Status:** JSON_FORMAT_FIX FOCUSED + REAL_MODEL VERIFIED; Answer Quality **PARTIAL / NOT ACCEPTED**.

## Akar masalah umum

Benchmark sebelumnya meminta JSON dengan instruksi teks biasa, tetapi respons akhir Gemini tidak terikat ke kontrak tipe/struktur. Ketika respons berupa teks bebas, Markdown bercampur atau objek JSON parsial, fungsi `parse_answer` mengembalikan `{}` lalu seluruh enam fakta langsung dianggap salah (0/6). Ini **kegagalan format** dan harus dibedakan dari kesalahan faktual source, error transport, serta kekurangan evidence. Sebelumnya terdapat dua jawaban `parseable=false` pada run [#52880419878](https://github.com/ayabenz/nav2015-agent/actions/runs/52880419878); konten lengkap respons yang gagal memang tidak disimpan karena batas keamanan, jadi penyebab sintaks individual masing-masing tidak dapat direkonstruksi.

## Perbaikan reusable, bukan mapping pertanyaan

- `scripts/workflows/aq_independent_synthetic_answer_benchmark.py` mendeklarasikan fungsi hasil akhir `submit_source_backed_answer` dengan enam properti dan tipe eksplisit: empat string dan dua boolean. Fungsi ini **bukan tool MCP yang perlu mengeksekusi operasi**, melainkan envelope hasil model. Model tetap bebas memilih tools MCP untuk investigasi, lalu menyelesaikan jawaban dengan structured function call.
- `parse_structured_answer` menolak field hilang, field asing, string kosong, tipe yang salah, dan tidak memberi default pada fakta yang tidak terbukti. Evidence source tetap harus diuji dengan independent oracle sebelum dinyatakan benar.
- Jika model mengeluarkan teks akhir tidak valid, ada **maksimal satu** kesempatan recovery format melalui fungsi terminal saja (Gemini tool calling ANY + allowed name), tanpa memberi gold atau membuat source baru; kegagalan recovery tetap dihitung salah.
- `scripts/workflows/gemini_mcp_synthetic_smoke.py` mendukung opsi `tool_config` pada request Gemini tanpa mengubah jalur default yang digunakan tool MCP lain.
- Receipt audit mencatat `answer_format`, apakah `format_recovery_attempted`, dan `model_finish_reasons`, tetapi tidak menyimpan teks mentah NAV Datascrip maupun kunci API.
- Perubahan tidak menyentuh NAV source resolver, SQLite, CFG, CALL graph, global cache, database NAV, atau aturan gold.

## Verifikasi

- [Focused CI #52881611204](https://github.com/ayabenz/nav2015-agent/actions/runs/52881611204): **18 tests passed** pada kontrak structured result, schema typed, fail closed, recovery sekali, tidak mencampur CALL tool dan final answer, original independent gold serta Gemini retry sebelumnya.
- [Real Gemini MCP #52881806307](https://github.com/ayabenz/nav2015-agent/actions/runs/52881806307): **SUCCESS**, pertanyaan regresi sintetis yang sama sebanyak **12**, tanpa data privat Datascrip dikirim.
- [Artifact per-pertanyaan](https://github.com/ayabenz/nav2015-agent/actions/runs/52881806307/artifacts/18295976086): 12 dari 12 receipt `answer_format=structured_function_call`, **0 invalid JSON**, 0 format recovery invoked, 0 transport runtime error. **69/72 fakta tepat = 95,83%**. **10/12 pertanyaan benar sempurna = 83,33%**. 11/12 investigasi mencapai kedua procedure.
- Pembanding pada [#52880419878](https://github.com/ayabenz/nav2015-agent/actions/runs/52880419878): dua `parseable=false`; 60/72 fakta benar, 10/12 jawaban benar utuh. Sebuah run model eksternal memiliki variasi nondeterministik, sehingga selisih fact accuracy **belum menjadi bukti causal generalization gain**.
- Kesalahan **semantik**, bukan format, masih tersisa pada #4 (guard ERROR dan callee assignment salah) serta #5 (callee assignment salah). Kedua kasus tersebut sudah termasuk regression yang diketahui; tidak layak dihitung sebagai untouched holdout berikutnya.

## Penerimaan dan batasan

**JSON contract di benchmark:** VERIFIED pada 12/12 studi ulang. **NAV2015 universal Answer Quality:** tetap PARTIAL / NOT ACCEPTED karena untouched Datascrip source-backed questions, independently reviewed gold dan A/B semantik belum memenuhi acceptance. Tidak ada Railway staging/public image rebuild/deployment maupun perubahan production, private GHCR, OAuth atau branch `datascrip`.
