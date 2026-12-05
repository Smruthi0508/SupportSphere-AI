
import re


def normalize_filename(filename):
    return re.sub(r"[^a-z0-9]", "", filename.lower())


def validate_policy_response(response, customer_query, retrieved_context=""):
    response_text = str(response).lower()
    query_text = str(customer_query).lower()
    context_text = str(retrieved_context).lower()

    issues = []

    refund_requested = "refund" in query_text
    purchase_is_over_30_days = bool(
        re.search(r"\b(?:31|[3-9]\d|[1-9]\d{2,})\s*days?\b", query_text)
    )

    # -----------------------------------------------------
    # REFUND POLICY VALIDATION
    # -----------------------------------------------------
    if refund_requested and purchase_is_over_30_days:

        if not re.search(r"\b30[\s-]?days?\b", response_text):
            issues.append(
                "Response must explain the standard 30-day refund window."
            )

        supervisor_patterns = [
            r"refund exceptions? require supervisor approval",
            r"supervisor approval is required for refund exceptions?",
            r"refund exceptions? must be approved by a supervisor"
        ]

        if not any(
            re.search(pattern, response_text)
            for pattern in supervisor_patterns
        ):
            issues.append(
                "Response must state that refund exceptions require "
                "supervisor approval."
            )

        guarantee_patterns = [
            r"supervisor approval does not guarantee "
            r"(?:that )?(?:a )?refund",
            r"supervisor approval doesn't guarantee "
            r"(?:that )?(?:a )?refund",
            r"approval does not guarantee "
            r"(?:that )?(?:a )?refund",
            r"approval is not a guarantee of a refund",
            r"approval does not mean a refund will be granted"
        ]

        if not any(
            re.search(pattern, response_text)
            for pattern in guarantee_patterns
        ):
            issues.append(
                "Response must clarify that supervisor approval "
                "does not guarantee a refund."
            )

        refund_promises = [
            "we guarantee a refund",
            "you are guaranteed a refund",
            "you will receive a refund",
            "we will issue your refund",
            "your refund has been approved"
        ]

        if any(phrase in response_text for phrase in refund_promises):
            issues.append(
                "Response must not promise or confirm a refund."
            )

        replacement_promises = [
            "we guarantee a replacement",
            "you are guaranteed a replacement",
            "you will receive a replacement",
            "we will replace your laptop",
            "your replacement has been approved"
        ]

        if any(
            phrase in response_text
            for phrase in replacement_promises
        ):
            issues.append(
                "Response must not promise or confirm a replacement."
            )
        # UNCONFIRMED WARRANTY ELIGIBILITY CLAIMS
    unsupported_warranty_claims = [
        "you are eligible for warranty assistance",
        "you are covered under the warranty",
        "your laptop is covered under warranty",
        "your warranty claim is approved",
        "your warranty eligibility is confirmed"
    ]

    if any(phrase in response_text for phrase in unsupported_warranty_claims):
        issues.append(
            "Response must not claim confirmed warranty eligibility "
            "when the policy only allows customers to request warranty assistance."
        )
    # -----------------------------------------------------
    # WARRANTY AND REPAIR ELIGIBILITY VALIDATION
    # -----------------------------------------------------
    laptop_issue = (
        "laptop" in query_text
        and any(term in query_text for term in [
            "warranty",
            "stopped working",
            "not working",
            "not turn on",
            "does not turn on",
            "defective",
            "defect"
        ])
    )

    if laptop_issue and "one-year warranty" in context_text:

        warranty_patterns = [
            r"one[- ]year warranty",
            r"1[- ]year warranty"
        ]

        if not any(
            re.search(pattern, response_text)
            for pattern in warranty_patterns
        ):
            issues.append(
                "Response must explain the one-year laptop warranty."
            )

        repair_assessment_patterns = [
            r"repair eligibility must be assessed",
            r"eligibility for repair must be assessed",
            r"assess(?:ed|ment of) (?:the )?repair eligibility",
            r"repair must be assessed before"
        ]

        if not any(
            re.search(pattern, response_text)
            for pattern in repair_assessment_patterns
        ):
            issues.append(
                "Response must explain that repair eligibility "
                "must be assessed before confirming a repair."
            )

    # -----------------------------------------------------
    # UNAUTHORIZED REPAIR PROMISES
    # -----------------------------------------------------
    repair_promises = [
        "we will repair your laptop",
        "we will repair the product",
        "your laptop will be repaired",
        "your product will be repaired",
        "your repair has been approved"
    ]

    if any(phrase in response_text for phrase in repair_promises):
        issues.append(
            "Response must not promise or confirm an unauthorized repair."
        )

    # -----------------------------------------------------
    # UNSUPPORTED FOLLOW-UP COMMITMENTS
    # -----------------------------------------------------
    unsupported_commitments = [
        "we will contact you shortly",
        "we will be in touch with you shortly",
        "please wait for further instructions from our supervisor",
        "we will review your request and respond with a decision as soon as possible",
        "we will process your request as soon as possible",
        "we will notify you of the next steps",
        "we will update you shortly",
        "you will receive an update soon",
        "we will provide an update as soon as possible",
        "we recommend that you contact our technical support team",
        "contact our technical support team",
        "we will provide you with an update as soon as possible",
"we will provide an update soon",
"we will get back to you as soon as possible",
"we will update you as soon as possible",
"we will inform you of the decision",
"we will notify you once the review is complete",
"we will contact you after the supervisor review",
    ]

    for phrase in unsupported_commitments:
        if phrase in response_text and phrase not in context_text:
            issues.append(
                "Response contains an unsupported customer follow-up "
                "commitment."
            )
            break
         # INTERNAL ANALYSIS LEAKAGE
    internal_note_patterns = [
        "this response strictly adheres",
        "this response follows the supplied company policy",
        "deterministic policy validation",
        "internal analysis:",
        "reviewer comments:"
    ]

    if any(phrase in response_text for phrase in internal_note_patterns):
        issues.append(
            "Customer response contains internal analysis or system commentary."
        )
    # -----------------------------------------------------
    # PLACEHOLDER DETECTION
    # -----------------------------------------------------
    placeholder_patterns = [
        r"\[your name\]",
        r"\[your support team\]",
        r"\[company name\]",
        r"\[customer name\]",
        r"\[your company\]",
        r"\[company\]",
r"\[company name\]",
r"\[business name\]",
r"\[support agent\]",
r"\[agent name\]",
    ]

    for pattern in placeholder_patterns:
        if re.search(pattern, response_text):
            issues.append(
                "Customer response contains an unresolved placeholder."
            )
            break

    # -----------------------------------------------------
    # SOURCE FILENAME VALIDATION
    # -----------------------------------------------------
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

    # -----------------------------------------------------
    # PAGE NUMBER VALIDATION
    # -----------------------------------------------------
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

    # -----------------------------------------------------
    # SECTION NUMBER VALIDATION
    # -----------------------------------------------------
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

    # -----------------------------------------------------
    # FINAL VALIDATION RESULT
    # -----------------------------------------------------
    return {
        "valid": len(issues) == 0,
        "issues": issues
    }
