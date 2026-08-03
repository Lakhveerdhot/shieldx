from app.recon.models.subdomain import (
    Subdomain,
)


class StatisticsEngine:

    def generate(
        self,
        subdomains: list[Subdomain],
    ) -> dict:

        stats = {

            "total": len(subdomains),

            "resolved": 0,

            "unresolved": 0,

            "sources": {},

        }

        for subdomain in subdomains:

            if subdomain.resolved:

                stats["resolved"] += 1

            else:

                stats["unresolved"] += 1

            for source in subdomain.sources:

                stats["sources"].setdefault(

                    source,

                    0,

                )

                stats["sources"][source] += 1

        return stats