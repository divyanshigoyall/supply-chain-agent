# Supply Chain AI Agent

AI-powered supply chain assistant using Google ADK.

## Features
- Demand prediction
- Route optimization
- Disruption detection

## Run

### Start MCP server
cd mcp-server
uvicorn server:app --port 8080

### Start agent
cd supply_chain_agent
python agent.py

### Test
python test_client.py