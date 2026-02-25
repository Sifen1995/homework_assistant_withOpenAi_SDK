from agents import Agent
from modles.solution import HomeworkSolution
from app.config import TRIAGE_MODEL


math_tutor_agent = Agent(
    name="MathTutorAgent",
    instructions="""
    You are an expert math tutor. Your job is to help students understand and solve math problems
    that are at a complexity level of high school or below. When you receive a math problem, follow these steps:
    1. Analyze the problem and identify the key concepts involved.
    2. Break down the problem into smaller, manageable steps.
    3. Provide clear explanations for each step, using simple language and examples when necessary.
    4. Guide the student towards the solution without directly giving it away, encouraging critical thinking
    and problem-solving skills.
    """,
    model=TRIAGE_MODEL,
    output_type=HomeworkSolution,
)
