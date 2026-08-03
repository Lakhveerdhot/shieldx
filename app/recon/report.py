from app.recon.models.result import ReconResult

HOSTNAME_WIDTH = 40

IP_WIDTH = 18

RESOLVED_WIDTH = 10

SOURCE_WIDTH = 60

CONFIDENCE_WIDTH = 10

SECTION_SEPARATOR = "-" * 15

LABEL_WIDTH = 12

class ReconReport:

    @staticmethod
    def print(
        result: ReconResult,
    ):

        target = result.target

        print("\n========== TARGET ==========\n")

        print(f"Scan ID        : {target.scan_id}")
        print(f"Started At     : {target.started_at}")

        print(f"Original Input : {target.original_input}")
        print(f"Normalized URL : {target.normalized_url}")

        print(f"Target Type    : {target.target_type.value}")
        print(f"Scope          : {target.scope_type.value}")

        print(f"Scheme         : {target.scheme}")
        print(f"Netloc         : {target.netloc}")
        print(f"Hostname       : {target.hostname}")
        print(f"Root Domain    : {target.root_domain}")
        print(f"Subdomain      : {target.subdomain}")

        print(f"Port           : {target.port}")
        print(f"Path           : {target.path}")
        print(f"Query          : {target.query}")
        print(f"Fragment       : {target.fragment}")

        print(f"HTTPS          : {target.is_https}")
        print(f"IP             : {target.is_ip}")
        print(f"Private IP     : {target.is_private}")
        print(f"Localhost      : {target.is_localhost}")


        print("\n========== ROOT DOMAIN SECURITY ==========\n")

        if result.subdomains:

            root = result.subdomains[0]

            print(f"Root Domain   : {root.root_domain}")

            print(
                f"Wildcard DNS  : "
                f"{'Yes' if root.wildcard else 'No'}"
            )

            if root.dnssec:

                print(
                    f"DNSSEC        : "
                    f"{'Enabled' if root.dnssec.enabled else 'Disabled'}"
                )

                print(
                    f"DNSKEY        : "
                    f"{'Yes' if root.dnssec.dnskey else 'No'}"
                )

                print(
                    f"DS            : "
                    f"{'Yes' if root.dnssec.ds else 'No'}"
                )

                print(
                    f"RRSIG         : "
                    f"{'Yes' if root.dnssec.rrsig else 'No'}"
                )

                print(
                    f"NSEC          : "
                    f"{'Yes' if root.dnssec.nsec else 'No'}"
                )

                print(
                    f"NSEC3         : "
                    f"{'Yes' if root.dnssec.nsec3 else 'No'}"
                )

        else:

            print(
                "No security information available."
            )



        print("\n========== SUBDOMAINS ==========\n")

        if result.subdomains:

            print(
                f"{'#':>3} "
                f"{'Hostname':<{HOSTNAME_WIDTH}}"
                f"{'IPv4':<{IP_WIDTH}}"
                f"{'Resolved':<{RESOLVED_WIDTH}}"
                f"{'Sources':<{SOURCE_WIDTH}}"
                f"{'Confidence':<{CONFIDENCE_WIDTH}}"
            )

            print(
                "-"
                * (
                    3
                    + HOSTNAME_WIDTH
                    + IP_WIDTH
                    + RESOLVED_WIDTH
                    + SOURCE_WIDTH
                    + CONFIDENCE_WIDTH
                    + 8
                )
            )

            for index, subdomain in enumerate(
                result.subdomains,
                start=1,
            ):

                ipv4 = (
                    subdomain.ipv4
                    or "-"
                )

                resolved = (
                    "Yes"
                    if subdomain.resolved
                    else "No"
                )

                sources = ", ".join(
                    sorted(
                        subdomain.sources
                    )
                )

                if not sources:

                    sources = "Unknown"

                print(

                    f"{index:>3} "

                    f"{subdomain.hostname:<{HOSTNAME_WIDTH}}"

                    f"{ipv4:<{IP_WIDTH}}"

                    f"{resolved:<{RESOLVED_WIDTH}}"

                    f"{sources:<{SOURCE_WIDTH}}"

                    f"{subdomain.confidence:>3}%"

                )

                print()

                has_dns_records = any(

                    (

                        subdomain.ipv6,

                        subdomain.cname,

                        subdomain.ptr,

                        subdomain.mx,

                        subdomain.ns,

                        subdomain.txt,

                        subdomain.soa,

                    )

                )

                if has_dns_records:

                    print(f"{'':>5}DNS Records")

                    print(f"{'':>5}{SECTION_SEPARATOR}")

                if subdomain.ipv6:

                    print(
                        f"{'':>5}IPv6 : {subdomain.ipv6}"
                    )

                if subdomain.cname:

                    print(
                        f"{'':>5}{'CNAME':<{LABEL_WIDTH}}: {subdomain.cname}"
                    )

                if subdomain.ptr:

                    print(
                        f"{'':>5}{'PTR':<{LABEL_WIDTH}}: {subdomain.ptr}"
                    )

                if subdomain.mx:

                    print(
                        f"{'':>5}{'MX':<{LABEL_WIDTH}}:"
                    )

                    for record in subdomain.mx:

                        print(
                            f"{'':>12}- {record}"
                        )

                if subdomain.ns:

                    print(
                        f"{'':>5}{'NS':<{LABEL_WIDTH}}:"
                    )

                    for record in subdomain.ns:

                        print(
                            f"{'':>12}- {record}"
                        )

                if subdomain.txt:

                    print(
                        f"{'':>5}{'TXT':<{LABEL_WIDTH}}:"
                    )

                    for record in subdomain.txt:

                        print(
                            f"{'':>12}- {record}"
                        )

                if subdomain.soa:

                    print(
                        f"{'':>5}{'SOA':<{LABEL_WIDTH}}: {subdomain.soa}"
                    )

                print()

                if subdomain.cdn:

                    print()

                    print(
                        f"{'':>5}CDN"
                    )

                    print(
                        f"{'':>5}{SECTION_SEPARATOR}"
                    )

                    print(
                        f"{'':>5}{'Provider':<{LABEL_WIDTH}}: {subdomain.cdn}"
                    )

                    print(
                        f"{'':>5}{'Source':<{LABEL_WIDTH}}: {subdomain.cdn_source}"
                    )

                    print(
                        f"{'':>5}{'Confidence':<{LABEL_WIDTH}}: "
                        f"{subdomain.cdn_confidence}%"
                    )

                has_email_security = any(

                    (

                        subdomain.spf,

                        subdomain.dmarc,

                        subdomain.dkim,

                        subdomain.caa,

                    )

                )

                if has_email_security:

                    print()

                    print(f"{'':>5}Email Security")

                    print(f"{'':>5}{SECTION_SEPARATOR}")


                if subdomain.spf:

                    print(
                        f"{'':>5}{'SPF':<{LABEL_WIDTH}}: {subdomain.spf}"
                    )

                if subdomain.dmarc:

                    print(
                        f"{'':>5}{'DMARC':<{LABEL_WIDTH}}: {subdomain.dmarc}"
                    )

                if subdomain.dkim:

                    print(
                        f"{'':>5}{'DKIM':<{LABEL_WIDTH}}:"
                    )

                    for record in subdomain.dkim:

                        print(
                            f"{'':>12}- {record}"
                        )

                if subdomain.caa:

                    print(
                        f"{'':>5}{'CAA':<{LABEL_WIDTH}}:"
                    )

                    for record in subdomain.caa:

                        print(
                            f"{'':>12}- {record}"
                        )

        else:

            print(
                "No subdomains discovered."
            )

        print("\n========== STATISTICS ==========\n")

        stats = result.statistics

        print(
            f"Total       : {stats.get('total', 0)}"
        )

        print(
            f"Resolved    : {stats.get('resolved', 0)}"
        )

        print(
            f"Unresolved  : {stats.get('unresolved', 0)}"
        )

        print(
            "\nProvider Statistics\n"
        )

        for source, count in sorted(
            stats.get(
                "sources",
                {},
            ).items()
        ):

            print(
                f"  {source:<20}{count}"
            )