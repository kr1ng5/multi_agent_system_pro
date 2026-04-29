
from agent_base import BaseAgent
from models import Result
import random

class ExecutorAgent(BaseAgent):
    async def run(self, task):
        await self.log(f"Executing: {task.description}")
        success = random.choice([True, True, False])
        return Result(
            task_id=task.id,
            output=f"{task.description} done" if success else "failed",
            success=success
        )
