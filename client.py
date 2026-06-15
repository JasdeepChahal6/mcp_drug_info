import anthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

async def run():
    server_params = StdioServerParameters(
        command="python",
        args=["server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            tools_result = await session.list_tools()
            tools = [{
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.inputSchema
            } for tool in tools_result.tools]
            
            print(f"Available tools: {[t['name'] for t in tools]}")
            print("\nDrug Information Assistant")
            print("Ask me anything about medications.")
            print("Type 'quit' to exit\n")
            
            while True:
                user_input = input("You: ")
                if user_input.lower() == "quit":
                    break
                
                messages = [{"role": "user", "content": user_input}]
                
                # loop until claude is done calling tools
                while True:
                    response = client.messages.create(
                        model="claude-haiku-4-5",
                        max_tokens=1000,
                        system="You are a helpful medical information assistant. Use the get_drug_info tool to look up FDA information about medications. Always remind users to consult a healthcare professional.",
                        tools=tools,
                        messages=messages
                    )
                    
                    if response.stop_reason == "tool_use":
                        messages.append({"role": "assistant", "content": response.content})
                        
                        tool_results = []
                        for block in response.content:
                            if block.type == "tool_use":
                                print(f"Looking up: {block.input}")
                                tool_result = await session.call_tool(block.name, block.input)
                                tool_results.append({
                                    "type": "tool_result",
                                    "tool_use_id": block.id,
                                    "content": tool_result.content[0].text
                                })
                        
                        messages.append({"role": "user", "content": tool_results})
                    
                    else:
                        print(f"\nAssistant: {response.content[0].text}\n")
                        break

asyncio.run(run())