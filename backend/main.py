from fastapi import FastAPI
from pydantic import BaseModel, Field

from backend.agent.agent_core import BurnoutAgent

app = FastAPI(title="MindHarbor Student Wellness API", version="1.0.0")
agent = BurnoutAgent()


class MessageIn(BaseModel):
    message: str = Field(min_length=3, max_length=3000)


@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "mindharbor-api"}


@app.post("/api/agent")
async def interact(msg: MessageIn):
    reply, metrics = agent.handle_message("anonymous-demo", msg.message)
    return {"reply": reply, "metrics": metrics}
