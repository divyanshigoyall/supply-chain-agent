import logging
import os
from dotenv import load_dotenv

from google.adk.agents import LlmAgent
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from google.adk.tools.mcp_tool import MCPToolset, StreamableHTTPConnectionParams

load_dotenv()

logging.basicConfig(level=logging.INFO)

SYSTEM_INSTRUCTION = (
    "You are an intelligent supply chain assistant. "
    "You help with logistics optimization, demand prediction, and disruption detection. "
    "Always use tools when needed. "
    "Reject unrelated queries."
)

agent = LlmAgent(
    model="gemini-2.5-flash",
    name="supply_chain_agent",
    description="AI agent for supply chain intelligence",
    instruction=SYSTEM_INSTRUCTION,
    tools=[
        MCPToolset(
            connection_params=StreamableHTTPConnectionParams(
                url=os.getenv("MCP_SERVER_URL")
            )
        )
    ],
)

# A2A app
app = to_a2a(agent, port=10000)