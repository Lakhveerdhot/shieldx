from app.recon.pipeline.active_pipeline import ActivePipeline
from app.recon.pipeline.confidence import ConfidenceEngine
from app.recon.pipeline.dns_validator import DNSValidator
from app.recon.pipeline.merger import ResultMerger
from app.recon.pipeline.passive_pipeline import PassivePipeline
from app.recon.registry.provider_registry import ProviderRegistry


class SubdomainService:

    def __init__(self):

        self.passive = PassivePipeline(
            ProviderRegistry.passive()
        )

        self.active = ActivePipeline(
            ProviderRegistry.active()
        )

        self.merger = ResultMerger()

        self.validator = DNSValidator()

    def discover(self, target):

        passive = self.passive.run(
            target
        )

        active = self.active.run(
            target
        )

        merged = self.merger.merge(
            passive + active
        )

        validated = self.validator.validate(
            merged
        )

        return validated