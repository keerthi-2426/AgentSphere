
from langgraph.graph import StateGraph, START, END

from agentsphere.orchestrator.state import AgentState

from agentsphere.orchestrator.nodes import (
    research_node,
    analysis_node,
    supervisor_router,
    verification_node,
    report_writer_node,
    report_quality_node,
    human_approval_node,
    report_improvement_node,
    approval_router
)


def build_graph(checkpointer):

    workflow = StateGraph(AgentState)

    # Register nodes
    workflow.add_node("research", research_node)
    workflow.add_node("analysis", analysis_node)
    workflow.add_node("verification", verification_node)
    workflow.add_node("human_approval", human_approval_node)
    workflow.add_node("report_writer", report_writer_node)
    workflow.add_node("report_quality", report_quality_node)
    workflow.add_node("report_improvement", report_improvement_node)

    # Main workflow
    workflow.add_edge(START, "research")
    workflow.add_edge("research", "analysis")
    workflow.add_edge("analysis", "verification")

    # Verification routing
    workflow.add_conditional_edges(
        "verification",
        supervisor_router,
        {
            "analysis": "analysis",
            "report_writer": "human_approval"
        }
    )

    # Human approval routing
    workflow.add_conditional_edges(
        "human_approval",
        approval_router,
        {
            "report_writer": "report_writer",
            "analysis": "analysis",
            "end": END
        }
    )

    # Report generation and quality checking
    workflow.add_edge("report_writer", "report_quality")
    workflow.add_edge("report_quality", "report_improvement")
    workflow.add_edge("report_improvement", END)

    return workflow.compile(checkpointer=checkpointer)
