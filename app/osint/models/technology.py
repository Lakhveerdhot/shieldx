from dataclasses import dataclass, field
from typing import Dict, List

from .base import BaseResult


@dataclass
class TechnologyResult(BaseResult):

    target: str = ""

    final_url: str = ""

    status_code: int = 0

    server: str = ""

    powered_by: str = ""

    generator: str = ""

    technologies: List[str] = field(default_factory=list)

    headers: Dict[str, str] = field(default_factory=dict)

    html_length: int = 0