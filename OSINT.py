"""
ShieldX OSINT Module
Main CLI Entry Point
"""

from urllib.parse import urlparse

from app.osint.engine import OSINTEngine
from app.reports.console_report import ConsoleReport


class ShieldXOSINTCLI:
    """Command Line Interface for the ShieldX OSINT Engine."""

    LINE = "=" * 70

    @classmethod
    def run(cls):
        """Start the CLI."""

        cls._banner()

        target = cls._get_target()

        print("\nStarting OSINT Scan...\n")

        engine = OSINTEngine()

        try:
            result = engine.scan(target)
            ConsoleReport.display(result)

        except KeyboardInterrupt:
            print("\n\nScan cancelled by user.")

        except Exception as e:
            print(f"\nUnexpected Error: {e}")

    @classmethod
    def _banner(cls):
        """Display application banner."""

        print()
        print(cls.LINE)
        print(" " * 22 + "ShieldX OSINT Scanner")
        print(cls.LINE)

        print("\nExamples:")
        print("  google.com")
        print("  ptu.ac.in")
        print("  microsoft.com")
        print("  https://example.com")

    @classmethod
    def _get_target(cls):
        """Ask the user for a valid target."""

        while True:

            target = input("\nEnter Target Domain or URL: ").strip()

            if not target:
                print("Target cannot be empty.\n")
                continue

            target = cls._normalize_target(target)

            if target:
                return target

            print("Invalid domain or URL. Please try again.\n")

    @staticmethod
    def _normalize_target(target: str):
        """
        Convert a URL into a clean hostname.

        Examples:
            https://google.com
            http://google.com/login
            google.com
        """

        if "://" not in target:
            target = "https://" + target

        parsed = urlparse(target)

        if not parsed.netloc:
            return None

        hostname = parsed.netloc.lower()

        if hostname.startswith("www."):
            hostname = hostname[4:]

        return hostname


if __name__ == "__main__":
    ShieldXOSINTCLI.run()