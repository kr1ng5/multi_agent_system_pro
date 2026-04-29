
from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.reviewer import ReviewerAgent

class Coordinator:
    def __init__(self):
        self.planner = PlannerAgent("Planner")
        self.executor = ExecutorAgent("Executor")
        self.reviewer = ReviewerAgent("Reviewer")

    async def run(self, goal):
        tasks = await self.planner.run(goal)
        results = []

        for task in tasks:
            result = await self.executor.run(task)
            approved = await self.reviewer.run(result)

            if not approved:
                result = await self.executor.run(task)

            results.append(result)

        return results
