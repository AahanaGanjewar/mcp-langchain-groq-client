import asyncio
import json
import os
from pathlib import Path

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient

CONFIG_PATH = Path(__file__).parent / "browser_mcp.json"


def _load_mcp_config() -> dict:
    """Convert your browser_mcp.json into MultiServerMCPClient config."""
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        raw = json.load(f)

    servers = raw.get("mcpServers", {})
    cfg: dict[str, dict] = {}
    for name, srv in servers.items():
        cfg[name] = {
            "transport": "stdio",
            "command": srv["command"],
            "args": srv.get("args", []),
        }
    return cfg


async def build_agent():
    """
    Build a LangChain agent that can call MCP tools from the servers
    defined in browser_mcp.json, using Groq (via OpenAI-compatible API).
    """
    if "GROQ_API_KEY" not in os.environ:
        raise RuntimeError(
            "GROQ_API_KEY is not set in the environment. "
            "Set it (e.g. in your .env) before running app.py."
        )

    client = MultiServerMCPClient(_load_mcp_config())
    tools = await client.get_tools()

    # Groq via OpenAI-compatible endpoint
    llm = ChatOpenAI(
        model="llama-3.1-8b-instant",  # Groq model name
        base_url="https://api.groq.com/openai/v1",
        api_key=os.environ["GROQ_API_KEY"],
        temperature=0.2,
    )

    agent = create_agent(
        llm,
        tools,
    )

    return agent


async def chat_once(user_message: str) -> str:
    agent = await build_agent()
    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": user_message}]}
    )

    # If result is a dict with messages, grab the last AI message content
    if isinstance(result, dict) and "messages" in result and result["messages"]:
        last_msg = result["messages"][-1]
        return getattr(last_msg, "content", str(last_msg))

    return str(result)


def main() -> None:
    """Simple CLI entrypoint."""
    prompt = input("User: ")
    answer = asyncio.run(chat_once(prompt))
    print("\nAssistant:")
    print(answer)


if __name__ == "__main__":
    main()