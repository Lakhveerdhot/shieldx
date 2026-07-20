import xml.etree.ElementTree as ET

from app.osint.clients import HTTPClient
from app.osint.models import SitemapResult

from .base import BaseCollector


class SitemapCollector(BaseCollector):

    def __init__(self):

        super().__init__()

        self.client = HTTPClient()

    def collect(self, target):

        result = SitemapResult()

        result.target = target

        try:

            if not target.startswith(("http://", "https://")):

                target = f"https://{target}"

            url = target.rstrip("/") + "/sitemap.xml"

            response = self.client.get(url)

            result.status_code = response.status_code

            result.exists = response.status_code == 200

            if result.exists:

                result.success = True

                result.raw_content = response.text

                return result

                root = ET.fromstring(response.text)

                namespace = {}

                if root.tag.startswith("{"):

                    uri = root.tag.split("}")[0][1:]

                    namespace["sm"] = uri

                # Normal sitemap
                if root.tag.endswith("urlset"):

                    for node in root.findall("sm:url", namespace):

                        location = node.find("sm:loc", namespace)

                        if location is not None:

                            result.urls.append(location.text)

                # Sitemap Index
                elif root.tag.endswith("sitemapindex"):

                    for node in root.findall("sm:sitemap", namespace):

                        location = node.find("sm:loc", namespace)

                        if location is not None:

                            result.sitemaps.append(location.text)

            else:

                result.success = False

        except Exception as error:

            result.success = False

            result.error = str(error)

        return result