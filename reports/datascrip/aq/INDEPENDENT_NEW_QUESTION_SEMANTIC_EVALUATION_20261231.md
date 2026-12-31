# Evaluasi Jawaban Pertanyaan Baru — Gold Independen & Baseline MCP

**Tanggal:** 31 Desember 2026  
**Branch uji:** `aq-universal-p0-p2-20261221`  
**Status:** Evaluasi sintetis terukur / **AQ PARTIAL — NOT ACCEPTED**

## Kontrak pengujian

- Membuat **12 pertanyaan baru** yang belum termasuk regresi dan baru digunakan pada uji ini; source **C/AL sintetis** pada enam label domain: Sales, Purchase, Inventory, Finance, Transfer, dan Warehouse.
- Tiap pertanyaan memiliki dua Codeunit dengan hubungan caller/callee; fakta yang harus dijawab meliputi asal nilai parameter, guard pemanggilan, jenis parameter `VAR`, guard `ERROR`, assignment callee, serta ketidakmampuan source membuktikan runtime. **Enam kewajiban fakta per pertanyaan**.
- Gold dibuat secara deterministik dari fixture dan **SHA-256 disegel sebelum kandidat dipanggil**. Kandidat Gemini menerima pertanyaan dan source melalui **MCP stdio nyata**, tidak menerima gold.
- Pemeriksa berupa pencocokan fakta **deterministik**, bukan Gemini menilai dirinya sendiri; sebuah pertanyaan baru dianggap benar sepenuhnya jika 6/6 fakta cocok. Kegagalan API/tool dihitung 0/6, tidak dihapus dari penyebut.
- Tidak mengirim source asli Datascrip atau SQLite privat kepada Gemini. Semua source yang dilihat Gemini berasal dari fixture sintetis.
- **Tidak ada reviewer manusia independen** yang memeriksa gold; ini pengujian source-sealed synthetic oracle, **bukan untouched holdout Datascrip dan bukan evaluasi end-to-end pertanyaan bisnis tanpa object ID**.
- Identitas gold SHA-256 pada dua run: `70aa45abbce2551f73adf8f97ac0bdd99e6cfa3730162239f6bb5981f9d8ab63`. Kode scorer dan urutan pertanyaan sama. Model `gemini-3.5-flash-lite` dengan temperature 0, tapi API eksternal dijalankan pada waktu berbeda sehingga respons dan error transport tidak identik.

## Hasil kandidat MCP terbaru

- [GitHub Actions #52878591604](https://github.com/ayabenz/nav2015-agent/actions/runs/52878591604) — **SUCCESS** (workflow selesai). Tes kelayakan gold/oracle **10 passed**.
- [Artifact numerik tiap pertanyaan](https://github.com/ayabenz/nav2015-agent/actions/runs/52878591604/artifacts/18293567788).
- **10/12 pertanyaan benar lengkap = 83,33%.**
- **63/72 fakta tepat = 87,50%.**
- Caller dan callee sama-sama berhasil diperiksa pada 10/12 pertanyaan.
- `aq-new-09` Inventory: **3/6** benar; nilai asal dan guard caller tepat, tetapi parameter `VAR`, guard error, dan assignment callee gagal; callee tidak selesai diperiksa.
- `aq-new-11` Transfer: **0/6** karena `RuntimeError` dalam pengujian; rincian sub-jenis error tidak dikumpulkan oleh receipt, jadi tidak boleh dinyatakan sebagai kesalahan penalaran source.

## Baseline MCP lama pada gold yang identik

- Kode MCP dipatok ke commit immutable `9fbb45f496c519745dfe8b221c3444cfaae250db`; runner, model, pertanyaan, source, gold dan penilai dibuat sama semampunya.
- [GitHub Actions #52879098257](https://github.com/ayabenz/nav2015-agent/actions/runs/52879098257) — **SUCCESS**. Gold contract **3 passed**.
- [Artifact baseline](https://github.com/ayabenz/nav2015-agent/actions/runs/52879098257/artifacts/18293668494).
- **8/12 pertanyaan benar lengkap = 66,67%.**
- **48/72 fakta tepat = 66,67%.**
- Caller dan callee sama-sama berhasil diperiksa 8/12 kali.
- `aq-new-09`, `aq-new-10`, `aq-new-11`, `aq-new-12` mendapat `RuntimeError` dan dinilai 0/6.

## Perbandingan yang boleh/tidak boleh disimpulkan

| Metrik | Baseline | Terbaru | Selisih |
|---|---:|---:|---:|
| Pertanyaan penuh | 8/12 = 66,67% | 10/12 = 83,33% | +16,67 poin persentase teramati |
| Fakta individu | 48/72 = 66,67% | 63/72 = 87,50% | +20,83 poin persentase teramati |
| Error pengujian | 4 | 1 | -3 dalam dua run |
| Caller dan callee diperiksa | 8 | 10 | +2 dalam dua run |

**Kausalitas peningkatan belum terbukti.** Delapan pertanyaan yang selesai tanpa error pada **kedua** run memperoleh 6/6 pada kedua model, sehingga tidak ada peningkatan semantik terukur pada delapan pasangan tersebut. Skor agregat membaik terutama karena baseline mengalami tiga error tambahan. Karena error itu tidak mempunyai diagnosis penyebab terperinci, jangan menyatakan peningkatan P0–P6 dari selisih agregat.

**Tidak ada bukti penurunan terhadap delapan kasus yang dapat dibandingkan berpasangan**, tetapi ukuran sampelnya kecil dan pertanyaan tetap memiliki object/procedure eksplisit.

## Risiko dan pekerjaan yang belum selesai

1. Uji baru yang tidak mencantumkan object/procedure, melibatkan ambiguity, source tanpa evidence, multi-level CALL/VAR, trigger, CASE/loop, dan efek negatif.
2. Pisahkan kesalahan transport (HTTP 429/503/timeout dan internal tool error) dengan kesalahan pemahaman/penalaran. Simpan error class terstruktur tanpa token, source, atau string privat.
3. Gunakan pertanyaan NAV Datascrip asli dengan **expected answers dan source review independen**, tetapi tanpa mengekspor source privat ke layanan AI luar. Membutuhkan kandidat model yang dapat berjalan di lingkungan privat/trusted atau otorisasi eksplisit pemrosesan eksternal.
4. Jalankan repeated A/B dengan seed/rate limit/budget yang terkontrol; hanya pasangkan hasil yang berhasil pada dua sisi untuk membandingkan penalaran, serta laporkan reliability terpisah.
5. Uji benar-benar untouched holdout yang tidak pernah dipakai perbaikan; 12 pertanyaan sekarang berubah menjadi regression setelah hasilnya dianalisis.

**Acceptance gate AQ tetap PARTIAL / NOT ACCEPTED.** Staging tidak diubah dalam pengujian ini.
