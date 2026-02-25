from agents import Agent
from agents.guardrail import input_guardrail
from agents_local.tutors.math_agent import math_tutor_agent
from agents_local.tutors.biology_agent import history_tutor_agent
from app.config import TRIAGE_MODEL
from guardrails.homework_guardrail import homework_guardrail


triage_agent = Agent(
    name="TriageAgent",
    instructions="""
    You are a routing agent.

    You will receive structured homework content extracted from an image.
    Your task is to decide which specialist tutor should handle the problem.

    Routing rules:
    - If the subject is mathematics → hand off to MathTutor
    - If the subject is physics → hand off to PhysicsTutor
    - If the subject is history → hand off to HistoryTutor

    Do NOT solve the problem.
    Do NOT explain anything.
    Only choose the correct next agent.
    """,
    handoffs=[math_tutor_agent, history_tutor_agent],
    model=TRIAGE_MODEL,
    input_guardrails=[input_guardrail(homework_guardrail)],
)
