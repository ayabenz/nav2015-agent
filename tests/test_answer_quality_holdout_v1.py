"""One-shot untouched intent holdout v1.

These queries are evaluation-only, not engine routing rules. Once opened by
a CI run they are reclassified as regression and never counted as new holdout.
"""
from nav_ai.answer_quality_planner import understand_question

CASES = [
    ("Gudang mana saja yang memakai directed put-away and pick?", {"enumeration"}),
    ("Kenapa purchase invoice bisa gagal ketika vendor blocked?", {"reverse_reasoning", "conditional"}),
    ("Apa akibatnya bila field quantity berubah sebelum invoice dibuat?", {"forward_reasoning", "conditional"}),
    ("Dari tabel mana nilai remaining quantity berasal?", {"data_lineage"}),
    ("Bandingkan perilaku release dan reopen dokumen", {"comparison"}),
    ("Temukan seluruh procedure yang memodifikasi shipment date", {"enumeration", "entity_discovery", "object_or_source"}),
    ("Syarat apa yang menyebabkan pembatalan posting?", {"conditional", "reverse_reasoning", "business_process"}),
    ("Jika validasi gagal, object apa yang menjalankan ERROR?", {"conditional", "reverse_reasoning", "object_or_source"}),
    ("Bagaimana alur transfer dari release sampai receipt?", {"business_process"}),
    ("Tampilkan dependensi yang bisa terkena perubahan pada Table 7320", {"impact"}),
    ("Tunjukkan setiap lokasi dengan bin mandatory yang aktif", {"enumeration"}),
    ("Untuk apa procedure yang menulis item ledger entry digunakan?", {"object_or_source"}),
]


def test_holdout_intent_accuracy():
    actual = [set(understand_question(question)["intents"]) for question, _ in CASES]
    failures = [{"question": query, "expected": sorted(expected),
                 "actual": sorted(predicted)}
                for (query, expected), predicted in zip(CASES, actual)
                if predicted != expected]
    correct = len(CASES) - len(failures)
    assert correct / len(CASES) >= 0.9, (
        f"holdout intent accuracy {correct}/{len(CASES)}; failures={failures}")
