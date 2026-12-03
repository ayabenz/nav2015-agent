# NAV Business Process: Codeunit 50105

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50105`
- Maximum call depth: `2`
- Procedures discovered: `7`
- CALL edges: `0`
- Procedures with condition analysis: `7`
- Table metadata loaded: `7`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 7 |
| Call edges | 0 |
| Tables referenced | 7 |
| Unresolved call targets | 0 |
| Table usage READ | 49 |
| Table usage VAR | 24 |
| Table usage WRITE | 13 |
| Source effect error | 3 |
| Source effect exit | 1 |
| Source effect message | 1 |
| Source effect record_filter | 45 |
| Source effect record_write | 13 |

## 3. Procedure call paths

### Codeunit 50105.CalcLineKubikasiM3

- Depth: 0
- Call path: Codeunit 50105.CalcLineKubikasiM3
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50045 | READ | 2 |
| Table 50048 | READ | 2 |
| Table 50050 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989518` — `STBULine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989519` — `STBULine.SETFILTER(STBULine."No.", Rec."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989520` — `STBULine.SETFILTER(STBULine."Line No.", '<>%1', Rec."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989521` — `STBULine.SETFILTER(STBULine.Status,'<>%1',STBULine.Status::Reject);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989534` — `STBUHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989535` — `STBUHeader.SETFILTER(STBUHeader."No.", Rec."No.");`
- **error** — IF (STBUHeader.FINDFIRST) THEN → IF (STBUHeader."Nomor Polisi" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989540` — `ERROR('Kendaraan belum dipilih');`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989543` — `Kendaraan.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989544` — `Kendaraan.SETFILTER(Kendaraan."Nomor Polisi", STBUHeader."Nomor Polisi");`
- **error** — IF (STBUHeader.FINDFIRST) THEN → IF (Kendaraan.FINDFIRST) THEN → IF ((Kendaraan."Muatan Maksimal (M3)"*1000000) < TotalKubikasiCM3) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989549` — `ERROR('Total muatan %1 M3 melebihi kapasitas kendaraan %2 NoPol %3', TotalKubikasiM3, Kendaraan."Tipe Kendaraan", Kendaraan."Nomor Polisi");`
- **error** — IF (STBUHeader.FINDFIRST) THEN → IF (Kendaraan.FINDFIRST) THEN → IF (Kendaraan."Muatan Maksimal (Kg)" < TotalBerat) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989552` — `ERROR('Total berat %1 melebihi kapasitas kendaraan %2 NoPol %3', TotalBerat, Kendaraan."Tipe Kendaraan", Kendaraan."Nomor Polisi");`

---

### Codeunit 50105.Register

- Depth: 0
- Call path: Codeunit 50105.Register
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50045 | READ | 1 |
| Table 50045 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989300` — `STBUHeader.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989303` — `STBUHeader.MODIFY;`

---

### Codeunit 50105.RegisterTrukJalan

- Depth: 0
- Call path: Codeunit 50105.RegisterTrukJalan
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 2 |
| Table 50045 | READ | 2 |
| Table 50050 | READ | 4 |
| Table 5740 | READ | 2 |
| Table 5744 | READ | 2 |
| Table 6650 | READ | 2 |
| Table 110 | WRITE | 1 |
| Table 5740 | WRITE | 1 |
| Table 5744 | WRITE | 1 |
| Table 6650 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989317` — `STBUHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989318` — `STBUHeader.SETFILTER(STBUHeader."No.", DocumentNo);`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989321` — `STBULine.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989322` — `STBULine.SETFILTER(STBULine."No.", STBUHeader."No.");`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989323` — `STBULine.SETRANGE(Status, STBULine.Status::" ");`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN → IF (STBULine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989325-2989329` — `REPEAT
            CASE STBULine."Source Doc." OF
              STBULine."Source Doc."::"Sales Order":
              BEGIN
                SlsShptHeader.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989330` — `SlsShptHeader.SETFILTER(SlsShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (STBUHeader.FINDFIRST) THEN → IF (SlsShptHeader.FINDFIRST) THEN → IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989335` — `SlsShptHeader.MODIFY(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989340-2989342` — `STBULine."Source Doc."::"Purchase Return Order":
              BEGIN
                RetShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989343` — `RetShptHeader.SETFILTER(RetShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (RetShptHeader.FINDFIRST) THEN → IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989348` — `RetShptHeader.MODIFY(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989353-2989355` — `STBULine."Source Doc."::"Outbound Transfer":
              BEGIN
                TrnfShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989356` — `TrnfShptHeader.SETFILTER(TrnfShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989361` — `TrnfShptHeader.MODIFY(TRUE);`
- **record_filter** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989363` — `TrnfHeader.RESET;`
- **record_filter** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989364` — `TrnfHeader.SETFILTER(TrnfHeader."No.", TrnfShptHeader."Transfer Order No.");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") THEN → IF (TrnfHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989368` — `TrnfHeader.MODIFY(TRUE);`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989375` — `MESSAGE('Register truk jalan berhasil');`

---

### Codeunit 50105.ReOpenSTBU

- Depth: 0
- Call path: Codeunit 50105.ReOpenSTBU
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50045 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989564` — `STBUHeader.MODIFY`

---

### Codeunit 50105.RoundKubikasi

- Depth: 0
- Call path: Codeunit 50105.RoundKubikasi
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989291` — `EXIT(ROUND("Kubikasi CM3"/1000000,0.001));`

---

### Codeunit 50105.UnregisterTrukJalan

- Depth: 0
- Call path: Codeunit 50105.UnregisterTrukJalan
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 2 |
| Table 50045 | READ | 2 |
| Table 50050 | READ | 3 |
| Table 5740 | READ | 2 |
| Table 5744 | READ | 2 |
| Table 6650 | READ | 2 |
| Table 110 | WRITE | 1 |
| Table 5740 | WRITE | 1 |
| Table 5744 | WRITE | 1 |
| Table 6650 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989390` — `STBUHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989391` — `STBUHeader.SETFILTER(STBUHeader."No.", DocumentNo);`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989394` — `STBULine.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989395` — `STBULine.SETFILTER(STBULine."No.", STBUHeader."No.");`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN → IF (STBULine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989397-2989401` — `REPEAT
            CASE STBULine."Source Doc." OF
              STBULine."Source Doc."::"Sales Order":
              BEGIN
                SlsShptHeader.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989403` — `SlsShptHeader.SETFILTER(SlsShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (STBUHeader.FINDFIRST) THEN → IF (SlsShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989408` — `SlsShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989412-2989414` — `STBULine."Source Doc."::"Purchase Return Order":
              BEGIN
                RetShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989415` — `RetShptHeader.SETFILTER(RetShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (RetShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989419` — `RetShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989423-2989425` — `STBULine."Source Doc."::"Outbound Transfer":
              BEGIN
                TrnfShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989426` — `TrnfShptHeader.SETFILTER(TrnfShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989430` — `TrnfShptHeader.MODIFY;`
- **record_filter** — IF (TrnfShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989432` — `TrnfHeader.RESET;`
- **record_filter** — IF (TrnfShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989433` — `TrnfHeader.SETFILTER(TrnfHeader."No.", TrnfShptHeader."Transfer Order No.");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989437` — `TrnfHeader.MODIFY(TRUE);`

---

### Codeunit 50105.UnregisterTrukJalanPerNoDO

- Depth: 0
- Call path: Codeunit 50105.UnregisterTrukJalanPerNoDO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 2 |
| Table 50045 | READ | 2 |
| Table 50050 | READ | 4 |
| Table 5744 | READ | 2 |
| Table 6650 | READ | 2 |
| Table 110 | WRITE | 1 |
| Table 5744 | WRITE | 1 |
| Table 6650 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989457` — `STBUHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989458` — `STBUHeader.SETFILTER(STBUHeader."No.", DocumentNo);`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989461` — `STBULine.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989462` — `STBULine.SETFILTER(STBULine."No.", STBUHeader."No.");`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989463` — `STBULine.SETFILTER(STBULine."Nomor DO", DONo);`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN → IF (STBULine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989465-2989469` — `REPEAT
            CASE STBULine."Source Doc." OF
              STBULine."Source Doc."::"Sales Order":
              BEGIN
                SlsShptHeader.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989470` — `SlsShptHeader.SETFILTER(SlsShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (STBUHeader.FINDFIRST) THEN → IF (SlsShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989474` — `SlsShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989478-2989480` — `STBULine."Source Doc."::"Purchase Return Order":
              BEGIN
                RetShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989481` — `RetShptHeader.SETFILTER(RetShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (RetShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989485` — `RetShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989489-2989491` — `STBULine."Source Doc."::"Outbound Transfer":
              BEGIN
                TrnfShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989492` — `TrnfShptHeader.SETFILTER(TrnfShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989496` — `TrnfShptHeader.MODIFY;`

---

## 4. Condition-to-data lineage

### Codeunit 50105.CalcLineKubikasiM3

IF condition: STBULine.FIND('-')
- Source: AllObjects.txt:2989522
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBUHeader.FINDFIRST
- Source: AllObjects.txt:2989536
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBULine.FIND('-')) = True
    - Unresolved incoming values: STBUHeader.FINDFIRST
  - Incoming path 2: IF (STBULine.FIND('-')) = False
    - Unresolved incoming values: STBUHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBUHeader."Nomor Polisi" = ''
- Source: AllObjects.txt:2989538
- Table field references:
  - STBUHeader -> Table 50045 (STBU Header).Nomor Polisi [Field 7, Code30]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBULine.FIND('-')) = True -> IF (STBUHeader.FINDFIRST) = True
    - Unresolved incoming values: STBUHeader."Nomor Polisi"
  - Incoming path 2: IF (STBULine.FIND('-')) = False -> IF (STBUHeader.FINDFIRST) = True
    - Unresolved incoming values: STBUHeader."Nomor Polisi"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Kendaraan.FINDFIRST
- Source: AllObjects.txt:2989545
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBULine.FIND('-')) = True -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = True
    - Unresolved incoming values: Kendaraan.FINDFIRST
  - Incoming path 2: IF (STBULine.FIND('-')) = False -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = True
    - Unresolved incoming values: Kendaraan.FINDFIRST
  - Incoming path 3: IF (STBULine.FIND('-')) = True -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = False
    - Unresolved incoming values: Kendaraan.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Kendaraan."Muatan Maksimal (M3)"*1000000) < TotalKubikasiCM3
- Source: AllObjects.txt:2989548
- Table field references:
  - Kendaraan -> Table 50048 (Kendaraan).Muatan Maksimal (M3) [Field 3, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBULine.FIND('-')) = True -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = True -> IF (Kendaraan.FINDFIRST) = True
    - Unresolved incoming values: Kendaraan."Muatan Maksimal (M3)", TotalKubikasiCM3
  - Incoming path 2: IF (STBULine.FIND('-')) = False -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = True -> IF (Kendaraan.FINDFIRST) = True
    - Unresolved incoming values: Kendaraan."Muatan Maksimal (M3)", TotalKubikasiCM3
  - Incoming path 3: IF (STBULine.FIND('-')) = True -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = False -> IF (Kendaraan.FINDFIRST) = True
    - Unresolved incoming values: Kendaraan."Muatan Maksimal (M3)", TotalKubikasiCM3
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Kendaraan."Muatan Maksimal (Kg)" < TotalBerat
- Source: AllObjects.txt:2989551
- Table field references:
  - Kendaraan -> Table 50048 (Kendaraan).Muatan Maksimal (Kg) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBULine.FIND('-')) = True -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = True -> IF (Kendaraan.FINDFIRST) = True -> IF ((Kendaraan."Muatan Maksimal (M3)"*1000000) < TotalKubikasiCM3) = True
    - Unresolved incoming values: Kendaraan."Muatan Maksimal (Kg)", TotalBerat
  - Incoming path 2: IF (STBULine.FIND('-')) = False -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = True -> IF (Kendaraan.FINDFIRST) = True -> IF ((Kendaraan."Muatan Maksimal (M3)"*1000000) < TotalKubikasiCM3) = True
    - Unresolved incoming values: Kendaraan."Muatan Maksimal (Kg)", TotalBerat
  - Incoming path 3: IF (STBULine.FIND('-')) = True -> IF (STBUHeader.FINDFIRST) = True -> IF (STBUHeader."Nomor Polisi" = '') = False -> IF (Kendaraan.FINDFIRST) = True -> IF ((Kendaraan."Muatan Maksimal (M3)"*1000000) < TotalKubikasiCM3) = True
    - Unresolved incoming values: Kendaraan."Muatan Maksimal (Kg)", TotalBerat
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50105.Register

IF condition: STBUHeader.GET("No.")
- Source: AllObjects.txt:2989301
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50105.RegisterTrukJalan

IF condition: STBUHeader.FINDFIRST
- Source: AllObjects.txt:2989319
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: STBUHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBULine.FIND('-')
- Source: AllObjects.txt:2989324
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsShptHeader.FINDFIRST
- Source: AllObjects.txt:2989331
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan"
- Source: AllObjects.txt:2989332
- Table field references:
  - SlsShptHeader -> Table 110 (Sales Shipment Header).Truck Status [Field 50041, Option]
- Option member: Truck Status::Belum Jalan - resolved; allowed values: Belum Jalan, Jalan
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True
    - Unresolved incoming values: SlsShptHeader."Truck Status"
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True
    - Unresolved incoming values: SlsShptHeader."Truck Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RetShptHeader.FINDFIRST
- Source: AllObjects.txt:2989344
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - Incoming path 3: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = False
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan"
- Source: AllObjects.txt:2989345
- Table field references:
  - RetShptHeader -> Table 6650 (Return Shipment Header).Truck Status [Field 50041, Option]
- Option member: Truck Status::Belum Jalan - resolved; allowed values: Belum Jalan, Jalan
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: RetShptHeader."Truck Status"
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: RetShptHeader."Truck Status"
  - Incoming path 3: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = False -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: RetShptHeader."Truck Status"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrnfShptHeader.FINDFIRST
- Source: AllObjects.txt:2989357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - Incoming path 3: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = False -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan"
- Source: AllObjects.txt:2989358
- Table field references:
  - TrnfShptHeader -> Table 5744 (Transfer Shipment Header).Truck Status [Field 50059, Option]
- Option member: Truck Status::Belum Jalan - resolved; allowed values: Belum Jalan, Jalan
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True -> IF (TrnfShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader."Truck Status"
  - Incoming path 2: IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True -> IF (TrnfShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader."Truck Status"
  - Incoming path 3: IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = False -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True -> IF (TrnfShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader."Truck Status"
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrnfHeader.FINDFIRST
- Source: AllObjects.txt:2989365
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True -> IF (TrnfShptHeader.FINDFIRST) = True -> IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") = True
    - Unresolved incoming values: TrnfHeader.FINDFIRST
  - Incoming path 2: IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = True -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True -> IF (TrnfShptHeader.FINDFIRST) = True -> IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") = True
    - Unresolved incoming values: TrnfHeader.FINDFIRST
  - Incoming path 3: IF (SlsShptHeader.FINDFIRST) = True -> IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") = False -> IF (RetShptHeader.FINDFIRST) = True -> IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") = True -> IF (TrnfShptHeader.FINDFIRST) = True -> IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") = True
    - Unresolved incoming values: TrnfHeader.FINDFIRST
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50105.UnregisterTrukJalan

IF condition: STBUHeader.FINDFIRST
- Source: AllObjects.txt:2989392
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: STBUHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBULine.FIND('-')
- Source: AllObjects.txt:2989396
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsShptHeader.FINDFIRST
- Source: AllObjects.txt:2989405
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RetShptHeader.FINDFIRST
- Source: AllObjects.txt:2989416
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - Incoming path 3: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = False
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrnfShptHeader.FINDFIRST
- Source: AllObjects.txt:2989427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - Incoming path 3: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = False -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrnfHeader.FINDFIRST
- Source: AllObjects.txt:2989434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (RetShptHeader.FINDFIRST) = True -> IF (TrnfShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True -> IF (RetShptHeader.FINDFIRST) = True -> IF (TrnfShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfHeader.FINDFIRST
  - Incoming path 3: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = False -> IF (RetShptHeader.FINDFIRST) = True -> IF (TrnfShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfHeader.FINDFIRST
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50105.UnregisterTrukJalanPerNoDO

IF condition: STBUHeader.FINDFIRST
- Source: AllObjects.txt:2989459
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: STBUHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBULine.FIND('-')
- Source: AllObjects.txt:2989464
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsShptHeader.FINDFIRST
- Source: AllObjects.txt:2989471
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RetShptHeader.FINDFIRST
- Source: AllObjects.txt:2989482
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - Incoming path 3: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = False
    - Unresolved incoming values: RetShptHeader.FINDFIRST
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrnfShptHeader.FINDFIRST
- Source: AllObjects.txt:2989493
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = True -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False -> IF (SlsShptHeader.FINDFIRST) = True -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - Incoming path 3: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True -> IF (SlsShptHeader.FINDFIRST) = False -> IF (RetShptHeader.FINDFIRST) = True
    - Unresolved incoming values: TrnfShptHeader.FINDFIRST
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 6 | 1 |
| Table 50045 — STBU Header | READ | 9 | 1 |
| Table 50048 — Kendaraan | READ | 2 | 1 |
| Table 50050 — STBU Line | READ | 16 | 1 |
| Table 5740 — Transfer Header | READ | 4 | 1 |
| Table 5744 — Transfer Shipment Header | READ | 6 | 1 |
| Table 6650 — Return Shipment Header | READ | 6 | 1 |
| Table 110 — Sales Shipment Header | VAR | 3 | 1 |
| Table 50045 — STBU Header | VAR | 6 | 1 |
| Table 50048 — Kendaraan | VAR | 1 | 1 |
| Table 50050 — STBU Line | VAR | 5 | 1 |
| Table 5740 — Transfer Header | VAR | 3 | 1 |
| Table 5744 — Transfer Shipment Header | VAR | 3 | 1 |
| Table 6650 — Return Shipment Header | VAR | 3 | 1 |
| Table 110 — Sales Shipment Header | WRITE | 3 | 1 |
| Table 50045 — STBU Header | WRITE | 2 | 1 |
| Table 5740 — Transfer Header | WRITE | 2 | 1 |
| Table 5744 — Transfer Shipment Header | WRITE | 3 | 1 |
| Table 6650 — Return Shipment Header | WRITE | 3 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
- Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.
- Missing or ambiguous source exports are reported rather than inferred.
- Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.
- Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.
- Branch-effect counts are syntactic source occurrences, not execution counts.
- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.
- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.
- Assignment provenance reports visible symbolic assignments only; unknown calls, VAR side effects, and implicit NAV behavior may make values unresolved.

## 9. Reproducibility

The companion JSON file contains the full trace payload, including source-resolution status,
condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.
