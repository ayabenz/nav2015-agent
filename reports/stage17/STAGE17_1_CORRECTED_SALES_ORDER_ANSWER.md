# Stage 17.1 — Corrected Sales Order posting answer (source-checked)

**Question:** Jelaskan alur posting Sales Order beserta bukti source.

**Corrected answer (new variant; original historical corpus unchanged):**

Dalam source NAV Datascrip, Codeunit 82 (`Sales-Post + Print`) dapat menjalankan jalur posting melalui job queue apabila pengaturan `Post & Print with Job Queue` aktif dan `SendReportAsEmail` tidak aktif. Pada jalur `ELSE`, objek tersebut memanggil `CODEUNIT.RUN(CODEUNIT::"Sales-Post",SalesHeader)`, lalu `GetReport(SalesHeader)`, dan setelah blok itu terdapat `COMMIT`. Bukti: `datascrip.zip!/codeunit/Codeunit82.txt:74-82`.

Codeunit 80 (`Sales-Post`) memvalidasi `Document Type`, `Sell-to Customer No.`, `Bill-to Customer No.`, `Posting Date`, dan `Document Date`, kemudian mengambil `GLSetup`, memeriksa apakah posting date diizinkan, dan masuk ke `CASE "Document Type"`. Bukti: `datascrip.zip!/codeunit/Codeunit80.txt:100-105` dan `:113-140`.

**Penting:** kondisi `"Tipe FP."::Parsial` serta `TESTFIELD("Completely Shipped",TRUE)` di `Codeunit80.txt:109-111` berada di dalam blok komentar `{`...`}` (baris 108-112); **bukan validasi aktif**. Blok lain pada baris 114-126 juga merupakan komentar.

Ini adalah bukti jalur dan validasi **statis yang terbatas**. Tidak membuktikan bahwa cabang tertentu dieksekusi, seluruh urutan posting, atau hasil transaksi/ledger pada runtime.

## Review status
- Authenticated source reader verified Codeunit82 lines 72-90 and Codeunit80 lines 98-140.
- New corrected answer only. No edits to immutable `native_answer_corpus.json`, no invented independent review or score.
- Independent quality review remains OPEN.
