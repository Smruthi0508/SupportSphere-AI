
import asyncio

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt

from src.workflow.state import SupportState
from src.rag.retriever import retrieve_context
from src.agents.support_crew import run_support_crew
from src.workflow.approval import process_human_decision
from src.a2a.specialist_client import request_warranty_assessment
from src.integrations.n8n_client import send_to_n8n


def retrieve_policy(state: SupportState):
    context = retrieve_context(state["customer_query"])

    return {
        "retrieved_context": context
    }


def run_warranty_specialist(state: SupportState):
    query = state["customer_query"].lower()

    warranty_keywords = [
        "warranty",
        "defective",
        "defect",
        "broken",
        "not working",
        "repair",
        "laptop"
    ]

    if not any(keyword in query for keyword in warranty_keywords):
        return {
            "warranty_findings": (
                "Warranty specialist consultation not required."
            )
        }

    findings = asyncio.run(
        request_warranty_assessment(
            state["retrieved_context"]
        )
    )

    print("\n--- A2A SPECIALIST FINDINGS ---")
    print(findings)

    return {
        "warranty_findings": findings
    }


def run_agents(state: SupportState):
    result = run_support_crew(
        state["customer_query"],
        state["retrieved_context"],
        state["warranty_findings"]
    )

    return {
        "agent_result": result["agent_result"],
        "review_report": result["review_report"],
        "validation": result["validation"],
        "approval_required": result["approval_required"],
        "status": result["status"]
    }


def check_validation(state: SupportState):
    validation = state.get("validation") or {}

    if validation.get("valid") and state.get("approval_required"):
        return "human_approval"

    return "validation_failed"


def validation_failed(state: SupportState):
    print("\n--- VALIDATION FAILED ---")

    for issue in (state.get("validation") or {}).get("issues", []):
        print("ISSUE:", issue)

    return {
        "status": "VALIDATION_FAILED",
        "approval_required": False,
        "approval_decision": "",
        "approved_response": ""
    }


def human_approval(state: SupportState):
    # LangGraph pauses here until a supervisor responds.
    decision = interrupt({
        "message": "Supervisor approval required.",
        "customer_query": state["customer_query"],
        "customer_response": state["agent_result"],
        "validation": state["validation"],
        "review_report": state["review_report"]
    })

    result = process_human_decision(
        decision,
        state["agent_result"]
    )

    email_sent = False

    if result["status"] == "APPROVED":
        email_sent = send_to_n8n(
            state["customer_query"],
            result["approved_response"]
        )

        if email_sent:
            print("Approved response email sent successfully.")
        else:
            print(
                "WARNING: Approved response email could not be sent."
            )

    return {
        "approval_decision": decision,
        "status": result["status"],
        "approved_response": result["approved_response"],
        "approval_required": False
    }


def build_support_graph():
    workflow = StateGraph(SupportState)

    workflow.add_node("retrieve_policy", retrieve_policy)
    workflow.add_node(
        "run_warranty_specialist",
        run_warranty_specialist
    )
    workflow.add_node("run_agents", run_agents)
    workflow.add_node("validation_failed", validation_failed)
    workflow.add_node("human_approval", human_approval)

    workflow.add_edge(START, "retrieve_policy")

    workflow.add_edge(
        "retrieve_policy",
        "run_warranty_specialist"
    )

    workflow.add_edge(
        "run_warranty_specialist",
        "run_agents"
    )

    workflow.add_conditional_edges(
        "run_agents",
        check_validation,
        {
            "human_approval": "human_approval",
            "validation_failed": "validation_failed"
        }
    )

    workflow.add_edge("validation_failed", END)
    workflow.add_edge("human_approval", END)

    memory = MemorySaver()

    return workflow.compile(checkpointer=memory)
