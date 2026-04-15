# Signet + LangChain Example

Add cryptographic signing to every LangChain tool call. Each action gets an Ed25519 signature appended to a hash-chained audit log.

## Install

```bash
pip install signet-auth langchain langchain-openai
```

## Quick Start

```python
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.tools import tool
from signet_auth import SigningAgent
from signet_auth.langchain import SignetCallbackHandler

# Create Signet identity
agent = SigningAgent.create("langchain-bot", owner="team")
handler = SignetCallbackHandler(agent)

@tool
def search(query: str) -> str:
    """Search the web."""
    return f"Results for: {query}"

llm = ChatOpenAI(model="gpt-4")
tools = [search]

# Every tool call is now signed
executor = AgentExecutor(agent=create_tool_calling_agent(llm, tools, prompt), tools=tools)
result = executor.invoke({"input": "search for AI news"}, config={"callbacks": [handler]})
```

## What Happens

1. Agent calls `search("AI news")`
2. Signet signs the call with Ed25519
3. Receipt is appended to hash-chained audit log at `~/.signet/audit/`
4. If the tool errors, a failure receipt is recorded

## Verify the Audit Trail

```bash
pip install signet-auth[cli]
signet audit --since 1h
signet audit --verify
signet verify --chain
```

## Async Support

```python
from signet_auth.langchain import AsyncSignetCallbackHandler

handler = AsyncSignetCallbackHandler(agent)
result = await chain.ainvoke(input, config={"callbacks": [handler]})
```

## Links

- [Signet](https://github.com/Prismer-AI/signet) — Cryptographic action receipts for AI agents
- [PyPI: signet-auth](https://pypi.org/project/signet-auth/)
- [LangChain](https://python.langchain.com/)
