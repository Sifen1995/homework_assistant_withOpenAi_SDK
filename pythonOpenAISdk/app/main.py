
from agents import Runner
from app.context import HomeworkContext
from agents_local.vision_agent import vision_agent
from agents_local.triage_agent import triage_agent
from utils.image_loader import ImageLoader
from modles.vision import VisionExtraction


async def run_homework(image_path: str, extra_text: str | None = None):
    """
    Vision → Triage (+ Guardrail) → Specialist Agent
    """

    # Shared memory
    ctx = HomeworkContext(
        image_path=image_path,
        extra_text=extra_text,
    )

    # 1️⃣ Vision Agent (extract structured info)
    vision_prompt = (
        "Extract all readable text, subject, difficulty level, "
        "diagrams, and relevant keywords from this homework image."
    )

    vision_input = ImageLoader.to_message_content(
        image_path=image_path,
        prompt=vision_prompt,
    )

    vision_result = await Runner.run(
        vision_agent,
        input=vision_input,
        context=ctx,
    )

    vision_data: VisionExtraction = vision_result.final_output_as(VisionExtraction)

    # Store vision output in the shared context for guardrails + routing
    ctx.subject = vision_data.subject
    ctx.extracted_text = vision_data.extracted_text
    ctx.complexity_level = vision_data.complexity_level
    ctx.has_diagrams = vision_data.contains_diagrams
    ctx.keywords = vision_data.key_keywords

    # 2️⃣ Triage Agent
    # - Guardrail runs here automatically
    # - Correct tutor is selected via handoffs
    # - That tutor produces the final answer

    triage_input = (
        "Here is the structured homework content extracted from the image.\n\n"
        f"Subject: {ctx.subject}\n"
        f"Extracted text: {ctx.extracted_text}\n"
        f"Complexity: {ctx.complexity_level}\n"
        f"Has diagrams: {ctx.has_diagrams}\n"
        f"Keywords: {ctx.keywords}\n"
        + (f"\nAdditional user notes: {ctx.extra_text}\n" if ctx.extra_text else "")
        + "\nFirst, choose the correct specialist tutor based on the subject. "
        "Then, as that tutor, solve THIS EXACT problem step by step for the student."
    )
    result = await Runner.run(
        triage_agent,
        input=triage_input,
        context=ctx,
    )

    # 3️⃣ Return FINAL answer (from math/history/etc.)
    return result.final_output