from app.core.logging.logger import get_logger

from .exceptions import DNSSECError
from .models import DNSSECResult
from .parser import DNSSECParser
from .query import DNSSECQuery


logger = get_logger(__name__)


class DNSSECClient:

    RECORDS = (

        "DNSKEY",

        "DS",

        "NSEC",

        "NSEC3PARAM",

    )

    def __init__(self):

        self.query = DNSSECQuery()

        self.parser = DNSSECParser()

    def analyze(
        self,
        domain: str,
    ) -> DNSSECResult:

        result = DNSSECResult()

        for record in self.RECORDS:

            try:

                response = self.query.query(

                    domain,

                    record,

                )

                self.parser.parse(

                    result,

                    response,

                    record,

                )

            except DNSSECError as e:

                logger.warning(

                    "%s lookup failed for %s : %s",

                    record,

                    domain,

                    e,

                )

        result.enabled = (

            result.dnskey

            or

            result.ds

            or

            result.rrsig

        )

        return result