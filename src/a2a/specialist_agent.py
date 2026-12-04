
class WarrantySpecialistAgent:
    """Specialist agent for warranty-related customer queries."""

    async def invoke(self, user_request: str) -> str:
        request = user_request.strip()

        if not request:
            return "No customer request or policy context was provided."

        # Extract the policy context supplied by the main support system.
        sections = request.split("\n\n")

        relevant_sections = [
            section.strip()
            for section in sections
            if any(
                keyword in section.lower()
                for keyword in ["warranty", "defect", "repair"]
            )
        ]

        if not relevant_sections:
            return (
                "No relevant warranty policy evidence was found. "
                "Please refer the query to the main support team."
            )

        findings = "\n\n".join(relevant_sections)

        return (
            "WARRANTY SPECIALIST FINDINGS:\n\n"
            f"{findings}\n\n"
            "IMPORTANT: These findings summarize the supplied policy "
            "information. They do not confirm warranty eligibility "
            "or guarantee a repair, replacement, or refund."
        )
