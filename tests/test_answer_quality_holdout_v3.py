"""Third untouched intent set, authored after v2 changes were frozen.

This evaluates intent, not NAV semantic answer correctness. Once executed,
this batch belongs to regression and MUST NOT be reused as fresh holdout.
"""
from nav_ai.answer_quality_planner import understand_question

CASES = [
    ("Lokasi mana saja yang memberlakukan mandatory bin?", {"enumeration"}),
    ("Apa penyebab posting gagal apabila item tracking kosong?", {"reverse_reasoning", "conditional", "business_process"}),
    ("Tentukan asal field unit cost pada jurnal penyesuaian", {"data_lineage"}),
    ("Apa konsekuensi apabila status release diubah?", {"forward_reasoning", "conditional"}),
    ("Bandingkan aturan validasi pada dua prosedur posting", {"comparison", "conditional", "business_process", "object_or_source"}),
    ("Cari semua proses yang menggunakan tabel reservation entry", {"enumeration", "entity_discovery", "business_process"}),
    ("Bagaimana alur generate invoice sebelum pengiriman?", {"business_process"}),
    ("Periksa dependensi Codeunit 70001 terhadap pemanggilnya", {"impact"}),
    ("Dari mana asal nilai exchange rate ditetapkan?", {"data_lineage"}),
    ("Kapan validasi field dapat memunculkan ERROR?", {"conditional", "reverse_reasoning"}),
    ("Tampilkan daftar record yang memenuhi kriteria filter", {"enumeration", "entity_discovery"}),
    ("Kenapa nilai invoice berubah setelah pembulatan?", {"reverse_reasoning"}),
    ("Jika pengguna membatalkan release, apa yang terjadi pada dependent records?", {"conditional", "forward_reasoning"}),
    ("Procedure apa yang memanggil Codeunit 80?", {"object_or_source"}),
    ("Siapa yang melakukan MODIFY terhadap record shipping?", {"entity_discovery"}),
    ("Hitung total object yang menulis tabel ledger", {"enumeration", "object_or_source"}),
    ("Bagaimana perbedaan jalur transfer dengan direct shipment?", {"comparison"}),
    ("Apakah validasi pada report dapat menghentikan posting?", {"conditional", "business_process"}),
    ("Sebutkan semua transaksi yang perlu approval sebelum posting", {"enumeration", "conditional", "business_process"}),
    ("Temukan dampak penambahan field pada proses registrasi", {"entity_discovery", "impact", "business_process"}),
]


def test_third_untouched_holdout_intents():
    failures = []
    for question, expected in CASES:
        actual = set(understand_question(question)["intents"])
        if actual != expected:
            failures.append({"question": question, "expected": sorted(expected),
                             "actual": sorted(actual)})
    score = (len(CASES) - len(failures)) / len(CASES)
    assert score >= .9, f"unseen intent score={score:.3f}, failures={failures}"
