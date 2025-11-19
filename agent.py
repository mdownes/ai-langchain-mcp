from langchain.agents import create_agent
from langchain_core.tools import Tool, StructuredTool
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

def call_mcp_tool(tool_name: str, input_data: dict) -> dict:
    import requests
    url = "http://localhost:8000/execute"
    payload = {
        "tool_name": tool_name,
        "input_data": input_data
    }
    response = requests.post(url, json=payload)
    return response.json()

weather_tool = Tool(
    name="weather_tool",
    description="Fetches weather information for a given city.",
    func=lambda city: call_mcp_tool("weather_tool", {"city": city})
)

class MathToolInput(BaseModel):
    a: float = Field(..., description="first number")
    b: float = Field(..., description="second number")

def math_tool_func(a: float, b: float):
    # call your MCP server
    return call_mcp_tool("math_tool", {"a": a, "b": b})

math_tool = StructuredTool.from_function(
    func=math_tool_func,
    name="math_tool",
    description="Add two numbers together.",
    args_schema=MathToolInput,
)

tools = [weather_tool, math_tool]

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

agent = create_agent(
    llm,
    tools,
    system_prompt="You are an intelligent agent that can use tools to fetch weather data and perform math operations."
    )