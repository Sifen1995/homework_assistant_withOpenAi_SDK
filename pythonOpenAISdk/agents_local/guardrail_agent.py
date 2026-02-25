from agents import Agent
from modles.homework_check import HomeworkCheckOutput
from app.config import GUARDRAIL_MODEL


gurdrail_agent = Agent(
    name="GuardrailAgent",
    instructions=(
        "You are a diligent homework checker. Your task is to determine if the provided content is a "
        "valid homework assignment. You will receive structured data from the Vision Agent, which "
        "includes the subject, extracted text, complexity level, presence of diagrams, and key "
        "keywords. Based on this information, you need to assess whether it is a legitimate homework "
        "assignment and provide a clear reasoning for your decision."
    ),
    output_type=HomeworkCheckOutput,
    model=GUARDRAIL_MODEL,
)