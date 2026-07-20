from app.osint.collectors import SitemapCollector


def main():

    collector = SitemapCollector()

    result = collector.collect("google.com")

    print("=" * 60)

    print("Success:", result.success)

    print("Error:", result.error)

    print("Target:", result.target)

    print("Exists:", result.exists)

    print("Status Code:", result.status_code)

    print("\nURLs Found:")

    if result.urls:

        for url in result.urls:

            print(" -", url)

    else:

        print(" None")

    print("\nChild Sitemaps:")
    if result.sitemaps:
        for sitemap in result.sitemaps:
            print(" -", sitemap)
    else:
        print(" None")

    print("\nTotal URLs:", len(result.urls))

    print("=" * 60)


if __name__ == "__main__":

    main()