"""Fourth untouched, cross-domain P1 intent holdout after code freeze.

The expected intent labels are independent evaluator judgments. No NAV
business truth is asserted or scored by this test.
"""
from nav_ai.answer_quality_planner import understand_question

CASES = [
    ("Tentukan setiap warehouse location yang wajib melakukan put-away", {"enumeration", "conditional"}),
    ("Apa penyebab jurnal dibatalkan ketika balance tidak nol?", {"reverse_reasoning", "conditional"}),
    ("Bagaimana jika kuantitas transfer dinaikkan sebelum proses posting?", {"forward_reasoning", "conditional", "business_process"}),
    ("Dari mana nilai amount pada sales line didapat?", {"data_lineage"}),
    ("Cari procedure yang melakukan rollback ketika gagal", {"entity_discovery", "object_or_source", "conditional", "reverse_reasoning"}),
    ("Bandingkan alur release dan post sales return", {"comparison", "business_process"}),
    ("Berapa banyak table yang dimodifikasi oleh penghapusan dokumen?", {"enumeration"}),
    ("Mengapa invoice tidak dapat dibuat apabila currency kosong?", {"reverse_reasoning", "conditional"}),
    ("Apa efek perubahan credit limit pada proses order?", {"forward_reasoning", "business_process"}),
    ("Daftar field yang berasal dari setup fiskal", {"enumeration", "data_lineage"}),
    ("Bagaimana ketergantungan antara routine validasi dan posting?", {"impact", "conditional", "business_process"}),
    ("Syarat apa yang harus dipenuhi sebelum register shipment?", {"conditional"}),
    ("Periksa Codeunit 50234", {"object_or_source"}),
    ("Apa perbedaan perilaku ketika shipment menggunakan bin?", {"comparison", "conditional"}),
    ("Prosedur mana yang membuat entry tambahan?", {"object_or_source"}),
    ("Apakah ada dampak pada table lain jika record asal dihapus?", {"impact", "conditional"}),
    ("Tunjukkan semua objek yang mereferensikan kode ini", {"enumeration", "object_or_source"}),
    ("Apa akibatnya bila field diskon berubah?", {"forward_reasoning", "conditional"}),
    ("Mengapa ERROR muncul pada saat field divalidasi?", {"reverse_reasoning"}),
    ("Temukan semua jalur proses yang menulis ledger", {"entity_discovery", "enumeration", "business_process"}),
]


def test_fourth_unseen_holdout():
    mismatches = []
    for question, expected in CASES:
        result = understand_question(question)
        actual = set(result["intents"])
        if actual != expected:
            mismatches.append({"question": question, "actual": sorted(actual),
                               "expected": sorted(expected)})
    score = (len(CASES) - len(mismatches)) / len(CASES)
    assert score >= 0.9, f"holdout_4_intent_accuracy={score:.3f}; failures={mismatches}"
