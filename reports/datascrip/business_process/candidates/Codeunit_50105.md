# NAV Business Process: Codeunit 50105

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50105`
- Maximum call depth: `5`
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
| Table usage MODIFY | 13 |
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
  - Evidence: `Codeunit50105.txt:249` — `STBULine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:250` — `STBULine.SETFILTER(STBULine."No.", Rec."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:251` — `STBULine.SETFILTER(STBULine."Line No.", '<>%1', Rec."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:252` — `STBULine.SETFILTER(STBULine.Status,'<>%1',STBULine.Status::Reject);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:265` — `STBUHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:266` — `STBUHeader.SETFILTER(STBUHeader."No.", Rec."No.");`
- **error** — IF (STBUHeader.FINDFIRST) THEN → IF (STBUHeader."Nomor Polisi" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:271` — `ERROR('Kendaraan belum dipilih');`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:274` — `Kendaraan.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:275` — `Kendaraan.SETFILTER(Kendaraan."Nomor Polisi", STBUHeader."Nomor Polisi");`
- **error** — IF (STBUHeader.FINDFIRST) THEN → IF (Kendaraan.FINDFIRST) THEN → IF ((Kendaraan."Muatan Maksimal (M3)"*1000000) < TotalKubikasiCM3) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:280` — `ERROR('Total muatan %1 M3 melebihi kapasitas kendaraan %2 NoPol %3', TotalKubikasiM3, Kendaraan."Tipe Kendaraan", Kendaraan."Nomor Polisi");`
- **error** — IF (STBUHeader.FINDFIRST) THEN → IF (Kendaraan.FINDFIRST) THEN → IF (Kendaraan."Muatan Maksimal (Kg)" < TotalBerat) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:283` — `ERROR('Total berat %1 melebihi kapasitas kendaraan %2 NoPol %3', TotalBerat, Kendaraan."Tipe Kendaraan", Kendaraan."Nomor Polisi");`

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
| Table 50045 | MODIFY | 1 |
| Table 50045 | READ | 1 |
| Table 50045 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:31` — `STBUHeader.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:34` — `STBUHeader.MODIFY;`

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
| Table 110 | MODIFY | 1 |
| Table 5740 | MODIFY | 1 |
| Table 5744 | MODIFY | 1 |
| Table 6650 | MODIFY | 1 |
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
  - Evidence: `Codeunit50105.txt:48` — `STBUHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:49` — `STBUHeader.SETFILTER(STBUHeader."No.", DocumentNo);`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:52` — `STBULine.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:53` — `STBULine.SETFILTER(STBULine."No.", STBUHeader."No.");`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:54` — `STBULine.SETRANGE(Status, STBULine.Status::" ");`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN → IF (STBULine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:56-60` — `REPEAT
            CASE STBULine."Source Doc." OF
              STBULine."Source Doc."::"Sales Order":
              BEGIN
                SlsShptHeader.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:61` — `SlsShptHeader.SETFILTER(SlsShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (STBUHeader.FINDFIRST) THEN → IF (SlsShptHeader.FINDFIRST) THEN → IF (SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:66` — `SlsShptHeader.MODIFY(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:71-73` — `STBULine."Source Doc."::"Purchase Return Order":
              BEGIN
                RetShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:74` — `RetShptHeader.SETFILTER(RetShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (RetShptHeader.FINDFIRST) THEN → IF (RetShptHeader."Truck Status" = RetShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:79` — `RetShptHeader.MODIFY(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:84-86` — `STBULine."Source Doc."::"Outbound Transfer":
              BEGIN
                TrnfShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:87` — `TrnfShptHeader.SETFILTER(TrnfShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:92` — `TrnfShptHeader.MODIFY(TRUE);`
- **record_filter** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:94` — `TrnfHeader.RESET;`
- **record_filter** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:95` — `TrnfHeader.SETFILTER(TrnfHeader."No.", TrnfShptHeader."Transfer Order No.");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfShptHeader."Truck Status" = TrnfShptHeader."Truck Status"::"Belum Jalan") THEN → IF (TrnfHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:99` — `TrnfHeader.MODIFY(TRUE);`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:106` — `MESSAGE('Register truk jalan berhasil');`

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
| Table 50045 | MODIFY | 1 |
| Table 50045 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:295` — `STBUHeader.MODIFY`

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
  - Evidence: `Codeunit50105.txt:22` — `EXIT(ROUND("Kubikasi CM3"/1000000,0.001));`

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
| Table 110 | MODIFY | 1 |
| Table 5740 | MODIFY | 1 |
| Table 5744 | MODIFY | 1 |
| Table 6650 | MODIFY | 1 |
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
  - Evidence: `Codeunit50105.txt:121` — `STBUHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:122` — `STBUHeader.SETFILTER(STBUHeader."No.", DocumentNo);`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:125` — `STBULine.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:126` — `STBULine.SETFILTER(STBULine."No.", STBUHeader."No.");`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN → IF (STBULine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:128-132` — `REPEAT
            CASE STBULine."Source Doc." OF
              STBULine."Source Doc."::"Sales Order":
              BEGIN
                SlsShptHeader.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:134` — `SlsShptHeader.SETFILTER(SlsShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (STBUHeader.FINDFIRST) THEN → IF (SlsShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:139` — `SlsShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:143-145` — `STBULine."Source Doc."::"Purchase Return Order":
              BEGIN
                RetShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:146` — `RetShptHeader.SETFILTER(RetShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (RetShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:150` — `RetShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:154-156` — `STBULine."Source Doc."::"Outbound Transfer":
              BEGIN
                TrnfShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:157` — `TrnfShptHeader.SETFILTER(TrnfShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:161` — `TrnfShptHeader.MODIFY;`
- **record_filter** — IF (TrnfShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:163` — `TrnfHeader.RESET;`
- **record_filter** — IF (TrnfShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:164` — `TrnfHeader.SETFILTER(TrnfHeader."No.", TrnfShptHeader."Transfer Order No.");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN → IF (TrnfHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:168` — `TrnfHeader.MODIFY(TRUE);`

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
| Table 110 | MODIFY | 1 |
| Table 5744 | MODIFY | 1 |
| Table 6650 | MODIFY | 1 |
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
  - Evidence: `Codeunit50105.txt:188` — `STBUHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:189` — `STBUHeader.SETFILTER(STBUHeader."No.", DocumentNo);`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:192` — `STBULine.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:193` — `STBULine.SETFILTER(STBULine."No.", STBUHeader."No.");`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:194` — `STBULine.SETFILTER(STBULine."Nomor DO", DONo);`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN → IF (STBULine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:196-200` — `REPEAT
            CASE STBULine."Source Doc." OF
              STBULine."Source Doc."::"Sales Order":
              BEGIN
                SlsShptHeader.RESET;`
- **record_filter** — IF (STBUHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:201` — `SlsShptHeader.SETFILTER(SlsShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (STBUHeader.FINDFIRST) THEN → IF (SlsShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:205` — `SlsShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:209-211` — `STBULine."Source Doc."::"Purchase Return Order":
              BEGIN
                RetShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:212` — `RetShptHeader.SETFILTER(RetShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (RetShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:216` — `RetShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:220-222` — `STBULine."Source Doc."::"Outbound Transfer":
              BEGIN
                TrnfShptHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:223` — `TrnfShptHeader.SETFILTER(TrnfShptHeader."Shipment No.", STBULine."Nomor DO");`
- **record_write** — IF (TrnfShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50105.txt:227` — `TrnfShptHeader.MODIFY;`

---

## 4. Condition-to-data lineage

### Codeunit 50105.CalcLineKubikasiM3

IF condition: STBULine.FIND('-')
- Source: Codeunit50105.txt:253
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBUHeader.FINDFIRST
- Source: Codeunit50105.txt:267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBULine.FIND('-')) = True
    - Unresolved incoming values: STBUHeader.FINDFIRST
  - Incoming path 2: IF (STBULine.FIND('-')) = False
    - Unresolved incoming values: STBUHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBUHeader."Nomor Polisi" = ''
- Source: Codeunit50105.txt:269
- Table field references:
  - STBUHeader -> Table 50045 (STBU Header).Nomor Polisi [Field 7, Code30]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBULine.FIND('-')) = True -> IF (STBUHeader.FINDFIRST) = True
    - Unresolved incoming values: STBUHeader."Nomor Polisi"
  - Incoming path 2: IF (STBULine.FIND('-')) = False -> IF (STBUHeader.FINDFIRST) = True
    - Unresolved incoming values: STBUHeader."Nomor Polisi"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Kendaraan.FINDFIRST
- Source: Codeunit50105.txt:276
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
- Source: Codeunit50105.txt:279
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
- Source: Codeunit50105.txt:282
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
- Source: Codeunit50105.txt:32
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50105.RegisterTrukJalan

IF condition: STBUHeader.FINDFIRST
- Source: Codeunit50105.txt:50
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: STBUHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBULine.FIND('-')
- Source: Codeunit50105.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsShptHeader.FINDFIRST
- Source: Codeunit50105.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsShptHeader."Truck Status" = SlsShptHeader."Truck Status"::"Belum Jalan"
- Source: Codeunit50105.txt:63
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
- Source: Codeunit50105.txt:75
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
- Source: Codeunit50105.txt:76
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
- Source: Codeunit50105.txt:88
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
- Source: Codeunit50105.txt:89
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
- Source: Codeunit50105.txt:96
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
- Source: Codeunit50105.txt:123
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: STBUHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBULine.FIND('-')
- Source: Codeunit50105.txt:127
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsShptHeader.FINDFIRST
- Source: Codeunit50105.txt:136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RetShptHeader.FINDFIRST
- Source: Codeunit50105.txt:147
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
- Source: Codeunit50105.txt:158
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
- Source: Codeunit50105.txt:165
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
- Source: Codeunit50105.txt:190
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: STBUHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STBULine.FIND('-')
- Source: Codeunit50105.txt:195
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsShptHeader.FINDFIRST
- Source: Codeunit50105.txt:202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = True
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
  - Incoming path 2: IF (STBUHeader.FINDFIRST) = True -> IF (STBULine.FIND('-')) = False
    - Unresolved incoming values: SlsShptHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RetShptHeader.FINDFIRST
- Source: Codeunit50105.txt:213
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
- Source: Codeunit50105.txt:224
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
| Table 110 — Sales Shipment Header | MODIFY | 3 | 1 |
| Table 50045 — STBU Header | MODIFY | 2 | 1 |
| Table 5740 — Transfer Header | MODIFY | 2 | 1 |
| Table 5744 — Transfer Shipment Header | MODIFY | 3 | 1 |
| Table 6650 — Return Shipment Header | MODIFY | 3 | 1 |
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
- CALL edges targeting indexed object nodes (for example Var.RUN) are reported as object_dispatch_targets and are not expanded into guessed procedures.
- Only CALL targets absent from both the procedure and object indexes are classified as unresolved.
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
