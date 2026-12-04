
from src.utils.policy_validator import validate_policy_response

query = (
    "I purchased a laptop 45 days ago. "
    "It is not working. Can I get a refund?"
)

retrieved_context = """
Source: Billing_and_Refund_Policy.pdf, Page: 1, Section: Section 1: Standard Refund Policy
Customers are eligible for a refund within 30 days.
Refund exceptions require supervisor approval.
Supervisor approval does not guarantee a refund.

Source: Billing_and_Refund_Policy.pdf, Page: 1, Section: Section 2: Warranty Policy
Laptops include a one-year warranty.

Source: Billing_and_Refund_Policy.pdf, Page: 1, Section: Section 3: Defective Product Policy
Defective products may qualify for repair.
"""


tests = [
    (
        "CORRECT SECTION",
        """
        The standard refund window is 30 days.
        Refund exceptions require supervisor approval.
        Supervisor approval does not guarantee a refund.
        See Section 1 of Billing_and_Refund_Policy.pdf, Page 1.
        """
    ),
    (
        "INCORRECT SECTION",
        """
        The standard refund window is 30 days.
        Refund exceptions require supervisor approval.
        Supervisor approval does not guarantee a refund.
        See Section 5 of Billing_and_Refund_Policy.pdf, Page 1.
        """
    ),
    (
        "CORRECT SECTION 2",
        """
        The standard refund window is 30 days.
        Refund exceptions require supervisor approval.
        Supervisor approval does not guarantee a refund.
        The laptop includes a one-year warranty.
        See Section 2 of Billing_and_Refund_Policy.pdf, Page 1.
        """
    ),
    (
        "UNRESOLVED PLACEHOLDER",
        """
        The standard refund window is 30 days.
        Refund exceptions require supervisor approval.
        Supervisor approval does not guarantee a refund.
        See Section 1 of Billing_and_Refund_Policy.pdf, Page 1.

        Sincerely,
        [Your Company] Customer Support
        """
    )
]

for test_name, response in tests:
    result = validate_policy_response(
        response,
        query,
        retrieved_context
    )

    print(f"\n--- {test_name} ---")
    print("Valid:", result["valid"])
    print("Issues:", result["issues"])
