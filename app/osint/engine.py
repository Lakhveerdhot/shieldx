from concurrent.futures import ThreadPoolExecutor, as_completed
import time
from app.osint.collectors.domain import DomainCollector
from app.osint.collectors.dns import DNSCollector
from app.osint.collectors.whois import WhoisCollector
from app.osint.collectors.ssl import SSLCollector
from app.osint.collectors.headers import HeadersCollector
from app.osint.collectors.robots import RobotsCollector
from app.osint.collectors.sitemap import SitemapCollector
from app.osint.collectors.technology import TechnologyCollector
from app.core.logging.logger import get_logger
from app.osint.models.result import OSINTResult


class OSINTEngine:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)
        self.collectors = {

            "domain": DomainCollector(),

            "dns": DNSCollector(),

            "whois": WhoisCollector(),

            "ssl": SSLCollector(),

            "headers": HeadersCollector(),

            "robots": RobotsCollector(),

            "sitemap": SitemapCollector(),

            "technology": TechnologyCollector(),

        }


    def scan(self, target: str) -> OSINTResult:

        start_time = time.perf_counter()

        self.logger.info(
            f"Starting OSINT scan for {target}"
        )

        result = OSINTResult(target=target)

        with ThreadPoolExecutor(max_workers=8) as executor:

            futures = {

                executor.submit(
                    collector.collect,
                    target
                ): name

                for name, collector in self.collectors.items()

            }

            for future in as_completed(futures):

                name = futures[future]

                try:

                    setattr(
                        result,
                        name,
                        future.result()
                    )

                except Exception as exception:

                    self.logger.error(
                        f"{name} collector failed: {exception}"
                    )

        self.logger.info(
            f"OSINT scan completed for {target}"
        )

        result.scan_duration = time.perf_counter() - start_time
        
        return result