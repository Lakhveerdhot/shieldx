from app.osint.collectors import HeadersCollector


def main():

    collector = HeadersCollector()

    result = collector.collect("google.com")

    print("=" * 60)

    print("Success:", result.success)

    print("Error:", result.error)

    print("Target:", result.target)

    print("Final URL:", result.final_url)

    print("Status:", result.status_code, result.reason)

    print("Server:", result.server)

    print("Content-Type:", result.content_type)

    print("Content-Length:", result.content_length)

    print("Encoding:", result.encoding)

    print("Response Time:", f"{result.response_time:.3f} sec")

    print("Response Size:", result.response_size, "bytes")

    print("\nRedirect History:")

    if result.redirect_history:

        for url in result.redirect_history:
            print(" -", url)

    else:
        print(" None")

    print("\nCookies:")

    if result.cookies:

        for name, value in result.cookies.items():
            print(f" - {name}: {value}")

    else:
        print(" None")

    print("\nResponse Headers:")

    for key, value in result.headers.items():
        print(f"{key}: {value}")

    print("=" * 60)


if __name__ == "__main__":
    main()