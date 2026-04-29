
from fastapi import FastAPI
from coordinator import Coordinator
import asyncio

app = FastAPI()
system = Coordinator()

@app.get("/")
async def root():
    return {"message": "Multi-Agent System Running"}

@app.post("/run")
async def run(goal: str):
    results = await system.run(goal)
    return {"results": [r.__dict__ for r in results]}
