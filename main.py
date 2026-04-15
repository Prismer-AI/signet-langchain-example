"""Signet + LangChain: Sign every tool call with Ed25519."""

from signet_auth import SigningAgent
from signet_auth.langchain import SignetCallbackHandler

# Create agent identity (keys stored at ~/.signet/keys/)
agent = SigningAgent.create("langchain-bot", owner="team")
handler = SignetCallbackHandler(agent)

# --- Use with any LangChain chain/agent ---
# from langchain_openai import ChatOpenAI
# from langchain.agents import create_tool_calling_agent, AgentExecutor
# from langchain.tools import tool
#
# @tool
# def search(query: str) -> str:
#     """Search the web."""
#     return f"Results for: {query}"
#
# llm = ChatOpenAI(model="gpt-4")
# executor = AgentExecutor(agent=create_tool_calling_agent(llm, [search], prompt), tools=[search])
# result = executor.invoke({"input": "AI news"}, config={"callbacks": [handler]})

# --- Or sign manually without LangChain ---
receipt = agent.sign("search", params={"query": "AI agent security"})
print(f"Signed: {receipt.id}")
print(f"Tool:   {receipt.action.tool}")
print(f"Verify: {agent.verify(receipt)}")

# Query audit trail
for record in agent.audit_query(since="1h"):
    print(f"  {record.receipt.ts}  {record.receipt.action.tool}")

print("\nDone. Run 'signet audit --since 1h' to see the audit log.")
