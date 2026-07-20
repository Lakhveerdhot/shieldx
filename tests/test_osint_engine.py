from app.osint.engine import OSINTEngine
from app.reports.console_report import ConsoleReport


def main():

    engine = OSINTEngine()

    result = engine.scan("google.com")

    print("=" * 70)

    print("=" * 70)

    print()

    ConsoleReport.display(result)


if __name__ == "__main__":

    main()


