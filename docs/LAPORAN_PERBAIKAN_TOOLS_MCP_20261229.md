# Laporan Perbaikan Tools MCP NAV2015 — 29 Desember 2026

**Lingkup:** hanya branch `aq-universal-p0-p2-20261221` dan deployment Railway **staging**. Branch `datascrip`, production, OAuth, dan Hardened tidak diubah. Seluruh workflow dijalankan melalui pemicu manual.

## Ringkasan hasil lima pekerjaan

| No. | Pekerjaan | Hasil dan batas pembuktiannya |
|---|---|---|
| 1 | Samakan format respons dan pesan error | **Terverifikasi pada MCP staging.** Semua 25 tools publik melewati pembungkus hasil yang telah ada di server. Ada `tool_outcome.state` (`success`, `partial`, `error`), `cause` (penyebab), `next_action` (solusi), kode error, serta `business_answer_verified=false`. Error yang sudah terstruktur dipertahankan dan diperkaya dengan `error.cause` dan `error.remediation`. Format bukti source lama tetap dipertahankan. |
| 2 | Jalankan pengujian terfokus | **Lulus:** 277 tes pada [workflow 52560111430](https://github.com/ayabenz/nav2015-agent/actions/runs/52560111430), SHA `2e6506ba322a517518f98a01a1d238c0ef7d69c8`. Uji HTTP autentikasi terhadap commit lebih baru `7a0e482617339b9b5303a7eb658e3515ef493698` **lulus** pada [workflow 52561072900](https://github.com/ayabenz/nav2015-agent/actions/runs/52561072900). |
| 3 | Pasang ke Railway staging | **Lulus:** deployment `dba4081b-de03-4c8a-ab90-cc609fdb0ad6`, status `SUCCESS`, commit `7a0e482617339b9b5303a7eb658e3515ef493698`. Source di-pin pada commit tersebut, tidak mengikuti setiap perubahan branch. |
| 4 | Periksa MCP yang berjalan | **Lulus pada server dan respons konektor:** pemeriksaan Railway `d116ad6f-c6b9-4f4e-b9c4-1ad93cbf308f` berstatus `VERIFIED`, memeriksa jumlah 25 tools, baca original source, SHA-256, pagination, dan error lengkap. Konektor ChatGPT berhasil memanggil server baru dan membaca `tool_outcome`, tetapi **daftar deklarasi dalam percakapan lama masih 34** karena cache client/tool; pemuatan ulang daftar tools pada percakapan/klien baru belum diperiksa. |
| 5 | Uji AI memilih tools berurutan dan jawab berdasarkan source | **Tiga investigasi langsung berhasil pada contoh Transfer, Purchase, dan Sales**, melalui pencarian/pembacaan source, analisis kondisi serta penelusuran caller. Enam pernyataan source dicek ulang dan semuanya cocok pada lokasi serta SHA-256 asli. **Belum membuktikan akurasi untuk banyak pertanyaan baru yang benar-benar belum pernah dilihat**, sehingga acceptance kualitas jawaban keseluruhan **belum diterima**. |

## Cara AI membaca pesan error sekarang

Contoh ketika object tidak ditemukan dari tool `read_nav_object_cal_source`:

- **Kode:** `NAV_SOURCE_UNAVAILABLE`
- **Pesan asli:** `Source definition for Codeunit 999999 was not found.`
- **Penyebab:** source NAV tidak ditemukan, identitas tidak cocok, atau rentang source tidak tersedia.
- **Solusi:** gunakan `search_nav_source_symbols` atau `search_nav_object_source_previews` untuk menemukan identitas sebenarnya, lalu ulangi pembacaan source; jika arsip hilang, operator perlu memperbaiki dataset server.
- **Status jawaban:** `business_answer_verified=false`; error tidak dapat digunakan sebagai bukti aturan bisnis.

Respons **`partial`** berbeda dari error: tool berhasil bekerja, tetapi hasil belum lengkap, misalnya source dibatasi `max_chars`. AI diberi saran melanjutkan pagination atau membaca source tambahan; status `partial` tidak boleh dianggap sebagai bukti bahwa keseluruhan proses sudah diperiksa.

Seluruh perubahan status bersifat tambahan dan tidak menghapus hasil source asli, sehingga alat pembaca dan pencatat bukti lama tetap bisa bekerja.

## Investigasi langsung pada NAV asli

**Kasus Transfer — kapan kode In-Transit digunakan pada penerimaan transfer?**

- Original source `datascrip.zip!/codeunit/Codeunit5705.txt:494-495,516-520`.
- Di `Codeunit 5705.PostItemJnlLine`, `ItemJnlLine."Location Code"` berasal dari `TransHeader."In-Transit Code"`, sedangkan `"New Location Code"` berasal dari `TransRcptHeader2."Transfer-to Code"`.
- Bila `"In-Transit Code" <> ''`, kode memanggil `NewLocation.GET` jika kode lokasi berbeda, lalu mengisi `ItemJnlLine."Country/Region Code"` dari `NewLocation`.
- Source SHA-256: `91f36ae18cd481d4a0954bfa43c51004132a440992d446291f106c94bc448215`. Kondisi dan assignment telah diperiksa dengan tool source, analisis kondisi, dan audit citation.

**Kasus Purchase — apa yang harus cocok saat menyalin posted purchase return shipment?**

- Original source `datascrip.zip!/codeunit/Codeunit6620.txt:4970-4979`, procedure `CheckFromPurchaseReturnShptHeader`.
- `TESTFIELD` mencocokkan lima field antara header asal dan tujuan: `Buy-from Vendor No.`, `Pay-to Vendor No.`, `Vendor Posting Group`, `Gen. Bus. Posting Group`, dan `Currency Code`.
- Pemanggil langsung yang ditemukan: `Codeunit 6620.CopyPurchDoc`. Source SHA-256: `7d35ed52c003202d86d9d332c7039e91f586ac98bad952645cf7014cf3f82ab7`.

**Kasus Sales — kapan pemeriksaan customer blocked menolak sales invoice?**

- Original source `datascrip.zip!/codeunit/Codeunit1303.txt:180-187`, procedure `TestIfCustomerIsBlocked`.
- Setelah `Customer.GET(CustNo)`, jika `Customer.Blocked` adalah `Invoice` atau `All`, procedure memanggil `ErrorHelperHeader(ErrorType::CustomerBlocked,SalesInvoiceHeader)`.
- Pemanggil langsung: `Codeunit 1303.TestCorrectInvoiceIsAllowed`. Source SHA-256: `525488f2d8ff5baf6d7452f7842b8c6a9e02672a488ea2e0ec20e8407d305250`.

Enam sumber pernyataan dari ketiga kasus ini berhasil diaudit ulang dengan `assess_nav_evidence_sufficiency` (cakupan lokasi source **6/6**). Itu membuktikan kecocokan kutipan terhadap original source, **bukan bahwa proses itu selalu berjalan pada runtime**. Sampel ini merupakan **tes diagnostik yang sudah dipakai**, bukan pertanyaan holdout baru untuk skor generalisasi.

## Penyebab dan perbaikan kegagalan pengujian

1. Pada [run 52559822521](https://github.com/ayabenz/nav2015-agent/actions/runs/52559822521), pembungkus callback baru mengubah bentuk MCP `structuredContent`. **Perbaikan:** hapus pembungkus tersebut; tambah keterangan hasil di jalur `KnowledgeSnapshot.tool` yang sudah ada. Hasil uji berikutnya **277 lulus**.
2. Pada [run 52560269824](https://github.com/ayabenz/nav2015-agent/actions/runs/52560269824), tes HTTP salah mengharuskan status `success` untuk excerpt yang memang `truncated`. **Perbaikan:** cocokkan status yang diharapkan dengan indikator `truncated`. Pengujian E2E berikutnya **berhasil**.

## Hal yang belum terpenuhi

- **Refresh deklarasi tools pada percakapan ChatGPT yang sudah terbuka:** server mengiklankan 25, tetapi percakapan ini masih memuat 34 definisi tools lama. Respons MCP saat dipanggil sudah berasal dari versi baru. Perlu pengujian pada sesi konektor yang memuat ulang `tools/list` untuk memastikan pilihan AI juga tinggal 25.
- **Akurasi pertanyaan belum pernah ditanyakan:** tiga investigasi diagnostik dan CI hijau belum setara dengan evaluasi independen lintas delapan domain, termasuk pertanyaan yang tidak bisa dijawab. Beberapa uji retrieval berbahasa Indonesia masih meleset pada 20 hasil pertama. Jangan mengklaim 90% atau 9/10.
- **Status acceptance mutu jawaban NAV2015: PARTIAL / NOT ACCEPTED.** Staging dan kontrak tools terbukti bekerja; generalisasi jawaban akhir masih membutuhkan bukti lain.

**Kesimpulan:** kelima pekerjaan yang diminta sudah ditangani pada lingkup staging dan telah diuji, dengan dua batas terbuka yang dinyatakan di atas. Tidak ada hardcode pertanyaan atau jawaban bisnis di implementasi production.
