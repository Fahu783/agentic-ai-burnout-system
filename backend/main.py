from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from agent.agent_core import BurnoutAgent
from tools.firestore_tool import FirestoreTool

app = FastAPI(title="Agentic Burnout API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageIn(BaseModel):
    message: str
    user_id: str = "demo_user"

# instantiate agent and tools (singletons for demo)
agent = BurnoutAgent()
fs_tool = FirestoreTool()

@app.post("/agent")
async def interact(msg: MessageIn):
    try:
        reply, metrics = agent.handle_message(msg.user_id, msg.message)
        # store metrics
        fs_tool.store_user_metrics(msg.user_id, metrics)
        return {"reply": reply, "metrics": metrics}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
