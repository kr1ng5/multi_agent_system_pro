
from agent_base import BaseAgent

class ReviewerAgent(BaseAgent):
    async def run(self, result):
        await self.log(f"Reviewing task {result.task_id}")
        return result.success
