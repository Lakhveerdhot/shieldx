from app.core.logging.logger import get_logger

from app.recon.models.subdomain import Subdomain

from .signatures import (
    CNAME_SIGNATURES,
)


logger = get_logger(__name__)


class CDNProvider:

    def detect(
        self,
        subdomain: Subdomain,
    ) -> None:

        provider = (
            self._from_cname(
                subdomain.cname
            )
        )

        if provider:

            subdomain.cdn = provider

            subdomain.cdn_source = (
                "CNAME"
            )

            subdomain.cdn_confidence = 95

            return

        provider = (
            self._from_ptr(
                subdomain.ptr
            )
        )

        if provider:

            subdomain.cdn = provider

            subdomain.cdn_source = (
                "PTR"
            )

            subdomain.cdn_confidence = 80

            return

        subdomain.cdn = None

        subdomain.cdn_source = None

        subdomain.cdn_confidence = 0

    def _from_cname(
        self,
        cname: str | None,
    ) -> str | None:

        if not cname:

            return None

        cname = cname.lower()

        for provider, signatures in (
            CNAME_SIGNATURES.items()
        ):

            for signature in signatures:

                if signature in cname:

                    return provider.title()

        return None

    def _from_ptr(
        self,
        ptr: str | None,
    ) -> str | None:

        if not ptr:

            return None

        ptr = ptr.lower()

        for provider, signatures in (
            CNAME_SIGNATURES.items()
        ):

            for signature in signatures:

                if signature in ptr:

                    return provider.title()

        return None