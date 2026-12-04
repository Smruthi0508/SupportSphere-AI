
import asyncio

from src.a2a.specialist_client import request_warranty_assessment

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt

from src.workflow.state import SupportState
from src.rag.retriever import retrieve_context
from src.agents.support_crew import run_support_crew
from src.workflow.approval import process_human_decision
from src.integrations.n8n_client import send_to_n8n

def retrieve_policy(state: SupportState):
    context = retrieve_context(state["customer_query"])

    return {
        "retrieved_context": context
    }


def run_warranty_specialist(state: SupportState):
    """
    Consult the Warranty Specialist through A2A
    when the customer query involves warranty or defects.
    """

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
    if state["validation"]["valid"]:
        return "human_approval"

    return "rejected"


def human_approval(state: SupportState):
    decision = interrupt({
        "message": "Supervisor approval required.",
        "customer_response": state["agent_result"]
    })

    result = process_human_decision(
        decision,
        state["agent_result"]
    )

    if result["status"] == "APPROVED":
        email_sent = send_to_n8n(
            state["customer_query"],
            result["approved_response"]
        )

        if email_sent:
            print("Approved response email sent successfully.")
        else:
            print("Warning: Approved response email could not be sent.")

    return {
        "approval_decision": decision,
        "status": result["status"],
        "approved_response": result["approved_response"]
    }

def build_support_graph():
    workflow = StateGraph(SupportState)

    workflow.add_node("retrieve_policy", retrieve_policy)
    workflow.add_node(
        "run_warranty_specialist",
        run_warranty_specialist
    )
    workflow.add_node("run_agents", run_agents)
    workflow.add_node("human_approval", human_approval)

    workflow.add_edge(START, "retrieve_policy")

    # Correct sequential execution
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
            "rejected": END
        }
    )

    workflow.add_edge("human_approval", END)

    memory = MemorySaver()

    return workflow.compile(checkpointer=memory)
