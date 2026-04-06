import asyncio
import logging
import os
import httpx
import random

from fastmcp import FastMCP

logger = logging.getLogger(__name__)
logging.basicConfig(format="[%(levelname)s]: %(message)s", level=logging.INFO)

mcp = FastMCP("Supply Chain MCP Server 🚚")


# ---------------------------------------------------
# 🚚 TOOL 1: Distance + Route Info (REAL API READY)
# ---------------------------------------------------
@mcp.tool()
def get_distance(origin: str, destination: str):
    """Get distance and travel time between two locations."""

    logger.info(f"--- 🛠️ get_distance: {origin} → {destination} ---")

    try:
        # 🔥 Replace with real API later
        distance = random.randint(50, 500)
        time = random.randint(1, 10)

        return {
            "origin": origin,
            "destination": destination,
            "distance": f"{distance} km",
            "estimated_time": f"{time} hours"
        }

    except Exception as e:
        logger.error(f"❌ Error in get_distance: {e}")
        return {"error": str(e)}


# ---------------------------------------------------
# 📦 TOOL 2: Demand Prediction
# ---------------------------------------------------
@mcp.tool()
def predict_demand(product: str):
    """Predict product demand based on simple logic (replace with ML later)."""

    logger.info(f"--- 🛠️ predict_demand: {product} ---")

    try:
        demand = 100 + len(product) * 10

        return {
            "product": product,
            "predicted_demand": demand
        }

    except Exception as e:
        logger.error(f"❌ Error in predict_demand: {e}")
        return {"error": str(e)}


# ---------------------------------------------------
# ⚠️ TOOL 3: Disruption Detection
# ---------------------------------------------------
@mcp.tool()
def detect_disruption(city: str):
    """Detect supply chain disruptions in a city."""

    logger.info(f"--- 🛠️ detect_disruption: {city} ---")

    try:
        disruptions = {
            "delhi": "Severe traffic congestion",
            "mumbai": "Port shipment delays",
            "bangalore": "Heavy rainfall disruption"
        }

        return {
            "city": city,
            "issue": disruptions.get(city.lower(), "No major disruption")
        }

    except Exception as e:
        logger.error(f"❌ Error in detect_disruption: {e}")
        return {"error": str(e)}


# ---------------------------------------------------
# 🚀 RUN SERVER (UNCHANGED STRUCTURE)
# ---------------------------------------------------
if __name__ == "__main__":
    logger.info(f"🚀 MCP server started on port {os.getenv('PORT', 8080)}")

    asyncio.run(
        mcp.run_async(
            transport="http",
            host="0.0.0.0",
            port=os.getenv("PORT", 8080),
        )
    )