"""Bounded source contracts: manual handoffs are not automatic ledger posting."""
import hashlib
import json
import sqlite3
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope='module')
def source():
    archive = ROOT / 'data/input/datascrip/datascrip.zip'
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == 'd448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86'
    with zipfile.ZipFile(archive) as z:
        return {n: z.read(n).decode('utf-8-sig', errors='replace').splitlines()
                for n in z.namelist() if n.endswith('.txt')}


def witness(source, member, anchors):
    for number, text in anchors.items():
        assert text in source[member][number - 1], (member, number, text)


def test_undo_receipt_selection_guards_and_posting_branches(source):
    witness(source, 'page/Page6661.txt', {158: 'SETSELECTIONFILTER', 159: '"Undo Return Receipt Line"'})
    witness(source, 'codeunit/Codeunit5816.txt', {
        41: 'Codeunit 22', 69: 'SETRANGE(Correction,FALSE)',
        146: 'TESTFIELD(Type,Type::Item)', 147: '"Return Qty. Rcd. Not Invd." <> Quantity',
        148: 'ERROR(Text004)', 153: 'CheckItemLedgEntries', 194: 'Correction := TRUE',
        212: '"Item Rcpt. Entry No." <> 0', 213: 'ItemJnlPostLine.RUN(ItemJnlLine)',
        219: 'PostItemJnlLineAppliedToList', 236: 'Quantity := -Quantity',
        243: 'NewReturnRcptLine.INSERT', 125: 'MODIFY;',
        112: 'IF PostedWhseRcptLineFound THEN', 113: 'UndoPostedWhseRcptLine'})
    witness(source, 'codeunit/Codeunit5817.txt', {33: 'Codeunit 22', 539: 'PostItemJnlLine(ItemJnlLine)', 776: 'ItemJnlPostLine.RUN(ItemJnlLine)'})
    witness(source, 'codeunit/Codeunit22.txt', {28: 'RunWithCheck(Rec)', 1982: 'ItemLedgEntry.INSERT', 2608: 'ValueEntry.INSERT'})


def test_purchase_receipt_with_scoped_persistent_insert(source):
    witness(source, 'codeunit/Codeunit5760.txt', {515: 'VAR PostedWhseRcptLine', 518: 'WITH PostedWhseRcptLine DO BEGIN', 547: 'INSERT;'})
    assert 'TEMPORARY' not in source['codeunit/Codeunit5760.txt'][514]
    witness(source, 'codeunit/Codeunit90.txt', {1209: 'CreatePostedRcptLine', 1284: 'CreatePostedRcptLine', 1232: 'PurchRcptLine.INSERT'})


def test_p2b_journal_generation_requires_separate_manual_posting(source):
    witness(source, 'codeunit/Codeunit50100.txt', {3991: 'LItemJnlLine.INSERT', 4034: '//CODEUNIT.RUN', 4223: '//cWMS_Mgt.PostingOwnershipTransfer'})
    witness(source, 'page/Page40.txt', {275: '"Item Jnl.-Post"'})
    witness(source, 'codeunit/Codeunit241.txt', {42: 'Codeunit 23', 60: 'ItemJnlPostBatch.RUN'})
    witness(source, 'codeunit/Codeunit23.txt', {48: 'Codeunit 22', 268: 'ItemJnlPostLine.RunWithCheck'})


def test_custom_wms_manual_ownership_writer_and_cancellation(source):
    witness(source, 'page/Page50152.txt', {58: 'cWMS_Mgt.PostingOwnershipTransfer(Rec)', 160: 'Codeunit 50051'})
    witness(source, 'codeunit/Codeunit50051.txt', {
        61: 'Record 50035', 69: 'IF NOT CekPostOwnTransfer', 72: 'IF NOT DIALOG.CONFIRM',
        73: 'EXIT', 75: 'Rec_OLE.LOCKTABLE', 88: 'IF Quantity <> 0 THEN',
        107: 'Quantity := -"Quantity (Base)"', 115: '"P2B Doc No."', 116: 'Rec_OLE.INSERT',
        126: 'Quantity := "Quantity (Base)"', 134: '"P2B Doc No."', 135: 'Rec_OLE.INSERT', 141: 'DELETEALL;'})
    assert 'TEMPORARY' not in source['codeunit/Codeunit50051.txt'][60]


def test_graph_corroboration_is_separate_from_missing_ui_edge():
    graph = ROOT / 'data/depgraph/datascrip/depgraph.db'
    manifest = json.loads((graph.parent / 'depgraph_manifest.json').read_text())
    assert hashlib.sha256(graph.read_bytes()).hexdigest() == manifest['graph_sha256']
    with sqlite3.connect(f'file:{graph}?mode=ro', uri=True) as c:
        def targets(src):
            return {r[0] for r in c.execute("SELECT dst FROM edges WHERE src=? AND kind='CALL'", (src,))}
        assert {'Codeunit 22', 'Codeunit 5817.PostItemJnlLineAppliedToList'} <= targets('Codeunit 5816.PostItemJnlLine')
        assert 'Codeunit 50051.PostingOwnershipTransfer' in targets('Page 50152')
        # Snapshot limitation must remain explicit instead of fabricating graph support.
        assert not targets('Page 6661.UndoReturnReceipt')
        writes = {r[0] for r in c.execute("SELECT table_node FROM table_usage WHERE src_object='Codeunit 50051' AND usage='WRITE'")}
        assert 'Table 50035' in writes
