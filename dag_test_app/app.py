from fastapi import FastAPI
from dag.app import DAGApp

app = FastAPI(title="Lora Finance GenAI")

dag = DAGApp()

@app.on_event("startup")
async def startup():
    await dag.startup()

@app.post("/chat")
async def chat(payload: dict):
    return await dag.chat(
        query=payload["query"],
        session_id=payload.get("session_id")
    )
