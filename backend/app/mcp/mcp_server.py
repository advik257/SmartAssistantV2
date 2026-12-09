from mcp.server.fastmcp import FastMCP
import os, requests
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env")

mcp = FastMCP("external-tools")

@mcp.tool()
def get_weather(city: str) -> str:
    """Get current weather for a city. Use when user asks weather."""
    try:
        geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1", timeout=10).json()
        if "results" not in geo:
            return f"City {city} not found"
        lat = geo["results"][0]["latitude"]
        lon = geo["results"][0]["longitude"]
        w = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m", timeout=10).json()
        cur = w["current"]
        return f"Weather in {city}: Temp {cur['temperature_2m']}°C, Humidity {cur['relative_humidity_2m']}%, Wind {cur['wind_speed_10m']} km/h"
    except Exception as e:
        return f"Weather fetch failed: {e}"

@mcp.tool()
def web_search(query: str) -> str:
    """Search web for latest news / live info. Use when user asks latest, news, today, price."""
    from tavily import TavilyClient
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    res = client.search(query, max_results=3)
    out = ""
    for r in res["results"]:
        out += f"- {r['title']}: {r['content'][:300]}\n"
    return out or "No results found"

if __name__ == "__main__":
    mcp.run()