
import sys
from pathlib import Path
from langchain_mcp_adapters.client import MultiServerMCPClient

BASE_DIR = Path(__file__).resolve().parent


def create_mcp_client():

    client = MultiServerMCPClient({
        "career_tools": {
            "command": sys.executable,
            "args": [
                str(BASE_DIR / "mcp_server.py")
            ],
            "transport": "stdio"
        }
    })

    return client


async def get_mcp_tools():

    client = create_mcp_client()

    tools = await client.get_tools()

    return tools
