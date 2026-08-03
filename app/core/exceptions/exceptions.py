"""
ShieldX Custom Exceptions
"""


class ShieldXError(Exception):
    """Base exception for the application."""

    pass


class ConfigurationError(ShieldXError):
    """Raised when application configuration is invalid."""

    pass


class DatabaseError(ShieldXError):
    """Raised for database related errors."""

    pass


class ScanError(ShieldXError):
    """Raised when a scan fails."""

    pass


class OSINTError(ShieldXError):
    """Raised when the OSINT engine encounters an error."""

    pass


class ReconError(ShieldXError):
    """Raised when the Recon engine encounters an error."""

    pass


class ReportError(ShieldXError):
    """Raised when report generation fails."""

    pass


class ValidationError(ShieldXError):
    """Raised when input validation fails."""

    pass

class InvalidTargetException(Exception):
    """Raised when the supplied target is invalid."""
    pass


class InvalidURLException(Exception):
    """Raised when the URL is invalid."""
    pass


class InvalidIPAddressException(Exception):
    """Raised when the IP address is invalid."""
    pass