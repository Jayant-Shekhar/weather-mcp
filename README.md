# Weather MCP Assistant

This is a simple MCP (Model Context Protocol) project made using Python and FastMCP.

The tool connects with the OpenWeather API and gives live weather details for any city.

---

## What this project can do

- Get current weather of a city
- Show temperature in Celsius
- Show weather condition like cloudy, clear sky, rain, etc.
- Demonstrate how MCP tools work with APIs

---

## Technologies Used

- Python
- FastMCP
- OpenWeather API
- Requests Library

---

## Tool Available

### get_weather(city)

Example:

```python
get_weather("Delhi")
```

Sample Output:

```text
Delhi: 34°C, clear sky
```

---

## How to Run

### Install required packages

```bash
pip install fastmcp requests
```

### Run the server

```bash
python server.py
```

---

## Folder Structure

```text
weather-mcp/
│
├── server.py
├── README.md
```

---

## About MCP

MCP stands for Model Context Protocol.

It allows AI applications to use external tools and APIs through a standard interface.

This project is a basic example of creating an MCP server and connecting it with a weather API.

---

## Author

Jayant Shekhar