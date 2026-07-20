from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .base import BaseResult


@dataclass
class HeadersResult(BaseResult):

    target: str = ""

    final_url: str = ""

    status_code: int = 0

    reason: str = ""

    headers: Dict[str, str] = field(default_factory=dict)

    cookies: Dict[str, str] = field(default_factory=dict)

    redirect_history: List[str] = field(default_factory=list)

    response_time: float = 0.0

    response_size: int = 0

    server: str = ""

    content_type: str = ""

    content_length: int = 0

    encoding: str = ""