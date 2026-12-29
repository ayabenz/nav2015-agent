# Laporan Hasil Lanjutan P0–P1 MCP NAV2015

**Tanggal:** 30 Desember 2026  
**Branch pengembangan:** `aq-universal-p0-p2-20261221`  
**Cakupan:** pencarian Global Candidate Catalog, Native SQLite per kandidat, original NAV source, efisiensi pembacaan, kontrak tool dan pengujian kualitas jawaban.  
**Status penerimaan kualitas jawaban keseluruhan: PARTIAL / NOT ACCEPTED.**

## Perbaikan yang sudah diterapkan

1. **Pencarian generik:** FTS5 memakai kecocokan semua istilah terlebih dahulu; pencarian diperluas ke sebagian istilah jika hasil belum mencukupi. Tidak ada sinonim, nilai bisnis, pertanyaan, object ID atau procedure yang di-hardcode.
2. **Identitas antartools:** hasil Catalog memuat `candidate_id`, `section`, `ordinal`, `referenced_source_targets`, `procedure_target` jika tunggal dan `next_tool_arguments`. Identitas kandidat tidak disamakan dengan identitas object/procedure NAV.
3. **Baca metadata cepat:** daftar section diperoleh langsung dari katalog tanpa mengekstrak SQLite kandidat. Respons menandai `candidate_file_verified=false`; bukti baru diverifikasi saat membaca record/evidence.
4. **Cache sementara yang aman:** pada arsip native tersegel, file kandidat yang telah diverifikasi dapat digunakan ulang dengan maksimal delapan file, total 128 MB, dan 32 MB per file. Penggunaan ulang tetap memeriksa SHA-256; kandidat besar tetap diproses satu per satu. Cache berada di filesystem sementara, bukan pada immutable source volume.
5. **Pesan error integritas:** kerusakan SHA-256/ukuran/provenance diklasifikasikan `EVIDENCE_INTEGRITY_FAILURE`, berbeda dari `INVALID_TARGET`. AI diperintahkan menghentikan penggunaan evidence tersebut dan mengarahkan operator untuk memulihkan artefak yang benar.
6. **Verifikasi sumber tanpa menebak object:** `assess_nav_evidence_sufficiency` sekarang menerima `Object.Procedure` secara langsung. Audit memverifikasi bahwa procedure benar-benar ada, nomor baris berada dalam procedure tersebut dan SHA serta isi baris cocok dengan original source. Identitas procedure yang salah atau baris di luar batas ditolak.
7. **Instruksi penggunaan tools:** petunjuk untuk AI diperbarui agar tidak perlu mengubah target `Object.Procedure` menjadi object secara manual, tanpa mewajibkan tool orchestrator.

## Pengujian terfokus dan staging

