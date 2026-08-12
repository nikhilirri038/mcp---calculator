# MCP Calculator Server

A simple [Model Context Protocol (MCP)](https://modelcontextprotocol.io) server, built with [FastMCP](https://github.com/jlowin/fastmcp), that exposes basic arithmetic tools (`add`, `subtract`, `multiply`) to MCP-compatible AI clients like **Claude Desktop** and **Google Antigravity**.

This was my first hands-on MCP project — a way to learn how MCP servers work: registering tools, running a local server, connecting it to an AI client, and having the AI call the tools during a real conversation.

---

## ✨ What it does

- Runs as a **local MCP server** (Python + FastMCP) that an AI client launches and talks to over stdio.
- Exposes 3 tools:
  - `add(a, b)` → adds two numbers
  - `subtract(a, b)` → subtracts the second number from the first
  - `multiply(a, b)` → multiplies two numbers
- Any connected AI client (Claude, Antigravity, etc.) can discover these tools automatically and call them when you ask a math question in plain English.

---

## 🛠️ Tech Stack

- Python
- [FastMCP](https://github.com/jlowin/fastmcp) — a Python framework for building MCP servers quickly
- Virtual environment (`venv`)

---

## 📂 Project Structure

```
mcp-calculator/
├── server.py           # MCP server exposing add/subtract/multiply tools
├── requirements.txt     # Python dependencies
├── mcp_config.json      # Example MCP client config
├── venv/                # Virtual environment (not committed)
└── README.md
```

---

## 📄 server.py

```python
from fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Calculator MCP Server")


# Add tool
@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# Subtract tool
@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first number."""
    return a - b

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """multiply the second number from the first number."""
    return a * b


# Start MCP server
if __name__ == "__main__":
    mcp.run()
```

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/mcp-calculator.git
cd mcp-calculator
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

pip install -r requirements.txt
```

### 3. Run the server (optional, for testing)

```bash
python server.py
```

---

## 🔌 Connecting to Claude Desktop

1. Open Claude Desktop → **Settings → Developer** and add a new **Local MCP server**:
   - **Command:** path to your `python.exe` inside the venv, e.g.
     `C:\Users\<you>\Downloads\mcp-calculator\venv\Scripts\python.exe`
   - **Arguments:** path to your server file, e.g.
     `C:\Users\<you>\Downloads\mcp-calculator\server.py`

   This maps directly to `mcp_config.json`:

   ```json
   {
     "mcpServers": {
       "calculator": {
         "command": "C:\\Users\\<you>\\Downloads\\mcp-calculator\\venv\\Scripts\\python.exe",
         "args": [
           "C:\\Users\\<you>\\Downloads\\mcp-calculator\\server.py"
         ]
       }
     }
   }
   ```

2. Once added, the server shows up as **running**:

   ![MCP server running in Claude Desktop settings](assets/01-mcp-server-running.png)

3. Start a new chat and ask something like *"add 5 and 6"*. Claude discovers the tool and requests permission to use it:

   ![Claude requesting permission to use the Add tool](assets/02-tool-permission-prompt.png)

4. After approving, Claude calls the tool and returns the result:

   ![Tool call request/response showing 2 + 3 = 5](assets/03-tool-call-result.png)

5. You can manage the server (enable/disable individual tools, view usage) from **Settings → Customizations**:

   ![Installed MCP server with add/subtract/multiply tools enabled](assets/04-settings-installed-server.png)

---

## 🔌 Connecting to Google Antigravity

The same server also works with other MCP-compatible clients. Here it is running inside **Google Antigravity**:

1. Antigravity detects the `calculator/add` tool and asks for permission before using it:

   ![Antigravity asking to allow the calculator/add MCP tool](assets/05-antigravity-permission.png)

2. After approving, it calls the tool and returns the final answer with a short summary:

   ![Antigravity result: 5 + 6 = 11](assets/06-antigravity-final-result.png)

---

## 📸 Demo Screenshots

| Step | Screenshot |
|------|------------|
| Server running & registered | `assets/01-mcp-server-running.png` |
| Claude asking for tool permission | `assets/02-tool-permission-prompt.png` |
| Claude tool call + result | `assets/03-tool-call-result.png` |
| Server management in settings | `assets/04-settings-installed-server.png` |
| Antigravity permission prompt | `assets/05-antigravity-permission.png` |
| Antigravity final result | `assets/06-antigravity-final-result.png` |

---

## 🧠 What I learned

- How the MCP protocol lets an AI client discover and call external tools.
- How to register and expose tools from a local Python server using FastMCP.
- How different MCP clients (Claude Desktop, Antigravity) handle tool permissions and invocation slightly differently.

---

## 📄 License

MIT — feel free to use this as a starting point for your own MCP server.
