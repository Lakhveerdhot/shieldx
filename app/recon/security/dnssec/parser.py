import dns.rdatatype

from .models import DNSSECResult


class DNSSECParser:

    def parse(
        self,
        result: DNSSECResult,
        response,
        expected_type: str,
    ) -> None:

        sections = (
            response.answer,
            response.authority,
            response.additional,
        )

        for section in sections:

            for rrset in section:

                rdtype = rrset.rdtype

                if rdtype == dns.rdatatype.DNSKEY:

                    result.dnskey = True

                    continue

                if rdtype == dns.rdatatype.DS:

                    result.ds = True

                    continue

                if rdtype == dns.rdatatype.NSEC:

                    result.nsec = True

                    continue

                if rdtype == dns.rdatatype.NSEC3PARAM:

                    result.nsec3 = True

                    continue

                if rdtype != dns.rdatatype.RRSIG:

                    continue

                for record in rrset:

                    covered = dns.rdatatype.to_text(
                        record.type_covered
                    )

                    if covered == expected_type:

                        result.rrsig = True