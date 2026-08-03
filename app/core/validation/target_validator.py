from urllib.parse import urlparse

from app.core.exceptions.exceptions import InvalidTargetException


class TargetValidator:

    @staticmethod
    def validate(target: str) -> str:

        if not target:
            raise InvalidTargetException("Target cannot be empty.")

        target = target.strip()

        if not target.startswith(("http://", "https://")):
            target = f"https://{target}"

        parsed = urlparse(target)

        if not parsed.hostname:
            raise InvalidTargetException("Invalid target.")

        return target