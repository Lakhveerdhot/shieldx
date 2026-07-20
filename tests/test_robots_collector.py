from app.osint.collectors import RobotsCollector


def main():

    collector = RobotsCollector()

    result = collector.collect("google.com")

    print("=" * 60)

    print("Success:", result.success)

    print("Error:", result.error)

    print("Target:", result.target)

    print("Exists:", result.exists)

    print("Status Code:", result.status_code)

    print("\nDisallow Rules:")

    if result.disallow:

        for rule in result.disallow:

            print(" -", rule)

    else:

        print(" None")

    print("\nAllow Rules:")

    if result.allow:

        for rule in result.allow:

            print(" -", rule)

    else:

        print(" None")

    print("\nSitemaps:")

    if result.sitemaps:

        for sitemap in result.sitemaps:

            print(" -", sitemap)

    else:

        print(" None")

    print("=" * 60)


if __name__ == "__main__":

    main()