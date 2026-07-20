# from dataclasses import dataclass, field
# from datetime import datetime


# @dataclass(slots=True)
# class BaseResult:
#     success: bool
#     collected_at: datetime = field(default_factory=datetime.utcnow)
#     error: str | None = None



from dataclasses import dataclass
from typing import Optional


@dataclass
class BaseResult:

    success: bool = False

    error: Optional[str] = None