from app.osint.collectors.technology import TechnologyCollector


def print_section(title: str):

    print(f"\n{title}")

    print("-" * len(title))


def main():

    collector = TechnologyCollector()

    target = "google.com"

    result = collector.collect(target)

    print("=" * 60)

    print(f"Target       : {result.target}")

    print(f"Success      : {result.success}")

    print(f"Error        : {result.error}")

    print(f"Status Code  : {result.status_code}")

    print(f"Final URL    : {result.final_url}")

    print(f"HTML Length  : {result.html_length}")

    print()

    print(f"Server       : {result.server}")

    print(f"Powered By   : {result.powered_by}")

    print(f"Generator    : {result.generator}")

    print_section("Detected Technologies")

    if result.technologies:

        for technology in sorted(result.technologies):

            print(f"• {technology}")

    else:

        print("None")

    print_section("HTTP Headers")

    if result.headers:

        for key, value in sorted(result.headers.items()):

            print(f"{key}: {value}")

    else:

        print("None")

    print("=" * 60)


if __name__ == "__main__":

    main()