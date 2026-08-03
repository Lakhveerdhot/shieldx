import secrets

import dns.resolver


DOMAIN = "google.com"


resolver = dns.resolver.Resolver()

print("=" * 80)
print("Using Nameservers")
print("=" * 80)

for ns in resolver.nameservers:
    print(ns)

print()

resolver.timeout = 5
resolver.lifetime = 5


hostname = (
    f"{secrets.token_hex(10)}.{DOMAIN}"
)

print("=" * 80)

print("Testing Wildcard DNS")

print("=" * 80)

print()

print("Hostname")

print(hostname)

print()

for record in ("A", "AAAA", "CNAME"):

    print("-" * 40)

    print(record)

    print("-" * 40)

    try:

        answers = resolver.resolve(
            hostname,
            record,
        )

        for answer in answers:

            print(answer)

    except Exception as e:

        print(type(e).__name__)