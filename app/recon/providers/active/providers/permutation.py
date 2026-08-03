from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed

from app.core.logging.logger import get_logger

from app.recon.providers.active.generators import (
    PermutationGenerator,
)
from app.recon.providers.active.resolver import (
    DNSResolver,
)
from app.recon.models.subdomain import (
    Subdomain,
)
from app.recon.models.target import Target
from app.recon.providers.base import BaseProvider

logger = get_logger(__name__)


class PermutationProvider(BaseProvider):

    name = "Permutation"

    def __init__(self):

        self.generator = PermutationGenerator()

        self.resolver = DNSResolver()

    def discover(
        self,
        target: Target,
    ) -> list[Subdomain]:

        candidates = self.generator.generate(
            target.root_domain
        )

        logger.info(
            f"Generated {len(candidates)} permutations."
        )

        discovered = []

        with ThreadPoolExecutor(
            max_workers=50
        ) as executor:

            futures = {

                executor.submit(
                    self.resolver.resolve,
                    hostname,
                ): hostname

                for hostname in candidates

            }

            for future in as_completed(futures):

                hostname = futures[future]

                resolved, ip = future.result()

                if not resolved:

                    continue

                discovered.append(

                    Subdomain(

                        hostname=hostname,

                        root_domain=target.root_domain,

                        ipv4=ip,

                        resolved=True,

                        sources=[self.name],

                        discovery_method="Permutation",

                        confidence=90,

                    )

                )

        logger.info(
            f"Permutation discovered "
            f"{len(discovered)} hosts."
        )

        return discovered