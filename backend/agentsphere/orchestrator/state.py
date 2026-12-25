
from typing import TypedDict, NotRequired, Any


class AgentState(TypedDict):

    # User input
    topic: str

    # Research Agent output
    research: NotRequired[str]
    sources: NotRequired[list[dict[str, Any]]]
    relevant_findings: NotRequired[str]

    # Analysis Agent output
    analysis: NotRequired[str]

    # Verification Agent output
    verification: NotRequired[str]
    verification_status: NotRequired[str]
    quality_check: NotRequired[dict[str, Any]]
    quality_status: NotRequired[str]

    # Report Writer output
    final_report: NotRequired[str]

    # Revision management
    revision_count: NotRequired[int]
    feedback: NotRequired[str]

    # Human approval
    approved: NotRequired[bool]
    improvement_status: NotRequired[str]
    