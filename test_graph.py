
from langgraph.types import Command
from src.workflow.graph import build_support_graph

app = build_support_graph()

customer_query = (
    "I purchased a laptop 45 days ago. "
    "It is not working. Can I get a refund?"
)

initial_state = {
    "customer_query": customer_query,
    "retrieved_context": "",
    "warranty_findings": "",
    "agent_result": "",
    "review_report": "",
    "validation": {},
    "approval_required": True,
    "approval_decision": "",
    "status": "STARTED",
    "approved_response": ""
}

config = {
    "configurable": {
        "thread_id": "supportsphere-test-001"
    }
}

print("\n--- RUNNING LANGGRAPH WORKFLOW ---")

# Start workflow. It should pause for supervisor approval.
result = app.invoke(initial_state, config=config)

print("\n--- SUPERVISOR REVIEW REQUIRED ---")
print("Status:", result["status"])
print("Customer response:")
print(result["agent_result"])

# Get supervisor decision.
decision = input("\nEnter decision (approve/reject): ")

# Resume workflow with supervisor decision.
result = app.invoke(
    Command(resume=decision),
    config=config
)

print("\n--- FINAL WORKFLOW RESULT ---")
print("Status:", result["status"])

if result["status"] == "APPROVED":
    print("\n--- APPROVED CUSTOMER RESPONSE ---")
    print(result["approved_response"])

elif result["status"] == "REJECTED":
    print("\nResponse rejected. It will not be sent.")
