class WildcardError(Exception):
    """Base Wildcard exception."""


class WildcardDetectionError(
    WildcardError,
):
    """Wildcard detection failed."""