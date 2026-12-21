"""Evidence-led debugging agent; diagnoses leads without inventing runtime causes."""
from __future__ import annotations

from .base import AgentContext, AgentResult, AgentTask
from .code_intelligence import CodeIntelligenceAgent


class DebuggingAgent:
    agent_id = "debugging"
    capabilities = (
        "root_cause_investigation", "source_path_investigation", "impact_investigation",
    )

    def __init__(self, code_intelligence: CodeIntelligenceAgent | None = None) -> None:
        self.code_intelligence = code_intelligence or CodeIntelligenceAgent()

    def can_handle(self, task: AgentTask) -> bool:
        return task.task_type == "debugging"

    def execute(self, task: AgentTask, context: AgentContext) -> AgentResult:
        if not task.target:
            return AgentResult(
                self.agent_id, task.task_type, "needs_clarification",
                "A canonical NAV object or procedure is required to investigate the reported issue.",
                limitations=["No source investigation was run because the target is missing."],
            )

        object_target = task.target.split(".", 1)[0]
        requests = [
            {"tool": "inspect_nav_object_structure", "arguments": {"company": context.company,
             "target": object_target, "data_dir": str(context.data_dir)}},
            {"tool": "lookup_nav_object_metadata", "arguments": {"company": context.company,
             "target": object_target, "data_dir": str(context.data_dir)}},
            {"tool": "trace_nav_transitive_callers", "arguments": {"company": context.company,
             "target": task.target, "data_dir": str(context.data_dir)}},
            {"tool": "trace_nav_bounded_call_paths", "arguments": {"company": context.company,
             "target": task.target, "data_dir": str(context.data_dir)}},
        ]
        if "." in task.target:
            requests.extend([
                {"tool": "read_nav_procedure_cal_source", "arguments": {"company": context.company,
                 "target": task.target, "data_dir": str(context.data_dir)}},
                {"tool": "lookup_nav_procedure_metadata", "arguments": {"company": context.company,
                 "target": task.target, "data_dir": str(context.data_dir)}},
                {"tool": "analyze_nav_procedure_conditions", "arguments": {"company": context.company,
                 "target": task.target, "data_dir": str(context.data_dir)}},
            ])
        tools = [item["tool"] for item in requests]
        investigation = self.code_intelligence.execute(
            AgentTask("code_intelligence", task.request, target=task.target,
                      metadata={"tool_requests": requests}),
            context,
        )
        has_evidence = any(
            envelope.get("status") != "error"
            and isinstance(envelope.get("result"), dict)
            and bool(envelope["result"].get("evidence"))
            for envelope in investigation.evidence
        )
        status = "investigated" if has_evidence else "inconclusive"
        return AgentResult(
            agent_id=self.agent_id,
            task_type=task.task_type,
            status=status,
            summary=(
                f"Static investigation completed for {task.target}. Results identify source paths and impact leads; "
                "they do not establish a runtime root cause."
                if has_evidence else
                f"No sufficient indexed evidence was returned for {task.target}; root cause remains undetermined."
            ),
            evidence=investigation.evidence,
            limitations=[
                "Static/indexed analysis cannot establish the actual runtime failure without NAV execution evidence.",
                "Findings are investigation leads, not a confirmed root cause or an applied fix.",
            ],
            metadata={"investigated_target": task.target, "investigation_tools": tools,
                      "root_cause_confirmed": False},
        )
