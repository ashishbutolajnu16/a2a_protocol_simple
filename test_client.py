import uuid

import httpx
from a2a.client import A2ACardResolver, ClientConfig, create_client
from a2a.types import (
    AgentCard,
    Message,
    Part,
    Role,
    SendMessageRequest,
)
from google.protobuf.json_format import MessageToJson

PUBLIC_AGENT_CARD_PATH = "./well-known/agent.json"
BASE_URL = "http://localhost:9999"

async def main() -> None:
    async with httpx.AsyncClient() as httpx_client:
        # Initalize A2ACardResolver
        resolver = A2ACardResolver(
            httpx_client=httpx_client,
            base_url=BASE_URL
        )

        final_agent_card: AgentCard | None = None

        try:
            print(f"Fetching public agent card from {BASE_URL}/{PUBLIC_AGENT_CARD_PATH}")
            _public_card = await resolver.get_agent_card()
            print("Fetched Agent public card")
            print(MessageToJson(_public_card, indent=2))
            final_agent_card = _public_card
        except Exception as e:
            raise RuntimeError("Failed to fetch agent card")

        # client = create_client(httpx_client=httpx_client, agent_card=final_agent_card)
        client = await create_client(final_agent_card, client_config=ClientConfig(httpx_client=httpx_client))

        print("A2A client initilized")

        message_payload = Message(
            role=Role.ROLE_USER,
            message_id=str(uuid.uuid4()),
            parts = [Part(text="Hello, how are you ?")],
        )

        print(f"Message payload {message_payload}")

        request = SendMessageRequest(
            message=message_payload
        )

        print("Sending message")

        print("Response:")
        async for response in client.send_message(request):
            print(MessageToJson(response, indent=2))

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())