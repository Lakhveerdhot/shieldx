from app.osint.clients import WhoisClient
from app.osint.collectors.base import BaseCollector
from app.osint.models import WhoisResult


class WhoisCollector(BaseCollector):

    def __init__(self):

        super().__init__()

        self.client = WhoisClient()

    def collect(self, target: str) -> WhoisResult:

        result = WhoisResult(
            success=False,
            target=target,
        )

        try:

            data = self.client.lookup(target)

            result.domain_name = data.get("domain_name", "")

            result.registrar = data.get("registrar", "")

            result.registrant = data.get("name", "")

            result.creation_date = self._get_first(
                data.get("creation_date")
            )

            result.expiration_date = self._get_first(
                data.get("expiration_date")
            )

            result.updated_date = self._get_first(
                data.get("updated_date")
            )

            result.name_servers = self._to_list(
                data.get("name_servers")
            )

            result.status = self._to_list(
                data.get("status")
            )

            result.dnssec = data.get(
                "dnssec",
                "",
            )

            result.emails = self._to_list(
                data.get("emails")
            )

            result.abuse_contact = data.get(
                "abuse_contact_email",
                "",
            )

            result.raw_data = dict(data)

            result.success = True

        except Exception as error:

            result.error = str(error)

        return result

    @staticmethod
    def _to_list(value):

        if value is None:
            return []

        if isinstance(value, list):
            return sorted(
                {
                    str(item)
                    for item in value
                    if item
                }
            )

        return [str(value)]

    @staticmethod
    def _get_first(value):

        if isinstance(value, list):

            if value:
                return value[0]

            return None

        return value