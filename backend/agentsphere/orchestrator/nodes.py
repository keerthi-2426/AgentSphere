
from agentsphere.agents.research_agent import create_research_agent
from agentsphere.agents.analysis_agent import create_analysis_agent
from agentsphere.agents.verification_agent import create_verification_agent
from agentsphere.agents.report_writer_agent import create_report_writer_agent
from agentsphere.agents.report_quality_agent import create_report_quality_agent
from agentsphere.agents.report_improvement_agent import create_report_improvement_agent

from langgraph.types import interrupt
from agentsphere.orchestrator.state import AgentState


def extract_text(result):
    if isinstance(result, list):
        return "\n".join(
            item["text"]
            for item in result
            if item.get("type") == "text"
        )
    return str(result)


# 1. RESEARCH NODE
def research_node(state: AgentState):
    research_agent = create_research_agent()
    result = research_agent(state["topic"])

    sources = result.get("sources", [])

    print("\n===== RESEARCH AGENT =====")
    print("Sources retrieved:", len(sources))

    if not sources:
        raise ValueError(
            "Research failed: No sources retrieved from Tavily. "
            "Cannot continue without research evidence."
        )

    return {
        "research": extract_text(result["research_report"]),
        "sources": sources,
        "relevant_findings": extract_text(result["relevant_findings"])
    }


# 2. ANALYSIS NODE
def analysis_node(state: AgentState):
    analysis_agent = create_analysis_agent()

    feedback = state.get("feedback", "")
    previous_analysis = state.get("analysis", "")

    result = analysis_agent(
        state["research"],
        previous_analysis,
        feedback
    )

    revision_count = state.get("revision_count", 0)

    if feedback or state.get("verification_status") == "needs_revision":
        revision_count += 1

    print("\n===== ANALYSIS AGENT =====")

    return {
        "analysis": extract_text(result),
        "revision_count": revision_count,
        "feedback": ""
    }



# 3. VERIFICATION NODE
def verification_node(state: AgentState):

    sources = state.get("sources", [])

    if not sources:
        raise ValueError(
            "Verification cannot proceed: No research sources available."
        )

    verification_agent = create_verification_agent()

    result = verification_agent(
        state["research"],
        state["analysis"],
        sources
    )

    result = extract_text(result)

    status_line = next(
        (
            line.strip()
            for line in result.splitlines()
            if line.strip().startswith("VERIFICATION_STATUS:")
        ),
        ""
    )

    status = (
        "passed"
        if status_line == "VERIFICATION_STATUS: PASSED"
        else "needs_revision"
    )

    print("\n===== VERIFICATION NODE =====")
    print(f"Sources checked: {len(sources)}")
    print(f"Verification: {status}")

    return {
        "verification": result,
        "verification_status": status
    }


# 4. REPORT WRITER NODE
def report_writer_node(state: AgentState):
    report_writer_agent = create_report_writer_agent()

    result = report_writer_agent(
        state["research"],
        state["analysis"],
        state["verification"]
    )

    print("\n===== REPORT WRITER =====")

    return {
        "final_report": extract_text(result)
    }


# 5. REPORT QUALITY NODE
def report_quality_node(state: AgentState):
    quality_agent = create_report_quality_agent()

    report = state["final_report"]
    result = quality_agent(report)

    issue_categories = [
        "spelling_errors",
        "grammar_issues",
        "missing_sections",
        "citation_issues",
        "duplicate_content"
    ]

    has_issues = any(
        result.get(category, [])
        for category in issue_categories
    )

    quality_status = "needs_improvement" if has_issues else "passed"

    print("\n===== REPORT QUALITY CHECKER =====")
    print("Quality Status:", quality_status)
    print("Overall Summary:", result.get("overall_summary", ""))

    return {
        "quality_check": result,
        "quality_status": quality_status
    }


# 6. SUPERVISOR ROUTER
def supervisor_router(state: AgentState):
    verification_status = state.get("verification_status", "")
    revision_count = state.get("revision_count", 0)

    print("\n===== SUPERVISOR DECISION =====")
    print("Verification:", verification_status)
    print("Revision Count:", revision_count)

    if verification_status == "needs_revision" and revision_count < 2:
        print("Decision: Send back to Analysis Agent")
        return "analysis"

    print("Decision: Send to Human Approval")
    return "report_writer"


# 7. HUMAN APPROVAL NODE
def human_approval_node(state: AgentState):
    decision = interrupt({
        "message": "Human approval required",
        "verification": state["verification"]
    })

    if decision["approved"]:
        return {
            "approved": True,
            "feedback": ""
        }

    return {
        "approved": False,
        "feedback": decision.get("feedback", "")
    }


# 8. APPROVAL ROUTER
def approval_router(state: AgentState):

    approved = state.get("approved", False)
    revision_count = state.get("revision_count", 0)

    if approved:
        print("\nSupervisor: Approval received.")
        return "report_writer"

    if revision_count < 2:
        print("\nSupervisor: Human rejected the report.")
        print("Sending feedback to Analysis Agent.")
        return "analysis"

    print("\nSupervisor: Maximum revision limit reached.")
    print("Workflow stopped.")

    return "end"


# REPORT IMPROVEMENT NODE
def report_improvement_node(state: AgentState):

    improvement_agent = create_report_improvement_agent()

    report = state["final_report"]
    quality_feedback = state.get("quality_check", {})
    sources = state.get("sources", [])

    print("\n===== REPORT IMPROVEMENT AGENT =====")

    result = improvement_agent(
        report,
        quality_feedback,
        sources
    )

    improved_report = extract_text(result)

    if not improved_report.strip():
        raise ValueError("Report Improvement Agent returned an empty report.")

    print("Report improvement completed.")

    return {
        "final_report": improved_report,
        "improvement_status": "completed"
    }


    return "end"
