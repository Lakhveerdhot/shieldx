import dns.flags
import dns.message
import dns.query
import dns.rdatatype
import dns.rcode
from app.core.logging.logger import get_logger

from .exceptions import DNSSECError


logger = get_logger(__name__)


class DNSSECQuery:

    DEFAULT_SERVER = "8.8.8.8"

    DEFAULT_PORT = 53

    DEFAULT_TIMEOUT = 5

    def query(
        self,
        domain: str,
        record_type: str,
    ):

        try:

            request = dns.message.make_query(

                qname=domain,

                rdtype=dns.rdatatype.from_text(
                    record_type
                ),

                use_edns=True,

            )

            request.want_dnssec(True)

            response = dns.query.udp(

                q=request,

                where=self.DEFAULT_SERVER,

                timeout=self.DEFAULT_TIMEOUT,

                port=self.DEFAULT_PORT,

            )

            if response.rcode() != dns.rcode.NOERROR:

                raise DNSSECError(

                    f"{record_type} query failed: "

                    f"{dns.rcode.to_text(response.rcode())}"

                )

            if response.flags & dns.flags.TC:

                response = dns.query.tcp(

                    q=request,

                    where=self.DEFAULT_SERVER,

                    timeout=self.DEFAULT_TIMEOUT,

                    port=self.DEFAULT_PORT,

                )

            return response

        except Exception as e:

            logger.exception(e)

            raise DNSSECError(str(e))