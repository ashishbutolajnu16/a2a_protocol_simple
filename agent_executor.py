from a2a.helpers import new_text_message
from a2a.server.agent_execution import AgentExecutor
from a2a.server.agent_execution.context import RequestContext
from a2a.server.events.event_queue import EventQueue
from pydantic import BaseModel


class GreetingAgent(BaseModel):
    """Greeting agent that returns the the Greetings"""

    def invoke(self) -> str:
        return "Hello welcome to the Ashish's Youtube channel!"

class GreetingAgentExecutor(AgentExecutor):
    def __init__(self):
        self.agent = GreetingAgent()

    async def execute(self, context: RequestContext, event_queue: EventQueue):
        result = self.agent.invoke()
        await event_queue.enqueue_event(new_text_message(result))

    async def cancel(self, context, event_queue):
        raise Exception("Cancel not supported")