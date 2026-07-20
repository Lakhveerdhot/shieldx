from dataclasses import dataclass, field
from typing import List

from .base import BaseResult


@dataclass
class RobotsResult(BaseResult):

    target: str = ""

    exists: bool = False

    status_code: int = 0

    disallow: List[str] = field(default_factory=list)

    allow: List[str] = field(default_factory=list)

    sitemaps: List[str] = field(default_factory=list)

    raw_content: str = ""