import ipaddress
import re
from urllib.parse import urlparse


class Validator:
    """
    Validation helper for ShieldX.
    """

    DOMAIN_REGEX = re.compile(
        r"^(?!-)(?:[A-Za-z0-9-]{1,63}\.)+[A-Za-z]{2,}$"
    )

    @staticmethod
    def is_valid_domain(domain: str) -> bool:
        return bool(Validator.DOMAIN_REGEX.fullmatch(domain))

    @staticmethod
    def is_valid_ip(ip: str) -> bool:
        try:
            ipaddress.ip_address(ip)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_url(url: str) -> bool:
        parsed = urlparse(url)

        return (
            parsed.scheme in ("http", "https")
            and bool(parsed.netloc)
        )

    @staticmethod
    def normalize_target(target: str) -> str:
        return target.strip().lower()