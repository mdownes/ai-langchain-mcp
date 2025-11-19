from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

tools = {
    "weather_tool":{
        "description": "Fetches weather information for a given city.",
        "input_schema": {"city": "string"},
        "output_schema": {"temperature": "number"}
    },
    "math_tool":{
        "description": "Add two numbers together",
        "input_schema": {"a": "number", "b": "number"},
        "output_schema": {"result": "number"}
    }
}

class ToolRequest(BaseModel):
    tool_name: str
    input_data: dict

@app.get("/tools")
def list_tools():
    return tools

@app.post("/execute")
def execute_tool(request: ToolRequest):
    tool = tools.get(request.tool_name)
    if not tool:
        return {"error": "Tool not found"}

    # Simulate tool execution
    if request.tool_name == "weather_tool":
        city = request.input_data.get("city")
        # Dummy response
        return {"temperature": 20 + len(city)}  # Just a dummy calculation

    if request.tool_name == "math_tool":
        a = request.input_data.get("a", 0)
        b = request.input_data.get("b", 0)
        return {"result": a + b}


    return {"error": "Tool execution failed"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)