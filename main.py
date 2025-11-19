from pydantic import BaseModel
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from agent import agent
import uvicorn

load_dotenv()
app = FastAPI()

class AskRequest(BaseModel):
    prompt: str

# Endpoint to ask the agent a question
@app.post("/ask")
async def ask(request: AskRequest):
    user_input = request.prompt

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": user_input}
        ]
    })

    print ("Agent response:", response["messages"])

    return {
        "response": response["messages"][-1].content

    }

#Load index file.
@app.get("/", response_class=HTMLResponse)
async def index():
    with open("index.html", "r") as f:
        html_content = f.read()
    return html_content

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=5000, reload=True)