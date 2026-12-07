import asyncio
from unittest import result

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

load_dotenv()

from langchain.agents import create_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent


llm = ChatOpenAI(
    model="gpt-6.2-sol"
)

stdio_server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(BASE_DIR / "servers" / "math_server.py")]
)


async def main():
    async with stdio_client(stdio_server_params) as (read, write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("session initialized")
            tools = await load_mcp_tools(session)

            agent = create_agent(llm, tools)

            result = await agent.ainvoke({
                "messages": [
                    HumanMessage(
                        content="What is 53 * (2 + 3)"
                    )
                ]
            })
            content = result["messages"][-1].content[0]

            # Dictionary
            print(content.get("text"))



            ## But for Objects (Langchain Document is an Object)
            #doc = Document(page_content="Hello")

            # Object
            #print(getattr(doc, "page_content"))

            # Remember this simple rule:
                # get() → dictionary keys.
                #
                # getattr() → object attributes.
                #
                # . → direct object attribute access.
                # getattr() is especially useful when the attribute name is dynamic or when you want a fallback value.


if __name__ == "__main__":
    asyncio.run(main())
