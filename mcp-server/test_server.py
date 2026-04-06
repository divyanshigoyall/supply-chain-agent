import asyncio
from fastmcp import Client


async def test_server():
    # Test MCP server using HTTP transport
    async with Client("http://localhost:8080/mcp") as client:
        
        # 🔍 List available tools
        tools = await client.list_tools()
        for tool in tools:
            print(f"--- 🛠️ Tool found: {tool.name} ---")

        # 🚚 Call get_distance
        print("\n--- 🪛 Calling get_distance (Delhi → Jaipur) ---")
        result = await client.call_tool(
            "get_distance",
            {"origin": "Delhi", "destination": "Jaipur"}
        )
        print(f"--- ✅ Result: {result.content[0].text} ---")

        # 📦 Call predict_demand
        print("\n--- 🪛 Calling predict_demand (rice) ---")
        result = await client.call_tool(
            "predict_demand",
            {"product": "rice"}
        )
        print(f"--- ✅ Result: {result.content[0].text} ---")

        # ⚠️ Call detect_disruption
        print("\n--- 🪛 Calling detect_disruption (Mumbai) ---")
        result = await client.call_tool(
            "detect_disruption",
            {"city": "Mumbai"}
        )
        print(f"--- ✅ Result: {result.content[0].text} ---")


if __name__ == "__main__":
    asyncio.run(test_server())