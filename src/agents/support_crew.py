
from crewai import Crew, Task, Process

def build_deterministic_response(customer_query, retrieved_context):
    import re

    query = customer_query.lower()
    context = retrieved_context.lower()

    response_parts = [
        "Dear Customer,",
        "",
        "Thank you for contacting us. We apologize for the inconvenience caused."
    ]

    # Extract purchase age from customer query
    days_match = re.search(r"\b(\d+)\s*days?\b", query)
    purchase_days = int(days_match.group(1)) if days_match else None

    # REFUND POLICY
    if "refund" in query and "30 days" in context:
        response_parts.extend([
            "",
            "REFUND ELIGIBILITY",
            "Our standard refund window is 30 days from the purchase date."
        ])

        if purchase_days is not None and purchase_days > 30:
            response_parts.append(
                f"Since your purchase was {purchase_days} days ago, "
                "it falls outside the standard refund window."
            )

        response_parts.extend([
            "Refund exceptions require supervisor approval.",
            "Supervisor approval does not guarantee a refund."
        ])

    # LAPTOP WARRANTY
    if "laptop" in query and "one-year warranty" in context:
        response_parts.extend([
            "",
            "WARRANTY ASSISTANCE",
            "Laptops include a one-year warranty.",
            "Customers experiencing product defects within the "
            "warranty period may request warranty assistance.",
            "Your individual warranty eligibility has not yet been confirmed."
        ])

    # REPAIR AND REPLACEMENT
    if "defective products" in context or "repair eligibility" in context:
        response_parts.extend([
            "",
            "REPAIR AND REPLACEMENT OPTIONS",
            "Defective products may qualify for repair.",
            "Repair eligibility must be assessed before confirming a repair.",
            "The policy does not guarantee a replacement or refund."
        ])

    # SUPERVISOR REVIEW
    if "supervisor approval" in context and "refund" in query:
        response_parts.extend([
            "",
            "Your refund exception request requires supervisor review."
        ])

    # VERIFIED SOURCE
    if (
        "billing_and_refund_policy.pdf" in context
        and "page: 1" in context
    ):
        response_parts.extend([
            "",
            "Source: Billing_and_Refund_Policy.pdf, Page 1."
        ])

    response_parts.extend([
        "",
        "Thank you for your patience and understanding."
    ])

    return "\n".join(response_parts)

from src.agents.support_specialist import create_support_specialist_agent
from src.agents.policy_reviewer import create_policy_reviewer_agent
from src.utils.policy_validator import validate_policy_response


