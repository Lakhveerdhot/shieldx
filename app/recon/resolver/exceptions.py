import dns.exception
import dns.resolver


class DNSResolutionError(Exception):
    """Base DNS resolution error."""


class DNSNXDOMAINError(DNSResolutionError):
    """NXDOMAIN."""


class DNSNoAnswerError(DNSResolutionError):
    """No Answer."""


class DNSNoNameserverError(DNSResolutionError):
    """No Nameservers."""


class DNSTimeoutError(DNSResolutionError):
    """Timeout."""


def map_exception(
    exc: Exception,
) -> DNSResolutionError:

    if isinstance(
        exc,
        dns.resolver.NXDOMAIN,
    ):
        return DNSNXDOMAINError()

    if isinstance(
        exc,
        dns.resolver.NoAnswer,
    ):
        return DNSNoAnswerError()

    if isinstance(
        exc,
        dns.resolver.NoNameservers,
    ):
        return DNSNoNameserverError()

    if isinstance(
        exc,
        dns.exception.Timeout,
    ):
        return DNSTimeoutError()

    return DNSResolutionError(str(exc))