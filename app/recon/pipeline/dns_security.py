from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed
from dataclasses import dataclass

from app.core.logging.logger import get_logger

from app.recon.models.subdomain import Subdomain
from app.recon.security import DNSSecurityClient
from app.recon.security.dnssec import DNSSECClient
from app.recon.security.dnssec import DNSSECResult


logger = get_logger(__name__)


@dataclass(slots=True)
class DNSSecurityResult:

    spf: str | None

    dmarc: str | None

    dkim: list[str]

    caa: list[str]

    dnssec: DNSSECResult


class DNSSecurityPipeline:

    def __init__(
        self,
        max_workers: int = 30,
    ):

        self.security = DNSSecurityClient()

        self.dnssec = DNSSECClient()

        self.max_workers = max_workers

    def analyze(
        self,
        subdomains: list[Subdomain],
    ) -> list[Subdomain]:

        logger.info(
            "Starting DNS Security Pipeline."
        )

        cache: dict[
            str,
            DNSSecurityResult,
        ] = {}

        root_domains = {

            subdomain.root_domain

            for subdomain in subdomains

        }

        with ThreadPoolExecutor(
            max_workers=self.max_workers,
        ) as executor:

            futures = {

                executor.submit(
                    self._collect,
                    root_domain,
                ): root_domain

                for root_domain in root_domains

            }

            for future in as_completed(futures):

                root_domain = futures[future]

                try:

                    cache[root_domain] = future.result()

                except Exception as e:

                    logger.exception(

                        "DNS Security failed for %s",

                        root_domain,

                    )

                    cache[root_domain] = DNSSecurityResult(

                        spf=None,

                        dmarc=None,

                        dkim=[],

                        caa=[],

                        dnssec=DNSSECResult(),

                    )

        for subdomain in subdomains:

            security = cache.get(
                subdomain.root_domain
            )

            if security is None:

                continue

            subdomain.spf = (
                security.spf
            )

            subdomain.dmarc = (
                security.dmarc
            )

            subdomain.dkim = (
                security.dkim.copy()
            )

            subdomain.caa = (
                security.caa.copy()
            )

            subdomain.dnssec = (
                security.dnssec
            )

        logger.info(
            "DNS Security Pipeline completed."
        )

        return subdomains

    def _collect(
        self,
        root_domain: str,
    ) -> DNSSecurityResult:

        logger.info(
            "Collecting DNS Security for %s",
            root_domain,
        )

        return DNSSecurityResult(

            spf=self.security.resolve_spf(
                root_domain,
            ),

            dmarc=self.security.resolve_dmarc(
                root_domain,
            ),

            dkim=self.security.resolve_dkim(
                root_domain,
            ),

            caa=self.security.resolve_caa(
                root_domain,
            ),

            dnssec=self.dnssec.analyze(
                root_domain,
            ),

        )