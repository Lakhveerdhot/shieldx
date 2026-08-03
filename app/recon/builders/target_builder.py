from ipaddress import ip_address
from urllib.parse import urlparse
import tldextract
from app.core.exceptions.exceptions import InvalidTargetException
from app.core.validation.target_validator import TargetValidator
from app.recon.models.enums import ScopeType, TargetType
from app.recon.models.target import Target
from app.core.logging.logger import get_logger

logger = get_logger(__name__)


class TargetBuilder:

    DEFAULT_HTTP_PORT = 80
    DEFAULT_HTTPS_PORT = 443

    @classmethod
    def build(cls, user_input: str) -> Target:

        logger.info("Building target object.")

        try:
            user_input = TargetValidator.validate(user_input)
            logger.info("Input validated successfully.")

            logger.info("Parsing target URL.")

            parsed = urlparse(user_input)

            hostname = (parsed.hostname or "").lower()

            netloc = parsed.netloc

            scheme = parsed.scheme.lower()

            port = parsed.port

            if port is None:
                port = (
                    cls.DEFAULT_HTTPS_PORT
                    if scheme == "https"
                    else cls.DEFAULT_HTTP_PORT
                )

            normalized_url = parsed.geturl()

            path = parsed.path or "/"

            query = parsed.query or None

            fragment = parsed.fragment or None

            is_https = scheme == "https"

            is_ip = cls._is_ip(hostname)

            is_private = False

            is_localhost = False

            root_domain = ""

            subdomain = None

            if is_ip:

                ip = ip_address(hostname)

                is_private = ip.is_private

                is_localhost = ip.is_loopback

                root_domain = hostname

                target_type = (
                    TargetType.IPV4
                    if ip.version == 4
                    else TargetType.IPV6
                )

            elif hostname == "localhost":

                is_localhost = True

                root_domain = hostname

                target_type = TargetType.LOCALHOST

            else:

                extracted = tldextract.extract(hostname)

                root_domain = (
                    f"{extracted.domain}.{extracted.suffix}"
                    if extracted.suffix
                    else extracted.domain
                )

                subdomain = extracted.subdomain or None

                target_type = (
                    TargetType.SUBDOMAIN
                    if subdomain
                    else TargetType.DOMAIN
                )

            scope_type = ScopeType.SINGLE_HOST

            logger.info(f"Hostname: {hostname}")
            logger.info(f"Scheme: {scheme}")
            logger.info(f"Port: {port}")
            logger.info(f"Target Type: {target_type.value}")
            logger.info(f"Scope Type: {scope_type.value}")

            target = Target(
                original_input=user_input,
                normalized_url=normalized_url,
                netloc=netloc,
                target_type=target_type,
                scope_type=scope_type,
                scheme=scheme,
                hostname=hostname,
                root_domain=root_domain,
                subdomain=subdomain,
                port=port,
                path=path,
                query=query,
                fragment=fragment,
                is_ip=is_ip,
                is_private=is_private,
                is_localhost=is_localhost,
                is_https=is_https,
            )

            logger.info("Target object created successfully.")

            return target

        except InvalidTargetException:
            logger.exception("Target validation failed.")
            raise

        except Exception as e:
            logger.exception("Unexpected error while building target object.")
            raise InvalidTargetException(
                f"Failed to build target object: {e}"
            ) from e

    @staticmethod
    def _is_ip(value: str) -> bool:

        try:
            ip_address(value)
            return True

        except ValueError:
            return False