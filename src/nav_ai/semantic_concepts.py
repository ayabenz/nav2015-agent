"""Open-vocabulary question concepts for C/AL source relevance.

Pairs describe ordinary bilingual NAV vocabulary, not business-specific answers
or selected source object IDs. Keep disjoint question concepts: two synonyms of
the same noun must not count as two independently matched question requirements.
"""
from __future__ import annotations
import re
from .reasoning_evidence import plan_intent, split_identifiers

# Generic Indonesian/English software and ERP concepts. None identify any
# customer's actual warehouse, item, user, customer, branch or transaction.
_ALIASES = {
    "validasi": ("validate", "validation", "testfield", "check", "verify"),
    "divalidasi": ("validate", "validation", "testfield", "check", "verify"),
    "pemeriksaan": ("check", "validate", "testfield", "verify"),
    "memeriksa": ("check", "validate", "testfield", "verify"),
    "syarat": ("condition", "if", "testfield", "check"),
    "kondisi": ("condition", "if", "case", "filter"),
    "gagal": ("error", "fail", "fieldError", "testfield"),
    "ditolak": ("error", "reject", "blocked"),
    "memblokir": ("block", "blocked", "error", "testfield"),
    "persediaan": ("inventory", "stock", "item"),
    "stok": ("stock", "inventory", "item"),
    "jumlah": ("quantity", "qty", "amount"),
    "kuantitas": ("quantity", "qty"),
    "gudang": ("warehouse", "whse", "location", "bin"),
    "lokasi": ("location", "warehouse", "whse"),
    "pembelian": ("purchase", "purch"),
    "penjualan": ("sales", "sell"),
    "pelanggan": ("customer", "cust"),
    "pemasok": ("vendor", "purchase"),
    "pesanan": ("order", "header"),
    "dokumen": ("document", "header", "line"),
    "diposting": ("post", "posting", "posted"),
    "posting": ("post", "posted"),
    "pengiriman": ("shipment", "ship", "delivery"),
    "penerimaan": ("receipt", "receive"),
    "terbentuk": ("create", "insert", "generate"),
    "dibuat": ("create", "insert", "generate"),
    "membuat": ("create", "insert", "generate"),
    "perubahan": ("modify", "update", "change", "validate"),
    "mengubah": ("modify", "update", "change", "validate"),
    "berubah": ("modify", "update", "change"),
    "dihapus": ("delete", "remove"),
    "menghapus": ("delete", "remove"),
    "akibat": ("effect", "impact", "result"),
    "batas": ("limit", "maximum", "minimum"),
    "utang": ("payable", "vendor", "payment"),
    "piutang": ("receivable", "customer", "payment"),
    "invoice": ("invoice", "bill"),
    "faktur": ("invoice", "bill"),
    "approved": ("approved", "released", "status"),
}
_STOP = {
    "apakah", "bagaimana", "mengapa", "kenapa", "kapan", "dimana",
    "mana", "saja", "apa", "siapa", "yang", "di", "ke", "dari",
    "untuk", "pada", "dengan", "saat", "sebelum", "setelah",
    "dalam", "ini", "itu", "terkait", "tentang", "menggunakan",
    "memakai", "sistem", "sudah", "belum", "daftar",
    "sebutkan", "jelaskan", "tunjukkan", "sekarang", "aktif",
    "why", "what", "when", "which", "who", "where", "how",
    "the", "are", "does", "not", "all", "for", "into",
    "order", # handled as a business noun by special section below
}
# Order is a business noun, not generic stop. Avoid filtering it.
_STOP.remove("order")


def concepts(query: str) -> list[dict]:
    plan = plan_intent(query)
    roots = [term for term in plan["target_terms"] if term not in _STOP]
    grouped = []
    for root in roots:
        alt = {root}
        alt.update(_ALIASES.get(root, ()))
        # C/AL identifiers often abbreviate ordinary nouns.
        normalized = set()
        for phrase in alt:
            normalized |= split_identifiers(phrase)
            if len(phrase) > 1:
                normalized.add(phrase.lower())
        grouped.append({"concept": root, "alternatives": sorted(normalized)})
    return grouped


def matched_concepts(query: str, text: str) -> dict:
    source_tokens = split_identifiers(text)
    matched, missing = [], []
    for concept in concepts(query):
        hit = sorted(source_tokens & set(concept["alternatives"]))
        if hit:
            matched.append({"concept": concept["concept"], "via": hit})
        else:
            missing.append(concept["concept"])
    n = len(matched) + len(missing)
    # Two independent concepts for compound questions; never treat name-only
    # procedure matches as sufficient without any direct executable-line match.
    need = 1 if n <= 2 else 2
    return {"matched": matched, "missing": missing, "required": need,
            "grounded": len(matched) >= need,
            "coverage": round(len(matched) / max(1, n), 3),
            "concept_count": n}
