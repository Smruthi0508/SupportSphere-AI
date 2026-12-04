
import asyncio

from a2a.client import ClientConfig
from a2a.client.client_factory import create_client
from a2a.types import Message, Part, SendMessageRequest


SPECIALIST_URL = "http://127.0.0.1:9999"


async def request_warranty_assessment(policy_context: str) -> str:
    """
    Send retrieved policy context to the Warranty Specialist
    through the A2A protocol and return its findings.
    """

    client = await create_client(
        SPECIALIST_URL,
        client_config=ClientConfig(
            streaming=False,
            polling=False,
            accepted_output_modes=["text/plain"],
        ),
    )

    try:
        # Create the user message containing policy context.
        message = Message(
            message_id="supportsphere-warranty-request",
            role="ROLE_USER",
            parts=[
                Part(
                    text=policy_context,
                    media_type="text/plain",
                )
            ],
        )

        # Create the A2A request.
        request = SendMessageRequest(
            message=message
        )

        response_text = []

        # Send request and collect specialist findings.
        async for response in client.send_message(request):

            if response.HasField("task"):
                task = response.task

                for artifact in task.artifacts:
                    for part in artifact.parts:
                        if part.text:
                            response_text.append(part.text)

        if response_text:
            return "\n\n".join(response_text)

        return "Warranty Specialist returned no findings."

    finally:
        await client.close()


if __name__ == "__main__":

    test_context = (
        "Source: Billing_and_Refund_Policy.pdf\n"
        "Page: 1\n"
        "Section: Section 2: Warranty Policy\n"
        "Laptops include a one-year warranty from the date of purchase.\n\n"
        "Section 3: Defective Product Policy\n"
        "Defective products may qualify for repair, subject to assessment."
    )

    result = asyncio.run(
        request_warranty_assessment(test_context)
    )

    print("\n--- A2A WARRANTY SPECIALIST RESULT ---")
    print(result)
