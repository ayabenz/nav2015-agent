# Stage 17.1 — Sales Order corrected answer candidate (not scored)

## Question
Jelaskan alur posting Sales Order beserta bukti source.

## Corrected answer
Pada **aksi posting aktif di Page 42**, source menjalankan pemeriksaan `Promised Delivery Date`, approval, prepayment, dan payment sebelum memanggil **Codeunit 50081, Sales-Post (Y/N) Ship** (`Page42.txt:2124-2137`). Pemanggilan lama ke **Codeunit 81, Sales-Post (Yes/No)** berada dalam komentar (`Page42.txt:2134-2137`), sehingga bukan jalur yang dipanggil oleh aksi Page 42 ini.

Codeunit 50081 melakukan pemeriksaan stocktake, mengharuskan status `Released`, dan untuk Sales Order menjalankan `AddLotNo`, mengatur `Ship := TRUE` serta `Invoice := FALSE` (`Codeunit50081.txt:13-20, 41-52`). Variabel `SalesPost` bertipe **Codeunit 80**, lalu dipanggil dengan `SalesPost.RUN(SalesHeader)` (`Codeunit50081.txt:27-29, 100`). Codeunit 80 melakukan validasi header dan logika posting, termasuk pemeriksaan `Document Type`, customer, tanggal, dan flag posting (`Codeunit80.txt:100-105, 132-154`). Validasi `Completely Shipped` di baris 109–111 tidak aktif karena berada di dalam komentar C/AL (`Codeunit80.txt:108-112`).

**Jalur terpisah:** Codeunit 81 dapat meminta pilihan Ship/Invoice atau Receive/Invoice, lalu menggunakan Codeunit 88 jika `Post with Job Queue` aktif, atau Codeunit 80 secara langsung (`Codeunit81.txt:38-71`). Jalur ini tidak boleh dianggap sebagai pemanggilan aktif Page 42. Pada proses warehouse shipment, Codeunit 5763 memeriksa kuantitas, unit, dan tanggal posting (`Codeunit5763.txt:73-114`); keterlibatannya bergantung pada jalur warehouse yang ditempuh.

Ini merupakan **rekonstruksi source statis**, bukan bukti transaksi NAV telah dieksekusi atau seluruh cabang telah tercakup.

## Comparison to frozen native baseline
- Original answer #1: `reports/stage17/native_answer_corpus_generation_176d4139.json`, `actual_answer_sha256=0fc0fabd9c0214527e094ba4973ad31cddddf30aa2555dd3c3669e70a110e5a6`.
- Correction explicitly includes the active Page42→Codeunit50081→Codeunit80 dispatch, its Released requirement and Ship-only setting, and distinguishes Codeunit 81 as a separate path.
- The original corpus remains **unchanged**. This candidate is **not** a new native-user-visible response, an independent reviewer assessment, or an acceptance score.
- Reviewer must assess both preserved baseline and this candidate against the frozen rubric. The candidate is not automatically substituted into the historical corpus.

## Evidence
Authenticated staging MCP `get_object_source` returned the cited source ranges, knowledge generation `936c8602cec28aee8c716b6c7b2b1bc4c6754e1ec00c28b7f4370d642071c0d2`. MCP tool execution is source retrieval only, not runtime posting.
