
from src.rag.retriever import retrieve_context
from src.agents.support_crew import run_support_crew
from src.workflow.approval import process_human_decision

customer_query = (
    "I purchased a laptop 45 days ago. "
    "It is not working. Can I get a refund?"
)

print("\n--- RETRIEVING POLICY CONTEXT ---")
retrieved_context = retrieve_context(customer_query)
print(retrieved_context)

print("\n--- RUNNING SUPPORT CREW ---")
result = run_support_crew(customer_query, retrieved_context)

print("\n--- POLICY VALIDATION ---")
print(result["validation"])

if not result["validation"]["valid"]:
    print("\nResponse failed policy validation.")
    print("It cannot proceed to human approval.")
    raise SystemExit(1)

customer_response = result["agent_result"]

print("\n--- RESPONSE FOR SUPERVISOR REVIEW ---")
print(customer_response)

print("\n--- HUMAN APPROVAL ---")
decision = input("Enter decision (approve/reject): ")

approval_result = process_human_decision(
    decision,
    customer_response
)

print("\n--- APPROVAL RESULT ---")
print(approval_result["status"])
print(approval_result["message"])

if approval_result["status"] == "APPROVED":
    print("\n--- APPROVED CUSTOMER RESPONSE ---")
    print(approval_result["approved_response"])

elif approval_result["status"] == "REJECTED":
    print("\nResponse rejected. It will not be sent to the customer.")
