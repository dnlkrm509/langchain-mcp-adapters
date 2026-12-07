import asyncio

from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent


llm = ChatOpenAI()

stdio_server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(BASE_DIR / "servers" / "math_server.py")]
)


async def main():
    print("Hello world")


if __name__ == "__main__":
    asyncio.run(main())
