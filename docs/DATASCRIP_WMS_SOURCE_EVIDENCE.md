# Datascrip warehouse posting — source-backed business discovery

Evidence: authenticated Railway MCP production run [48466608559](https://github.com/ayabenz/nav2015-agent/actions/runs/48466608559), Stage9 report in artifact `16362614462`. The calls used business names, not preselected NAV object IDs. All observations below are **static source/index evidence**, not proof of executed transactions.

## What “posting order gudang WMS” can mean

The source does not establish one unique WMS order posting route from that phrase alone. The indexed NAV warehouse workflow has **at least two different directions**:

| Direction | Indexed identity | Direct source citation | Verified entrypoint |
|---|---|---|---|
| Outbound shipment | `Codeunit 5763`, `Whse.-Post Shipment` | `datascrip.zip!/codeunit/Codeunit5763.txt:1-110` | `OnRun` copies `WhseShptLine` from `Rec`, invokes `Code`, copies the line back, then invokes `CheckDeptMAS` (lines 16–22). |
| Inbound receipt | `Codeunit 5760`, `Whse.-Post Receipt` | `datascrip.zip!/codeunit/Codeunit5760.txt:1-110` | `OnRun` copies `WhseRcptLine` from `Rec`, invokes `Code`, and copies the line back (lines 16–20). |

The source-backed discovery `warehouse posting` returns **ambiguous** results, including both objects. Outbound shipment uses warehouse shipment line record `7321` and references Sales Header record `36` (shipment source lines 12, 35–39); inbound receipt uses warehouse receipt line record `7317` and references Purchase Header record `38` (receipt source lines 12, 30–35). These are record declarations, not proof of an executed sales/purchase path. Both sources have Datascrip version-list markers and are not inferred from generic NAV documentation.

For the outbound object, `find_nav_direct_callees(target="Whse.-Post Shipment")` returned two direct static indexed CALL targets: `Codeunit 5763.Code` (count 2) and `Codeunit 5763.CheckDeptMAS` (count 1). This matches the source `OnRun` excerpt. Source hash: shipment `a9724f85aca3524ba57260bba549b8a4453752afc9651aad03840d5155dd2d70`; receipt `1b7877ad252590244a46156c23ccbd91024f34b91773eb148d73233f099406ad`.

The broader query `posting order gudang WMS` also surfaced `Codeunit 1012.Code` via an indexed static CALL to `Codeunit 1012.PostWhseJnlLine`. This is **not sufficient evidence** that Codeunit 1012 is the WMS order entrypoint, nor that the shipment or receipt path was invoked. It must not be selected automatically as the definitive workflow.

## Reproducible MCP steps

1. `discover_nav_entrypoint_candidates(company="datascrip", query="warehouse posting")` — enumerate source-indexed candidate directions and inspect ambiguity.
2. `read_nav_object_cal_source(company="datascrip", target="Whse.-Post Shipment", start_line=1, end_line=110)` and corresponding `Whse.-Post Receipt` — verify source and citation.
3. `find_nav_direct_callees(company="datascrip", target="Whse.-Post Shipment")` — inspect static CALL evidence.
4. Once outbound vs inbound and the actual custom WMS order/document are identified, continue with `read_nav_procedure_cal_source` and bounded `trace_nav_recursive_call_graph` using the verified procedure entrypoint. Do not claim dynamic execution from this static evidence.

**Answer boundary:** If “order gudang WMS” means outbound sales warehouse shipment, the source-backed starting point is `Whse.-Post Shipment` (`Codeunit 5763`), with `OnRun -> Code -> CheckDeptMAS` shown by source. If it means inbound receiving, start from `Whse.-Post Receipt` (`Codeunit 5760`), with `OnRun -> Code`. A custom WMS order route or end-to-end NAV transaction remains unproven until its source/document entrypoint and relevant call branches are identified. This is a valid evidence-based ambiguity, not a reason to invent a single workflow.
