from app.recon.builders.target_builder import TargetBuilder

from app.recon.models.result import ReconResult

from app.recon.pipeline.confidence import ConfidenceEngine
from app.recon.pipeline.dns_metadata import DNSMetadataPipeline
from app.recon.pipeline.dns_resolver import DNSResolver
from app.recon.pipeline.reverse_dns_resolver import (
    ReverseDNSResolver,
)
from app.recon.pipeline.statistics import StatisticsEngine

from app.recon.report import ReconReport
from app.recon.services.subdomain_service import (
    SubdomainService,
)
from app.recon.pipeline.wildcard_detector import (
    WildcardPipeline,
)
from app.recon.pipeline.cdn_detection import (
    CDNDetectionPipeline,
)
from app.recon.pipeline.dns_security import (
    DNSSecurityPipeline,
)

class ReconEngine:

    def __init__(self):

        self.subdomain_service = (
            SubdomainService()
        )

        self.dns_resolver = DNSResolver()

        self.reverse_dns = (
            ReverseDNSResolver()
        )

        self.dns_metadata = (
            DNSMetadataPipeline()
        )

        self.wildcard = WildcardPipeline()

        self.cdn = CDNDetectionPipeline()

        self.dns_security = (
            DNSSecurityPipeline()
        )

        self.confidence = (
            ConfidenceEngine()
        )

        self.statistics = (
            StatisticsEngine()
        )

    def run(
        self,
        target: str,
    ) -> ReconResult:

        target_model = TargetBuilder.build(
            target
        )

        result = ReconResult(
            target=target_model
        )

        subdomains = (
            self.subdomain_service.discover(
                target_model
            )
        )

        subdomains = (
            self.dns_resolver.resolve(
                subdomains
            )
        )

        subdomains = (
            self.reverse_dns.resolve(
                subdomains
            )
        )

        subdomains = (
            self.dns_metadata.collect(
                subdomains
            )
        )

        subdomains = (
            self.wildcard.detect(
                subdomains
            )
        )

        subdomains = (
            self.cdn.detect(
                subdomains
            )
        )

        subdomains = (
            self.dns_security.analyze(
                subdomains
            )
        )

        subdomains = (
            self.confidence.calculate(
                subdomains
            )
        )

        statistics = (
            self.statistics.generate(
                subdomains
            )
        )

        result.subdomains = subdomains

        result.statistics = statistics

        return result