| Pengujian | Hasil |
|---|---|
| [CI #52627431034](https://github.com/ayabenz/nav2015-agent/actions/runs/52627431034) | 27/27 lulus; cache dan kontrak native |
| [CI #52628110569](https://github.com/ayabenz/nav2015-agent/actions/runs/52628110569) | 47/47 lulus; error integritas |
| [CI #52628930095](https://github.com/ayabenz/nav2015-agent/actions/runs/52628930095) | 65/65 lulus; source scope |
| [CI #52629596204](https://github.com/ayabenz/nav2015-agent/actions/runs/52629596204) | 65/65 lulus; petunjuk AI terbaru |
| Railway staging deployment `2da5688c-025a-41d7-8c02-f9449880a7be` | SUCCESS pada SHA `04340d062f863c71a591f6b1dd3e100f3f776556` |
| Verifier `654cfe65-0576-4a01-aa86-dc8352219c08` | VERIFIED; pembacaan berulang dengan digest konsisten |
| Railway staging deployment `97857d1c-d232-4aa3-aace-8e1e25df5d64` | SUCCESS pada SHA `c08af22116b6ee0850b76cb282dad3d79d638801` |
| Verifier `039f569f-0eb0-4ac8-8a9f-6418a7ef5e39` | VERIFIED; 8/8 referensi source dan 2 referensi salah ditolak |

Pada satu percobaan di staging, pembacaan pertama record kandidat tercatat **336 ms**; delapan pembacaan evidence berikutnya **97–109 ms**, median **100 ms**. Angka ini **diagnostik satu kandidat**, bukan persentase percepatan umum atau benchmark berskala besar.

## Diagnostik lintas delapan domain

Penelusuran source dilakukan pada Sales, Purchase, Inventory, Warehouse, Transfer, Finance, Manufacturing dan Custom. Setiap domain memakai pembaca procedure asli, analisis kondisi dan hubungan pemanggil; audit mengonfirmasi **8/8 lokasi source** dan menolak dua observasi yang sengaja memakai procedure/line salah.

Contoh referensi terverifikasi:
- Sales: `Page 42.CutOffAkhirTahun` – syarat cutoff dengan error.
- Purchase: `Table 38.QtyToReceiveIsZero` – filter kuantitas untuk diperiksa.
- Inventory: `Codeunit 6500.FindInInventory` – penerapan filter serial jika terisi.
- Warehouse: `Table 7332.CheckBinContentQty` – perbandingan kuantitas tersedia dengan permintaan.
- Transfer: `Page 5740.CheckTipeFranco` – validasi pilihan Franco. **Ini tidak membuktikan pertanyaan tentang lokasi asal/tujuan yang sama.**
- Finance: `Codeunit 12.GetCurrencyExchRate` – penentuan faktor kurs tambahan.
- Manufacturing: `Codeunit 5407.RtngWillFlushComp` – filter metode flushing Backward.
- Custom: `Codeunit 439.FindApproverSales` – pemeriksaan Salesperson Code pada jalur approval.

Temuan referensi source **bukan** bukti bahwa pertanyaan bisnis dijawab lengkap. Pencarian dapat menghasilkan procedure yang tidak membuktikan maksud pertanyaan; AI harus melanjutkan investigasi atau menyatakan tidak cukup bukti.

## Batas penerimaan yang masih ada

- **26 pertanyaan lama sudah terpakai** sebagai pengujian pengembangan, tidak boleh digunakan untuk mengklaim generalisasi.
- Source-body semantic index masih melaporkan **`not_built`** pada staging. Pencarian leksikal, penelusuran source dan ekspansi konsep oleh AI sudah ada, tetapi tidak menjamin semua istilah Indonesia menemukan procedure yang tepat.
- Belum tersedia **minimal 20 pertanyaan baru dari gold source independen yang disegel sebelum AI menjawab**, termasuk dua pertanyaan yang tak dapat dijawab; belum tersedia **penilaian jawaban akhir oleh evaluator terpisah**. Akurasi semantik 90%, zero unsupported claims, dan kualitas abstention belum bisa diklaim.
- Belum ada benchmark representatif pada kandidat ukuran kecil, sedang dan besar untuk membuktikan perubahan persentase latensi keseluruhan.

**Keputusan:** kemampuan pencarian Catalog, keterhubungan tools, integritas cache dan audit source sudah diperbaiki dan teruji; **penerimaan Answer Quality keseluruhan tetap PARTIAL / NOT ACCEPTED**. Jangan menafsirkan CI hijau, 8/8 source citation, atau SHA cocok sebagai skor kebenaran bisnis.

**Pembatas perubahan:** branch `datascrip`, production, OAuth, Hardened dan artefak asli tidak diubah. Workflow dijalankan manual pada SHA terpilih.

## Verifikasi deployment staging final

- Deployment Railway `d56662c7-96f6-47d0-9efe-5a713c1130ef` **SUCCESS** pada code SHA `d21378510ebfd9247fd30333eb6e77cda8c6947a`.
- Verifier `b11a7454-89ad-48fb-b1bc-7a5a2160b293` **VERIFIED** pada deployment tersebut: `tools/list` mengiklankan **25 tools**, deskripsi `assess_nav_evidence_sufficiency` memuat kontrak target procedure yang benar, pemulihan pencarian Catalog berhasil, SQLite terbaca dengan SHA-256 sesuai, dan baris original source dapat diaudit langsung menggunakan `Object.Procedure`.
- **Tidak ada klaim** skor akurasi jawaban semantik dari verifier: hasil eksplisit `semantic_answer_score=NOT_SCORED`. Penerimaan AQ tetap **PARTIAL / NOT ACCEPTED** sampai audit jawaban independen pada pertanyaan baru selesai.
