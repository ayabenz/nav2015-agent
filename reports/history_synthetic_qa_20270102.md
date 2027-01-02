# Hasil Pengujian Source History Simulasi NAV2015 — 2027-01-02

**Status offline history engine:** PASS untuk pengujian yang dijalankan.  
**Status kualitas jawaban AI independen:** PARTIAL / NOT ACCEPTED.  
**Status simulasi:** BUKAN source resmi, jangan dipublikasikan/diaktifkan sebagai history production.  
**Branch:** `test/nav-history-synthetic-20270102`.

## Input dan tiga snapshot

- Baseline original `datascrip.zip`: SHA-256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`, **4.696 object**.
- Versi 1: `datascrip-history-v1.zip`, SHA-256 `dd4e901b65760bf3e3c816e5a665b02d7d3696c022e1432ac77d437cecb2bc62`, **4.698 object**.
- Versi 2: `datascrip.zip`, SHA-256 `0c7f9b2669b73c345b48324bc1c57f70a188e7de24a98c64971eca0a9a9a2cf1`, **4.697 object**.

Tepat **12 object berubah** dari baseline ke V1; **12 object berubah** dari V1 ke V2. SQLite menyimpan **4.717 versi source unik** pada tiga snapshot, dibanding 14.091 mapping object antar-snapshot. Source tidak berubah disimpan ulang hanya sebagai referensi hash.

## Skenario dari source asli

| Kelas perubahan | Object yang dipilih otomatis dari source |
|---|---|
| Metadata Date/Version List | `Codeunit1` |
| Komentar saja | `Codeunit10` |
| Literal dalam ERROR/MESSAGE | `Codeunit231` |
| Assignment literal numerik | `Codeunit100` |
| Kondisi IF | `Codeunit1000` |
| Branch CASE | `Codeunit1020` |
| Penambahan lalu penghapusan procedure | `Codeunit1001` |
| Penambahan lalu penghapusan field | `Table10` |
| Rename procedure | `Codeunit1002` |
| Nama tampilan object | `Codeunit1003` |
| Dua Codeunit dengan perubahan CALL antar-procedure | `Codeunit99001889`, `Codeunit99001890` |
| Penghapusan object original pada V2 | `Report1` |

Pemilihan object di generator berdasarkan kemampuannya memuat pola C/AL relevan; **bukan** cabang khusus business object yang ada di mesin MCP.

## Bukti dan hasil

- [GitHub Actions #53239233271](https://github.com/ayabenz/nav2015-agent/actions/runs/53239233271): **SUCCESS**.
- Pengujian independen V0→V1→V2: PASS. Verifikasi **4.696 → 4.698 → 4.697** object, object add/remove, procedure dan field add/remove, lineage original BLOB, FTS, dedup, replay identik, dampak CALL statis, serta penolakan klaim deployment/runtime yang tidak berdasar.
- Pemanggilan melalui **MCP stdio sesungguhnya**: **1 PASS**, bukan skipped.
- Penyimpanan QA di Railway private bucket dengan SHA-256 readback **verified**, run ID `53239233271`:
  - `history/synthetic_qa/53239233271/datascrip-history-v1.zip` (14.194.636 byte)
  - `history/synthetic_qa/53239233271/datascrip.zip` (14.187.912 byte)
  - `history/synthetic_qa/53239233271/expected-history-changes.json` (5.622 byte)
- **Tidak ada** commit ZIP hasil modifikasi pada repository publik, perubahan pointer staging, deployment production, atau penggantian original `data/input/datascrip/datascrip.zip`.

## Batasan

Snapshot uji memakai SHA commit sintetis untuk isolasi SQLite; angka ini bukan Git commit NAV yang sungguhan. Analisis yang lulus adalah pipeline incremental source index serta evidence MCP; **belum membuktikan seluruh source sintetik dapat dikompilasi di NAV 2015** dan bukan bukti jawaban AI atas pertanyaan history baru benar secara semantik. Evaluasi tersebut perlu model question-answer dengan pembanding independen, yang tetap termasuk pekerjaan P4.

Untuk pengguna yang membutuhkan URL unduh segar, file di bucket privat dapat dibuka melalui Railway file browser di prefix di atas; URL sementara berlaku sekitar 1 jam setelah diterbitkan.
