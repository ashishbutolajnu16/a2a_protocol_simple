import uvicorn
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCapabilities, AgentCard, AgentInterface, AgentSkill
from starlette.applications import Starlette

from agent_executor import GreetingAgentExecutor


def main():
    skill = AgentSkill(
        id="hello_world",
        name="Greet",
        description="Return a greetings",
        tags=["greetings", "hello", "world"],
        examples=["hi", "hello", "Hey"]
    )

    # we have single agent card for now
    agent_card = AgentCard(
        name="Greeting Agent",
        description="A simple agent that sends greetings",
        supported_interfaces=[
            AgentInterface(
                url="http://localhost:9999",
                protocol_binding="JSONRPC",
                protocol_version="1.0",
            )
        ],
        default_input_modes=["text"],
        default_output_modes=["text"],
        skills=[skill],
        version="1.0.0",
        capabilities=AgentCapabilities(),
    )

    request_handlers = DefaultRequestHandler(
        agent_executor=GreetingAgentExecutor(),
        task_store=InMemoryTaskStore(),
        agent_card=agent_card
    )

    server = Starlette(
        routes=[
            *create_agent_card_routes(agent_card),
            *create_jsonrpc_routes(request_handlers, rpc_url="/"),
        ]
    )
    
    uvicorn.run(server, host="0.0.0.0", port=9999)

if __name__ == "__main__":
    main()
   