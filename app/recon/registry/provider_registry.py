from app.recon.providers.passive.crtsh import CRTSHProvider
from app.recon.providers.passive.rapiddns import RapidDNSProvider
from app.recon.providers.passive.hackertarget import HackerTargetProvider
from app.recon.providers.passive.alienvault import AlienVaultProvider
from app.recon.providers.passive.virustotal import VirusTotalProvider
from app.recon.providers.active.providers.dns_bruteforce import (
    DNSBruteforceProvider,
)

from app.recon.providers.active.providers.permutation import (
    PermutationProvider,
)

from app.recon.providers.active.providers.reverse_dns import (
    ReverseDNSProvider,
)

class ProviderRegistry:

    @staticmethod
    def passive():

        return [

            CRTSHProvider(),

            RapidDNSProvider(),

            HackerTargetProvider(),

            AlienVaultProvider(),

            VirusTotalProvider(),

        ]

    @staticmethod
    def active():

        return [

            DNSBruteforceProvider(),

            PermutationProvider(),

            ReverseDNSProvider(),

        ]