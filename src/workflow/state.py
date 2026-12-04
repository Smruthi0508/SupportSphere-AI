from typing import TypedDict


class SupportState(TypedDict):
    customer_query: str
    retrieved_context: str
    warranty_findings: str
    agent_result: str
    review_report: str
    validation: dict
    approval_required: bool
    approval_decision: str
    status: str
    approved_response: str