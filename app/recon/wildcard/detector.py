import secrets
import string

import dns.flags
import dns.message
import dns.query
import dns.rdatatype

from app.core.logging.logger import get_logger

from .exceptions import WildcardDetectionError


logger = get_logger(__name__)


class WildcardDetector:

    DEFAULT_SERVER = "8.8.8.8"

    DEFAULT_PORT = 53

    DEFAULT_TIMEOUT = 5

    RECORDS = (
        "A",
        "AAAA",
        "CNAME",
    )

    def is_wildcard(
        self,
        root_domain: str,
    ) -> bool:

        hostname = (
            f"{self._random_label()}."
            f"{root_domain}"
        )

        logger.debug(
            "Checking wildcard DNS for %s",
            hostname,
        )

        for record in self.RECORDS:

            try:

                response = self._query(
                    hostname,
                    record,
                )

                if self._has_answer(
                    response,
                ):

                    logger.info(
                        "Wildcard DNS detected for %s",
                        root_domain,
                    )

                    return True

            except WildcardDetectionError:

                continue

        logger.info(
            "No wildcard DNS detected for %s",
            root_domain,
        )

        return False

    def _query(
        self,
        hostname: str,
        record_type: str,
    ):

        try:

            request = dns.message.make_query(

                qname=hostname,

                rdtype=dns.rdatatype.from_text(
                    record_type
                ),

            )

            response = dns.query.udp(

                q=request,

                where=self.DEFAULT_SERVER,

                port=self.DEFAULT_PORT,

                timeout=self.DEFAULT_TIMEOUT,

            )

            if response.flags & dns.flags.TC:

                response = dns.query.tcp(

                    q=request,

                    where=self.DEFAULT_SERVER,

                    port=self.DEFAULT_PORT,

                    timeout=self.DEFAULT_TIMEOUT,

                )

            return response

        except Exception as e:

            raise WildcardDetectionError(
                str(e)
            )

    @staticmethod
    def _has_answer(
        response,
    ) -> bool:

        return bool(
            response.answer
        )

    @staticmethod
    def _random_label(
        length: int = 20,
    ) -> str:

        alphabet = (

            string.ascii_lowercase

            +

            string.digits

        )

        return "".join(

            secrets.choice(
                alphabet,
            )

            for _ in range(length)

        )