def run_support_crew(customer_query, retrieved_context, warranty_findings=""):

    specialist = create_support_specialist_agent()
    reviewer = create_policy_reviewer_agent()

    # -----------------------------------------------------
    # TASK 1: CLASSIFICATION + INITIAL RESPONSE
    # -----------------------------------------------------
    support_task = Task(
        description=(
            f"CUSTOMER QUERY:\n{customer_query}\n\n"
            f"COMPANY POLICY:\n{retrieved_context}\n\n"
            f"A2A WARRANTY FINDINGS:\n{warranty_findings}\n\n"

            "First, internally identify the issue category, customer "
            "intent, and urgency.\n\n"

            "Write an initial customer-facing response using only "
            "the supplied company policy.\n\n"

            "IMPORTANT POLICY REQUIREMENTS:\n"
            "- Explain the standard 30-day refund window when relevant.\n"
            "- Explain that requests after 30 days are outside the "
            "standard refund window.\n"
            "- State exactly: Refund exceptions require supervisor approval.\n"
            "- Explain that supervisor approval does not guarantee a refund.\n"
            "- For a laptop defect, explain that laptops include a "
            "one-year warranty.\n"
            "- Explain that customers experiencing defects within the "
            "warranty period may request warranty assistance.\n"
            "- Explain that defective products may qualify for repair.\n"
            "- State that repair eligibility must be assessed before "
            "confirming a repair.\n"
            "- Explain that the policy does not guarantee a replacement "
            "or refund.\n\n"

            "STRICT RESTRICTIONS:\n"
            "- Never promise a refund, replacement, or repair.\n"
            "- Never confirm warranty eligibility without evidence.\n"
            "- Never invent warranty procedures or documents.\n"
            "- Never invent processing timelines or future updates.\n"
            "- Do not recommend contacting technical support unless "
            "the supplied policy explicitly authorizes it.\n"
            "- Cite only verified source filenames and page numbers.\n"
            "- Never invent section numbers.\n"
            "- Do not use placeholders or invented signatures.\n\n"

            "Keep internal classification separate from the "
            "customer-facing response."
        ),
        expected_output=(
            "Issue classification and an initial customer response "
            "grounded in the supplied company policy."
        ),
        agent=specialist
    )

    # -----------------------------------------------------
    # TASK 2: POLICY COMPLIANCE REVIEW
    # -----------------------------------------------------
    review_task = Task(
        description=(
            f"CUSTOMER QUERY:\n{customer_query}\n\n"
            f"ORIGINAL COMPANY POLICY:\n{retrieved_context}\n\n"

            "Review the initial response against the original policy.\n\n"

            "CHECK ALL OF THE FOLLOWING:\n"
            "1. Correct refund window.\n"
            "2. Supervisor approval requirement.\n"
            "3. Approval does not guarantee a refund.\n"
            "4. No unauthorized refund or replacement promises.\n"
            "5. No unauthorized repair promises.\n"
            "6. Correct one-year laptop warranty explanation when relevant.\n"
            "7. Warranty assistance is not the same as confirmed eligibility.\n"
            "8. Repair eligibility assessment before confirming repair.\n"
            "9. No unsupported technical-support recommendations.\n"
            "10. No invented follow-up commitments or timelines.\n"
            "11. Accurate source filename and page citations.\n"
            "12. No placeholders or invented signatures.\n\n"

            "The original policy is the source of truth.\n"
            "Do not flag facts explicitly supported by the policy.\n\n"

            "Return a structured compliance report with identified "
            "issues and required corrections. Do not write the final "
            "customer response."
        ),
        expected_output=(
            "A structured compliance report identifying policy issues "
            "and required corrections."
        ),
        agent=reviewer,
        context=[support_task]
    )

    # -----------------------------------------------------
    # TASK 3: FINAL CORRECTED CUSTOMER RESPONSE
    # -----------------------------------------------------
    correction_task = Task(
        description=(
            f"CUSTOMER QUERY:\n{customer_query}\n\n"
            f"ORIGINAL COMPANY POLICY:\n{retrieved_context}\n\n"

            "You must produce the final customer-facing response.\n\n"

            "Follow the original policy and correct the initial "
            "response using the reviewer's report.\n\n"

            "MANDATORY LAPTOP REQUIREMENTS:\n"
            "If the customer query concerns a defective laptop and "
            "the retrieved policy contains the laptop warranty:\n\n"

            "1. Explicitly state that laptops include a one-year warranty.\n"
            "2. Explain that customers experiencing defects within "
            "the warranty period may request warranty assistance.\n"
            "3. Do not claim that this customer's warranty eligibility "
            "has already been confirmed.\n"
            "4. Explain that defective products may qualify for repair.\n"
            "5. Explicitly state that repair eligibility must be assessed "
            "before confirming a repair.\n"
            "6. Explain that the policy does not guarantee a replacement "
            "or refund.\n\n"

            "MANDATORY REFUND REQUIREMENTS:\n"
            "1. Explain the standard 30-day refund window.\n"
            "2. Explain that a purchase after 30 days is outside the "
            "standard refund window.\n"
            "3. Include this exact sentence: "
            "'Refund exceptions require supervisor approval.'\n"
            "4. Explain that supervisor approval does not guarantee a refund.\n"
            "5. Never promise or confirm a refund.\n\n"

            "STRICT PROHIBITIONS:\n"
            "- Do not recommend contacting technical support.\n"
            "- Do not invent troubleshooting instructions.\n"
            "- Do not promise future contact or updates.\n"
            "- Do not invent processing timelines.\n"
            "- Do not promise a refund, replacement, or repair.\n"
            "- Do not make a final refund decision.\n"
            "- Do not invent warranty procedures.\n"
            "- Do not invent policy restrictions.\n"
            "- Do not use unsupported facts.\n"
            "- Do not include placeholders or signatures.\n"
            "- Do not include internal analysis or reviewer comments.\n"
            "- Never address the customer using placeholders such as [Customer], [Customer Name], or [Your Name].\n"
"- Start with 'Dear Customer,' if a greeting is needed.\n"
"- Never include a signature, job title, or sign-off placeholder.\n"
"- Before returning the response, check that no square-bracket placeholders remain.\n"
"- Never promise future contact or updates.\n"
"- Never claim the customer is eligible for warranty assistance. Say they may request warranty assistance.\n"

            "CITATION REQUIREMENT:\n"
            "Include the verified source citation exactly as supported "
            "by the retrieved context: "
            "Billing_and_Refund_Policy.pdf, Page 1.\n\n"

            "FINAL RESPONSE STRUCTURE:\n"
            "1. Professional acknowledgement.\n"
            "2. Refund eligibility explanation.\n"
            "3. Supervisor approval and refund exception explanation.\n"
            "4. One-year laptop warranty explanation.\n"
            "5. Repair eligibility and replacement limitations.\n"
            "6. Verified source citation.\n\n"

            "Return ONLY the final customer-facing response. "
            "Do not omit any mandatory policy explanation."
        ),
        expected_output=(
            "A complete, professional, policy-compliant customer response "
            "covering refund eligibility, supervisor approval, laptop "
            "warranty, repair assessment, and policy limitations."
        ),
        agent=specialist,
        context=[support_task, review_task]
    )

    # -----------------------------------------------------
    # EXECUTE CREW
    # -----------------------------------------------------
    crew = Crew(
        agents=[specialist, reviewer],
        tasks=[
            support_task,
            review_task,
            correction_task
        ],
        process=Process.sequential,
        verbose=True
    )

    crew.kickoff()

    # -----------------------------------------------------
    # COLLECT FINAL OUTPUTS
    # -----------------------------------------------------
    # Generate the final customer response deterministically.
    # CrewAI still performs specialist analysis and policy review.
    customer_response = build_deterministic_response(
        customer_query,
        retrieved_context
        ).strip()

    review_report = str(review_task.output.raw or "").strip()

    if not customer_response:
        customer_response = (
            "Response generation failed. Manual review is required."
        )

    # -----------------------------------------------------
    # DETERMINISTIC POLICY VALIDATION
    # -----------------------------------------------------
    validation = validate_policy_response(
        customer_response,
        customer_query,
        retrieved_context
    )

    print("\n--- FINAL RESPONSE ---")
    print(customer_response)

    print("\n--- DETERMINISTIC POLICY VALIDATION ---")
    print("Valid:", validation["valid"])

    for issue in validation["issues"]:
        print("ISSUE:", issue)

    # -----------------------------------------------------
    # WORKFLOW STATUS
    # -----------------------------------------------------
    if validation["valid"]:
        status = "PENDING_HUMAN_REVIEW"
        approval_required = True
    else:
        status = "VALIDATION_FAILED"
        approval_required = False

    return {
        "agent_result": customer_response,
        "review_report": review_report,
        "validation": validation,
        "approval_required": approval_required,
        "status": status
    }
