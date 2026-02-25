from agents import Runner, GuardrailFunctionOutput
from agents_local.guardrail_agent import gurdrail_agent
from modles.homework_check import HomeworkCheckOutput


async def homework_guardrail(ctx, agent, input):
    """
    Enforces homework policy by running the GuardrailAgent on the structured vision output.
    """

    context = ctx.context

    # Build a plain-text description for the guardrail agent (Runner.run expects a string or list)
    guardrail_input_text = (
        "Decide if the following content is a valid homework assignment.\n\n"
        f"Subject: {context.subject}\n"
        f"Extracted text: {context.extracted_text}\n"
        f"Complexity: {context.complexity_level}\n"
        f"Has diagrams: {context.has_diagrams}\n"
        f"Keywords: {context.keywords}\n"
    )

    result = await Runner.run(
        gurdrail_agent,
        guardrail_input_text,
        context=context,
    )

    decision: HomeworkCheckOutput = result.final_output_as(HomeworkCheckOutput)

    return GuardrailFunctionOutput(
        output_info=decision,
        tripwire_triggered=not decision.is_homework,
    )