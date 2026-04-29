
import asyncio

class BaseAgent:
    def __init__(self, name):
        self.name = name

    async def log(self, message):
        print(f"[{self.name}] {message}")
        await asyncio.sleep(0.05)
