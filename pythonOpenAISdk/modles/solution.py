from pydantic import BaseModel
from typing import List

class Step(BaseModel):
    step_number: int
    explanation: str
    result: str

class HomeworkSolution(BaseModel):
    subject: str
    problem_summary: str
    steps: List[Step]
    final_answer: str