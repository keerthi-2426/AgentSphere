from typing import TypedDict


class ApprovalDecision(TypedDict):
    approved: bool
    feedback: str