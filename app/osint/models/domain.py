from dataclasses import dataclass, field

from .base import BaseResult


@dataclass(slots=True)
class DomainResult(BaseResult):
    target: str = ""
    hostname: str = ""
    ipv4_addresses: list[str] = field(default_factory=list)
    ipv6_addresses: list[str] = field(default_factory=list)