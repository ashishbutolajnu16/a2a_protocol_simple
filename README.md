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
