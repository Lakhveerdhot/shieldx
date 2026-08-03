from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed
from pathlib import Path

from app.core.logging.logger import get_logger

from app.recon.providers.active.resolver import DNSResolver
from app.recon.models.subdomain import Subdomain
from app.recon.models.target import Target
from app.recon.providers.base import BaseProvider

logger = get_logger(__name__)


class DNSBruteforceProvider(BaseProvider):

    name = "DNS Bruteforce"

    def __init__(self):

        self.resolver = DNSResolver()

        self.wordlist = (

            Path(__file__).parent.parent

            / "wordlists"

            / "subdomains.txt"

        )

    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:

        hostnames = []

        with open(
            self.wordlist,
            encoding="utf-8",
        ) as f:

            for line in f:

                word = line.strip()

                if word:

                    hostnames.append(
                        f"{word}.{target.root_domain}"
                    )

        results = []

        with ThreadPoolExecutor(
            max_workers=50,
        ) as executor:

            futures = {

                executor.submit(
                    self.resolver.resolve,
                    hostname,
                ): hostname

                for hostname in hostnames

            }

            for future in as_completed(futures):

                hostname = futures[future]

                resolved, ip = future.result()

                if resolved:

                    results.append(

                        Subdomain(

                            hostname=hostname,

                            root_domain=target.root_domain,

                            ipv4=ip,

                            resolved=True,

                            sources=[self.name],

                            discovery_method="DNS Bruteforce",

                            confidence=90,

                        )

                    )

        logger.info(
            f"DNS Bruteforce found {len(results)} hosts."
        )

        return results