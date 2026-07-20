from app.osint.collectors import DNSCollector

collector = DNSCollector()

result = collector.collect("google.com")

print("\nA Records")

for value in result.a_records:
    print(value)

print("\nAAAA Records")

for value in result.aaaa_records:
    print(value)

print("\nMX Records")

for value in result.mx_records:
    print(value)

print("\nNS Records")

for value in result.ns_records:
    print(value)

print("\nTXT Records")

for value in result.txt_records:
    print(value)

print("\nCNAME Records")

for value in result.cname_records:
    print(value)