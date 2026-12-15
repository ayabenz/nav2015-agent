# Stage17.10 — Fresh authenticated native answer cohort (2026-12-15)

Capture type: assistant-authored user-visible response in this ChatGPT conversation, grounded in four live authenticated `mcp__Nav2015_Agent__orchestrate_business_process` staging calls. Not a server-generated natural-language answer, not independent review. Historical corpus remains immutable. Context source_sha `1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd`; Railway staging source deployment `90d31fc3-2fee-4b67-b4fc-c240d528dd35` (SUCCESS, commit `d139cfa6cb5958e5e00f5a4cf288f8f448a593c3`). Exact answer text below reproduces the four user-visible answers from this conversation; **no answer SHA256 or scored acceptance is asserted until exact byte-level capture and review are verified**.

## Case 1 — Jelaskan alur posting Sales Order beserta bukti source
Bukti rekonstruksi proses tersedia, tetapi pengambilan bukti berhenti pada batas langkah (`step_budget_reached`). Urutan seluruh cabang dan hasil posting aktual belum terverifikasi. Jawaban ini **parsial**; tidak menggunakan baris komentar Codeunit 80:109–111 sebagai bukti eksekusi.

Gate: ready=true, response_partial=true, runtime_verified=false, claims_semantically_verified=0.

## Case 2 — Apa fungsi Codeunit 80?
Codeunit 80 adalah `Sales-Post`, dengan `TableNo=36` (Sales Header). Source awal menunjukkan deklarasi permission dan validasi pada proses posting. Bukti: `datascrip.zip!/codeunit/Codeunit80.txt:1-96`. Ini belum membuktikan seluruh alur posting.

Gate: ready=true, response_partial=false, runtime_verified=false, claims_semantically_verified=0.

## Case 3 — Apa dampak perubahan Codeunit 80?
Perubahan pada objek `Sales-Post` berpotensi memengaruhi proses posting yang memanggilnya. Namun, dampak aktual pada ledger, dokumen, dan cabang eksekusi harus diperiksa terhadap perubahan source tertentu. Bukti awal: `datascrip.zip!/codeunit/Codeunit80.txt:1-96`.

Gate: ready=true, response_partial=false, runtime_verified=false, claims_semantically_verified=0.

## Case 4 — Bandingkan Codeunit 80 vs Codeunit 81
Codeunit 81 menentukan pilihan Ship/Invoice (`Codeunit81.txt:38-46`), kemudian menggunakan Codeunit 88 untuk jalur job queue (`Codeunit81.txt:31-34,68-69`) atau memanggil Codeunit 80 secara langsung (`Codeunit81.txt:70-71`). Ini adalah bukti source statis, bukan verifikasi runtime.

Gate: ready=true, response_partial=false; server grounded_answer.status=source_static_verified, source_static_claims_verified=3, runtime_verified=false.

## Acceptance boundary
This is a newly observed native-backed assistant answer cohort, not a completed Stage17.10 quality gate. Pending: exact byte-level answer SHA256, scorer-compatible review file and rubric run, critical unsupported claim audit, and matching generation/deployment provenance pin. Do not rewrite the original corpus or substitute this markdown for a scored result.
