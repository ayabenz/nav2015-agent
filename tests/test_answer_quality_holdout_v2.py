"""Untouched intent holdout v2. Never count this batch after diagnosing it."""
from nav_ai.answer_quality_planner import understand_question

CASES = [
    ("Apa saja lokasi yang mengaktifkan require receive?", {"enumeration"}),
    ("Bagaimana pengaruh perubahan setup gudang terhadap proses warehouse receipt?", {"impact", "business_process"}),
    ("Dari mana kode dimensi pada jurnal diperoleh?", {"data_lineage"}),
    ("Kenapa sistem menolak pembatalan receipt jika quantity sudah digunakan?", {"reverse_reasoning", "conditional"}),
    ("Bagian mana yang menuliskan perubahan ke Item Ledger Entry?", {"entity_discovery"}),
    ("Bandingkan dua jalur posting yang berbeda jika item tracking diwajibkan", {"comparison", "business_process", "conditional"}),
    ("Apa efek jika nomor dokumen diganti sebelum proses dilanjutkan?", {"forward_reasoning", "conditional", "business_process"}),
    ("Seberapa banyak procedure yang memanggil fungsi tersebut?", {"enumeration", "object_or_source"}),
    ("Bila setup tertentu belum aktif, validasi mana yang menghentikan transaksi?", {"conditional"}),
    ("Nilai outstanding quantity dihitung dari field apa?", {"data_lineage"}),
    ("Cari seluruh object yang dapat mengubah status dokumen", {"entity_discovery", "enumeration", "object_or_source"}),
    ("Apa yang terjadi pada bin content bila warehouse movement dibatalkan?", {"forward_reasoning", "conditional"}),
    ("Mengapa proses penagihan melewati validasi pada cabang tertentu?", {"reverse_reasoning", "business_process", "conditional"}),
    ("Jelaskan alur pembuatan return shipment beserta table yang dimodifikasi", {"business_process"}),
    ("Apa prasyarat sebelum posting dapat dieksekusi?", {"conditional", "business_process"}),
    ("Penjelasan tentang Codeunit 50000", {"object_or_source"}),
]


def test_second_untouched_holdout_intents():
    failures = []
    for question, expected in CASES:
        actual = set(understand_question(question)["intents"])
        if actual != expected:
            failures.append({"question": question, "expected": sorted(expected),
                             "actual": sorted(actual)})
    score = (len(CASES) - len(failures)) / len(CASES)
    assert score >= .9, f"unseen intent score={score:.3f}, failures={failures}"
