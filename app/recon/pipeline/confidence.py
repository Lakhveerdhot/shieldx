from app.recon.models.subdomain import Subdomain


class ConfidenceEngine:

    def calculate(
        self,
        subdomains: list[Subdomain],
    ) -> list[Subdomain]:

        for subdomain in subdomains:

            provider_score = (

                len(
                    subdomain.sources
                )

                * 10

            )

            confidence = 40

            if subdomain.resolved:

                confidence += 30

            confidence += provider_score

            subdomain.confidence = min(
                confidence,
                100,
            )

        return subdomains