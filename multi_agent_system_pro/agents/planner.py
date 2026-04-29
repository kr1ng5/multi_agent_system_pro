
from agent_base import BaseAgent
from models import Task

class PlannerAgent(BaseAgent):
    async def run(self, goal: str):
        await self.log(f"Planning: {goal}")
        return [
            Task(id=1, description="Collect data"),
            Task(id=2, description="Process data"),
            Task(id=3, description="Generate report")
        ]
