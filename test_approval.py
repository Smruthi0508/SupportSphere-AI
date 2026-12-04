
from src.workflow.approval import process_human_decision

customer_response = (
    "Your refund exception request will be escalated "
    "to a supervisor for review."
)

# Test approval
approved = process_human_decision("approve", customer_response)
print("\n--- APPROVAL TEST ---")
print(approved)

# Test rejection
rejected = process_human_decision("reject", customer_response)
print("\n--- REJECTION TEST ---")
print(rejected)

# Test invalid decision
invalid = process_human_decision("maybe", customer_response)
print("\n--- INVALID DECISION TEST ---")
print(invalid)