# a2a_simple

A minimal [A2A (Agent2Agent) protocol](https://a2a-protocol.org) example: a simple Greeting Agent server and a test client that talks to it.

## Project structure

| File | Description |
| --- | --- |
| `main.py` | Starts the A2A server (agent card + JSON-RPC endpoint) on port `9999` |
| `agent_executor.py` | Agent logic – returns a greeting message |
| `test_client.py` | Client that fetches the agent card and sends a message to the agent |

## Prerequisites

- Python >= 3.11
- [uv](https://docs.astral.sh/uv/)

## Setup

```bash
uv sync
```

## Run the agent

```bash
uv run main.py
```

The agent starts at `http://localhost:9999`. The agent card is available at
`http://localhost:9999/.well-known/agent-card.json`.

## Run the test client

In a **second terminal** (keep the agent running):

```bash
uv run test_client.py
```

The client fetches the agent card, sends `"Hello, how are you ?"` and prints the agent's response.

---

# Notes (from NOTES.excalidraw)

## 1. Agent card (example: Hotel Agent)

- **Name:** Hotel Agent
- **Description:** Your personal agent to book hotels and make reservations
- **URL:** `localhost:9999`
- **Version:** `1.0.0`
- **Skills:** `[ AgentSkill(id, name, examples=["I would like to book a hotel"]) ]`

## 2. With A2A

A **Personal agent** (client) talks over **HTTP messages** to remote A2A agents:

```
                      HTTP messages ──►  Hotel Agent      (remote A2A agent)
Personal agent ──┤
                      HTTP messages ──►  Car Rental Agent (remote A2A agent)
```

- hotel agent: `localhost:1002`
- car agent: `localhost:1003`

## 3. A2A standards

- **What can an agent do:** agent card
- **Communication:** messages
- **Execution:** agent executor

## 4. Agent executor class

```python
class ExampleAgentExecutor:
    def __init__(self):
        self.agent = ExampleAgent()

    def execute(self): ...

    def cancel(self): ...
```

## 5. Message formats

```
Messages                                   SendMessageSuccessResponse
{                                          {
  "role": "user",                            id: str | int,
  "parts": [{"type": "text",                 result: Message | Task
             "text": "..."}],              }
  messageId: 123,                                │            │
  contextId: "xyz"                               ▼            ▼
}                                         Message          Task
```

**Message** (agent reply)

```
{
  "role": "agent",
  parts: [{"type": "text", "text": "..."}],
  messageId: "123",
  taskId: "ABC",
  contextId: "...."
}
```

**Task**

```
{
  id: "",
  artifacts: list[Artifacts],
  contextId: "",
  status: {
    message: ...,
    state: submitted | pending | cancelled | failed
  }
}
```

## 6. High-level design: simple weather agent

```
                                    ┌─ A2A Starlette Application/server ─────────┐
                  ── agent card ──► │  ┌─ Weather agent executor ──────────────┐ │
Client ─Request─►  Client Agent     │  │  ┌─ Weather agent ─┐                  │ │
 ("What is weather  ──── RPC ────►  │  │  └─────────────────┘                  │ │
   in Miami")         ── Message ─► │  └───────────────────────────────────────┘ │
Client ◄─Response─  ◄── Message ──  └────────────────────────────────────────────┘
```

## 7. Simple A2A protocol PoC (this project)

```
┌─────────────────┐   1: Fetch Agent card            ┌─ A2A Starlette Application / server ─┐
│ Client          │ ───────────────────────────────► │ ┌─ Greeting Agent Executor ────────┐ │
│ (Pure Python)   │   2: Analyze the Agent card      │ │  ┌─ Dummy Greeting Agent ─┐      │ │
│                 │   3: Build and send the          │ │  └────────────────────────┘      │ │
│                 │      message request             │ └──────────────────────────────────┘ │
│                 │   4: Print Agent response        └──────────────────────────────────────┘
└─────────────────┘
```

## 8. Next: build a full end-to-end real agent (pickleball)

**Goal:** use agents to schedule pickleball based on the availability of friends and when a court is free.

```
Pickleball tools                                  ┌ A2A agent executor: Aman Agent ┐── Tools: Get availability
(list availability, ◄── Tools calls ── Host agent ├ A2A agent executor: Ashok Agent┤── Tools: Get availability
 book court)                           (client)   └ A2A agent executor: Adi Agent  ┘── Tools: get availability
                                                         (Host agent talks to each over A2A)
```

## 9. Remote server agent setup

```
┌─ Agent executor ───────────────────────────────┐
│  Remote agent                    Tools         │      def execute():
│  (LangGraph / crew.ai / ADK,  ─► - List        │      def cancel():
│   whatever we use)                 availability│
└────────────────────────────────────────────────┘
```

**Server** needs:

- Agent Card
  - Agent skills
- Agent executor
- Request Handler
- A2AStarlette Application
- `uvicorn.run(...)`

---

# FAQ

**Q: What does the AgentExecutor class contain?**
The agent, the `execute` function and the `cancel` function.

**Q: AI agents vs AI assistants?**

- **AI assistant**: reactive. It needs a prompt from the user to perform a task. E.g. customer service bots, Alexa, Siri.
- **AI agent**: proactive. Given a goal, it breaks the problem down and determines the steps needed to complete the task. E.g. a trading system that analyzes data and makes decisions.
  - Example: we say "Optimize our sales strategy". The agent needs no further instruction. It breaks down the tasks, gathers the information, makes decisions and designs its own workflow.
