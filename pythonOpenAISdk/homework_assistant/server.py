# server.py

import uvicorn
from fastapi import FastAPI, UploadFile, File, Form
from app.main import run_homework
from agents.exceptions import InputGuardrailTripwireTriggered
import os

app = FastAPI()

os.makedirs("temp_uploads", exist_ok=True)


@app.post("/solve")
async def solve_homework(
    image: UploadFile = File(...),
    extra_text: str = Form(None),
):
    image_path = f"temp_uploads/{image.filename}"

    with open(image_path, "wb") as f:
        f.write(await image.read())

    try:
        result = await run_homework(
            image_path=image_path,
            extra_text=extra_text
        )
        return result

    except InputGuardrailTripwireTriggered as e:
        return {"blocked": True, "reason": str(e)}

    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)