from pydantic import BaseModel, Field
from typing import List, Optional

class VisionExtraction(BaseModel):
    """The structured output from the Vision Agent."""
    subject: str = Field(
        description="The primary school subject identified (e.g., Math, Physics, History)."
    )
    extracted_text: str = Field(
        description="The full transcription of text and formulas from the image."
    )
    complexity_level: str = Field(
        description="The estimated difficulty (e.g., Elementary, High School, University)."
    )
    contains_diagrams: bool = Field(
        description="Whether the image contains charts, graphs, or drawings."
    )
    key_keywords: List[str] = Field(
        description="Important terms or topics found (e.g., ['calculus', 'derivatives'])."
    )