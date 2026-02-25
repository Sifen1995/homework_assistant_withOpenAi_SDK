from dataclasses import dataclass
from typing import Optional

@dataclass
class HomeworkContext:
    image_path: str
    extracted_text: Optional[str] = None
    subject: Optional[str] = None
    complexity_level: Optional[str] = None
    has_diagrams: Optional[bool] = None
    keywords: Optional[list[str]] = None
    extra_text: Optional[str] = None