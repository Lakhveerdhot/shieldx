from app.recon.models.subdomain import Subdomain


class ResultMerger:

    def merge(
        self,
        results: list[Subdomain],
    ) -> list[Subdomain]:

        merged = {}

        for subdomain in results:

            hostname = subdomain.hostname.lower()

            if hostname not in merged:

                merged[hostname] = subdomain

                continue

            existing = merged[hostname]

            existing.sources = sorted(

                set(existing.sources)

                |

                set(subdomain.sources)

            )

            existing.resolved = (

                existing.resolved

                or

                subdomain.resolved

            )

            if existing.ipv4 is None:

                existing.ipv4 = subdomain.ipv4

        return list(
            merged.values()
        )