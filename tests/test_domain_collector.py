from app.osint.collectors import DomainCollector

collector = DomainCollector()

result = collector.collect("google.com")

print("\nSuccess:", result.success)

print("Target:", result.target)

print("Hostname:", result.hostname)

print("\nIPv4")

for ip in result.ipv4_addresses:
    print(ip)

print("\nIPv6")

for ip in result.ipv6_addresses:
    print(ip)

if result.error:
    print(result.error)