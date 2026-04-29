
from pydantic import BaseModel

class Task(BaseModel):
    id: int
    description: str
    status: str = "pending"

class Result(BaseModel):
    task_id: int
    output: str
    success: bool
