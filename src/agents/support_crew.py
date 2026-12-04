
from src.utils.policy_validator import validate_policy_response
from crewai import Crew, Task, Process

from src.agents.classifier import create_classifier_agent
from src.agents.support_specialist import create_support_specialist_agent
from src.agents.policy_reviewer import create_policy_reviewer_agent


def run_support_crew(customer_query, retrieved_context, warranty_findings=""):
    classifier = create_classifier_agent()
    specialist = create_support_specialist_agent()
    reviewer = create_policy_reviewer_agent()

    classify_task = Task(
        description=(
            f"Classify this customer query: {customer_query}. "
            "Identify its category, intent, and urgency."
        ),
        expected_output="Issue category, customer intent, and priority.",
        agent=classifier
    )

    support_task = Task(
         description=(
    f"Answer this customer query: {customer_query}\n\n"
    f"Use ONLY the following retrieved company information:\n"
    f"{retrieved_context}\n\n"
    f"A2A WARRANTY SPECIALIST FINDINGS:\n"
f"{warranty_findings}\n\n"
"Use these specialist findings as supporting analysis only. "
"The original retrieved policy context remains the source of truth. "
"Do not treat specialist findings as authorization for a refund, "
"replacement, or repair.\n\n"
    "Rules:\n"
    "- Explain that the standard refund eligibility window is 30 days.\n"
    "- If the purchase was made after 30 days, explain that it is outside "
    "the standard refund window.\n"
    "- Explicitly state that refund exceptions require supervisor approval.\n"
    "- Explain that supervisor approval does not guarantee a refund.\n"
    "- Laptops include a one-year warranty from the purchase date.\n"
    "- Defective products may qualify for repair, subject to assessment.\n"
    "- Do not promise a refund, replacement, or repair.\n"
    "- Do not invent warranty procedures or required documents.\n"
    "- Cite only the actual source filename and page supplied in the context.\n"
    "- Do not invent section numbers.\n\n"
    "Return ONLY the customer-facing response. Do not include a compliance "
    "review, classification, internal analysis, or next-steps report."
),

        expected_output=(
            "A customer response based only on the supplied policies, "
            "with accurate source information."
        ),
        agent=specialist
    )

    review_task = Task(
        description=(
            f"Review the proposed response to this query: {customer_query}\n\n"
            f"Check it against the original policy context:\n"
            f"{retrieved_context}\n\n"
            "The context explicitly states that refund exceptions "
            "require supervisor approval. Treat this as an established "
            "policy fact.\n\n"
            "Check the specialist's response for:\n"
            "1. Unsupported promises or policy claims.\n"
            "2. Any mention of replacement, which is not supported.\n"
            "3. Invented filenames, page numbers, or section numbers.\n"
            "4. Incorrect interpretation of the 30-day refund rule.\n"
            "5. Whether supervisor approval is required for a refund "
            "exception.\n\n"
            "Never invent section numbers or citations yourself.\n"
            "Do not claim that a policy is absent when it is explicitly "
            "present in the supplied context.\n"
            "Return a compliance decision, identified issues, "
            "corrections, and human approval recommendation."
        ),
        expected_output=(
            "A compliance review with supported findings, unsupported "
            "claims, required corrections, and approval recommendation."
        ),
        agent=reviewer,
        context=[support_task]
    )

    crew = Crew(
        agents=[classifier, specialist, reviewer],
        tasks=[classify_task, support_task, review_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    customer_response = str(support_task.output.raw)

    review_report = str(review_task.output.raw)

    validation = validate_policy_response(
         customer_response,
         customer_query,
         retrieved_context
)

    print("\n--- DETERMINISTIC POLICY VALIDATION ---")
    print("Valid:", validation["valid"])

    for issue in validation["issues"]:
         print("ISSUE:", issue)

    return {
    "agent_result": customer_response,
"review_report": review_report,
    "validation": validation,
    "approval_required": True,
    "status": "PENDING_HUMAN_REVIEW"
}
