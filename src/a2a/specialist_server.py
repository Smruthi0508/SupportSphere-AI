
import uvicorn
from fastapi import FastAPI

from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes import (
    add_a2a_routes_to_fastapi,
    create_agent_card_routes,
    create_jsonrpc_routes,
)
from a2a.server.tasks import InMemoryTaskStore

from a2a.types import (
    AgentCard,
    AgentCapabilities,
    AgentSkill,
    AgentInterface,
)

from src.a2a.specialist_executor import WarrantySpecialistExecutor


def main():

    agent_card = AgentCard(
        name="Warranty Specialist",
        description=(
            "A specialist service that retrieves and summarizes "
            "warranty and defective-product policy evidence."
        ),
        supported_interfaces=[
            AgentInterface(
                url="http://127.0.0.1:9999",
                protocol_binding="JSONRPC",
                protocol_version="1.0",
            )
        ],
        version="1.0.0",
        capabilities=AgentCapabilities(
            streaming=False,
            push_notifications=False,
        ),
        default_input_modes=["text/plain"],
        default_output_modes=["text/plain"],
        skills=[
            AgentSkill(
                id="warranty_assessment",
                name="Warranty Policy Assessment",
                description=(
                    "Finds relevant warranty, defect, and repair "
                    "information from supplied policy context."
                ),
                tags=["warranty", "defective-products", "repair"],
                examples=[
                    "Check warranty policy for a defective laptop."
                ],
                input_modes=["text/plain"],
                output_modes=["text/plain"],
            )
        ],
    )

    request_handler = DefaultRequestHandler(
        agent_executor=WarrantySpecialistExecutor(),
        task_store=InMemoryTaskStore(),
        agent_card=agent_card,
    )

    app = FastAPI()

    add_a2a_routes_to_fastapi(
        app,
        agent_card_routes=create_agent_card_routes(agent_card),
        jsonrpc_routes=create_jsonrpc_routes(
            request_handler,
            rpc_url="/",
        ),
    )

    print("Starting Warranty Specialist A2A server...")
    print("Address: http://127.0.0.1:9999")

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=9999,
    )


if __name__ == "__main__":
    main()
