## MCP LangChain + Groq Client

This project is a **Python MCP client** that uses:

- **LangChain** agents
- **Groq** as the LLM (via OpenAI-compatible API)
- **`langchain-mcp-adapters`** + `MultiServerMCPClient` to connect to MCP servers
- An existing **`browser_mcp.json`** (e.g. Airbnb + Playwright MCP servers) for tools

You can type natural language instructions (like *“go to google.com and search for cat pictures”*), and the agent will decide when to call MCP tools.

---

### Project Structure

- `app.py` – CLI entrypoint. Builds a LangChain agent backed by Groq and MCP tools, then runs a single-turn chat.
- `browser_mcp.json` – MCP server configuration used by both the browser and this client (e.g. `airbnb`, `playwright`).
- `pyproject.toml` – Python project + dependencies.
- `.env` – Local environment variables (e.g. `GROQ_API_KEY`).

---

### Requirements

- Python **3.12+**
- Node.js (for running MCP servers like `@openbnb/mcp-server-airbnb` and `@playwright/mcp`)
- A valid **Groq API key**

---

### Installation

From the project root:

# (Optional) create and activate a virtualenv
python -m venv .venv
source .venv/bin/activate  # on macOS/Linux
# .venv\Scripts\activate   # on Windows PowerShell

# Install Python dependencies
uv pip install "langchain>=1.0.0,<2.0.0" \
               "langchain-mcp-adapters>=0.2.0" \
               "langchain-openai>=0.1.11" \
               "mcp[cli]>=1.9.2"
