from app.osint.models.result import OSINTResult
from datetime import datetime

class ConsoleReport:

    LINE = "=" * 70
    SECTION = "-" * 70

    @staticmethod
    def _field(label: str, value):
        print(f"{label:<20}: {value}")

    @staticmethod
    def _format_date(value):
        """
        Format dates into:
        15 Sep 1997
        """

        if value is None:
            return "N/A"

        if isinstance(value, list):
            value = value[0]

        if isinstance(value, datetime):
            return value.strftime("%d %b %Y")

        value = str(value)

        # ISO format (WHOIS)
        try:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
            return dt.strftime("%d %b %Y")
        except ValueError:
            pass

        # SSL format
        try:
            dt = datetime.strptime(value, "%b %d %H:%M:%S %Y GMT")
            return dt.strftime("%d %b %Y")
        except ValueError:
            pass

        return value

    @classmethod
    def display(cls, result: OSINTResult):

        print()
        print(cls.LINE)
        print(" " * 20 + "ShieldX OSINT Report")
        print(cls.LINE)

        cls._target(result)
        cls._domain(result)
        cls._dns(result)
        cls._whois(result)
        cls._ssl(result)
        cls._headers(result)
        cls._robots(result)
        cls._sitemap(result)
        cls._technology(result)
        cls._summary(result)

        print(cls.LINE)
        print("Scan Completed Successfully")
        print(cls.LINE)

    @classmethod
    def _target(cls, result):

        print("\nTarget")
        print(cls.SECTION)
        print(result.target)

    @classmethod
    def _domain(cls, result):

        domain = result.domain

        print("\nDomain")
        print(cls.SECTION)

        if not domain.success:
            print("Collection Failed")
            return

        cls._field("Hostname", domain.hostname)
        cls._field(
            "IPv4 Address",
            ", ".join(domain.ipv4_addresses) if domain.ipv4_addresses else "None"
        )
        cls._field(
            "IPv6 Address",
            ", ".join(domain.ipv6_addresses) if domain.ipv6_addresses else "None"
        )

    @classmethod
    def _list(cls, title: str, values):

        print()
        print(title)
        print("-" * len(title))

        if not values:
            print("  None")
            return

        for value in values:
            print(f"  • {value}")

    @classmethod
    def _dns(cls, result):

        dns = result.dns

        print("\nDNS")
        print(cls.SECTION)

        if not dns.success:
            print("Collection Failed")
            return

        cls._list("A Records", dns.a_records)

        cls._list("AAAA Records", dns.aaaa_records)

        cls._list("MX Records", dns.mx_records)

        cls._list("NS Records", dns.ns_records)

        cls._list("TXT Records", dns.txt_records)

        cls._list("CNAME Records", dns.cname_records)

    @classmethod
    def _whois(cls, result):

        whois = result.whois

        print("\nWHOIS")
        print(cls.SECTION)

        if not whois.success:
            print("Collection Failed")
            return

        cls._field("Registrar", whois.registrar)
        cls._field(
            "Created",
            cls._format_date(whois.creation_date)
        )

        cls._field(
            "Expires",
            cls._format_date(whois.expiration_date)
        )
        cls._field("DNSSEC", whois.dnssec)

    @classmethod
    def _ssl(cls, result):

        ssl = result.ssl

        print("\nSSL")
        print(cls.SECTION)

        if not ssl.success:
            print("Collection Failed")
            return

        cls._field("Issuer", ssl.issuer.get("organizationName", ""))
        cls._field("Common Name", ssl.subject.get("commonName", ""))
        cls._field(
            "Valid Until",
            cls._format_date(ssl.not_after)
        )

        cls._field(
            "Days Remaining",
            f"{ssl.days_remaining} days"
        )
        cls._field("Days Remaining", ssl.days_remaining)

    @classmethod
    def _headers(cls, result):

        headers = result.headers

        print("\nHeaders")
        print(cls.SECTION)

        if not headers.success:
            print("Collection Failed")
            return

        cls._field("Server", headers.server)
        cls._field("Status Code", headers.status_code)
        cls._field("Response Time", f"{headers.response_time:.2f} sec")

    @classmethod
    def _robots(cls, result):

        robots = result.robots

        print("\nRobots")
        print(cls.SECTION)

        if not robots.success:
            print("Collection Failed")
            return

        cls._field("Exists", "Yes" if robots.exists else "No")
        cls._field("Allow Rules", len(robots.allow))
        cls._field("Disallow Rules", len(robots.disallow))
        cls._field("Sitemaps", len(robots.sitemaps))

    @classmethod
    def _sitemap(cls, result):

        sitemap = result.sitemap

        print("\nSitemap")
        print(cls.SECTION)

        if not sitemap.success:
            print("Collection Failed")
            return

        cls._field("Exists", "Yes" if sitemap.exists else "No")
        cls._field("Sitemaps", len(sitemap.sitemaps))
        cls._field("URLs", len(sitemap.urls))

    @classmethod
    def _technology(cls, result):

        technology = result.technology

        print("\nTechnology")
        print(cls.SECTION)

        if not technology.success:
            print("Collection Failed")
            return

        cls._field("Server", technology.server)

        if technology.technologies:

            print("Technologies")

            for tech in technology.technologies:
                print(f"  • {tech}")


    @classmethod
    def _summary(cls, result):

        print("\nScan Summary")
        print(cls.SECTION)

        cls._field("Target", result.target)
        cls._field("Status", "Success")
        cls._field("Duration", f"{result.scan_duration:.2f} seconds")