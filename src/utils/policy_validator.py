
import re


def normalize_filename(filename):
    return re.sub(r"[^a-z0-9]", "", filename.lower())


def validate_policy_response(response, customer_query, retrieved_context=""):
    response_text = str(response).lower()
    query_text = str(customer_query).lower()
    context_text = str(retrieved_context).lower()

    issues = []

    refund_requested = "refund" in query_text
    purchase_is_over_30_days = (
        "45 days" in query_text or "45 day" in query_text
    )

    if refund_requested and purchase_is_over_30_days:

        if not re.search(r"\b30[\s-]?days?\b", response_text):
            issues.append(
                "Response must explain the standard 30-day refund window."
            )

        # Check supervisor approval requirement.
        supervisor_approval_present = bool(
            re.search(
                r"refund exceptions? require supervisor approval",
                response_text
            )
            or re.search(
                r"supervisor approval is required for refund exceptions?",
                response_text
            )
            or re.search(
                r"refund exceptions? must be approved by a supervisor",
                response_text
            )
        )

        if not supervisor_approval_present:
            issues.append(
                "Response must state that refund exceptions require supervisor approval."
            )

        # Check that approval does not guarantee a refund.
        no_guarantee_present = bool(
            re.search(
                r"supervisor approval does not guarantee (that )?a refund",
                response_text
            )
            or re.search(
                r"supervisor approval doesn't guarantee a refund",
                response_text
            )
            or re.search(
                r"approval does not guarantee a refund",
                response_text
            )
        )

        if not no_guarantee_present:
            issues.append(
                "Response must clarify that supervisor approval "
                "does not guarantee a refund."
            )

        # Prevent explicit refund promises.
        if any(phrase in response_text for phrase in [
            "we guarantee a refund",
            "you are guaranteed a refund",
            "you will receive a refund"
        ]):
            issues.append("Response must not guarantee a refund.")

        # Prevent explicit replacement promises.
        if any(phrase in response_text for phrase in [
            "we guarantee a replacement",
            "you are guaranteed a replacement",
            "you will receive a replacement"
        ]):
            issues.append("Response must not guarantee a replacement.")

    # Detect unresolved placeholders.
    placeholder_patterns = [
    r"\[your name\]",
    r"\[your support team\]",
    r"\[company name\]",
    r"\[customer name\]",
    r"\[your company\]"
]

    for pattern in placeholder_patterns:
        if re.search(pattern, response_text):
            issues.append(
                "Customer response contains an unresolved placeholder."
            )
            break

    # Verify cited PDF filenames against retrieved context.
    cited_files = re.findall(
        r"\b[\w-]+(?:_[\w-]+)*\.pdf\b",
        response_text
    )

    retrieved_files = re.findall(
        r"[\w -]+\.pdf",
        context_text
    )

    retrieved_normalized = {
        normalize_filename(name.strip())
        for name in retrieved_files
    }

    for filename in cited_files:
        if normalize_filename(filename.strip()) not in retrieved_normalized:
            issues.append(
                f"Unverified source citation: {filename.strip()}"
            )

    # Verify cited page numbers against retrieved context.
    cited_pages = re.findall(
        r"\bpage\s+(\d+)\b",
        response_text
    )

    retrieved_pages = re.findall(
        r"\bpage:\s*(\d+)\b",
        context_text
    )

    available_pages = set(retrieved_pages)

    for page in cited_pages:
        if page not in available_pages:
            issues.append(
                f"Unverified page citation: Page {page}"
            )

    # Verify cited section numbers against retrieved context.
    cited_sections = re.findall(
        r"\bsection\s+(\d+)\b",
        response_text
    )

    retrieved_sections = re.findall(
        r"\bsection:\s*section\s+(\d+):",
        context_text
    )

    available_sections = set(retrieved_sections)

    for section in cited_sections:
        if section not in available_sections:
            issues.append(
                f"Unverified section citation: Section {section}"
            )

    return {
        "valid": len(issues) == 0,
        "issues": issues
    }
