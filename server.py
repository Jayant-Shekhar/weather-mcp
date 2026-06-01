from fastmcp import FastMCP
import requests

# Create MCP server
mcp = FastMCP("WeatherTool")

# Your weather API key
API_KEY = "YOUR_API_KEY"

# Create a tool
@mcp.tool()
def get_weather(city: str) -> str:
    """
    Get current weather of any city.
    """

    # Weather API URL
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    # Send request to API
    response = requests.get(url)

    # Convert response to JSON
    data = response.json()

    # Extract temperature
    temp = data["main"]["temp"]

    # Extract weather condition
    weather = data["weather"][0]["description"]

    # Return final result
    return f"{city}: {temp}°C, {weather}"

# Test the tool manually
print(get_weather("Delhi"))

# Run MCP server
if __name__ == "__main__":
    mcp.run()