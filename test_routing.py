
from src.workflow.graph import check_validation

# Test 1: Invalid response
invalid_state = {
    "validation": {
        "valid": False,
        "issues": ["Unverified section citation: Section 5"]
    }
}

# Test 2: Valid response
valid_state = {
    "validation": {
        "valid": True,
        "issues": []
    }
}

print("\n--- INVALID RESPONSE ROUTING ---")
print("Route:", check_validation(invalid_state))

print("\n--- VALID RESPONSE ROUTING ---")
print("Route:", check_validation(valid_state))
