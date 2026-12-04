def process_human_decision(decision, customer_response):
    decision = decision.strip().lower()

    if decision == "approve":
        return {
            "status": "APPROVED",
            "approved_response": customer_response,
            "message": "Response approved by supervisor."
        }

    elif decision == "reject":
        return {
            "status": "REJECTED",
            "approved_response": None,
            "message": "Response rejected by supervisor."
        }

    else:
        return {
            "status": "INVALID_DECISION",
            "approved_response": None,
            "message": "Please choose approve or reject."
        }