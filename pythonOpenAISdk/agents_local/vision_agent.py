from agents import Agent
from modles.vision import VisionExtraction
from app.config import VISION_MODEL

vision_agent = Agent(
    name="VisionAgent",
    instructions="""
    You are an expert OCR and Image Analysis specialist.
    Your job is to look at the provided image and transcribe it perfectly.
    1. Identify if it is math, science, or another subject.
    2. Extract every word and mathematical symbol.
    3. If there are diagrams, describe them briefly.
    4. Provide the final transcription clearly.
    """,
    model=VISION_MODEL,
    output_type=VisionExtraction
)