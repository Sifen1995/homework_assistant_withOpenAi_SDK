from pydantic import BaseModel
from .vision import VisionExtraction


class HomeworkCheckOutput(BaseModel):
    is_homework: bool
    reasoning: str


class HomeworkCheckInput(BaseModel):
    vision_data: VisionExtraction