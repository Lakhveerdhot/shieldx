from app.osint.collectors import WhoisCollector


collector = WhoisCollector()

result = collector.collect("google.com")

print("=" * 60)

print("Success:", result.success)

print("Target:", result.target)

print("Domain:", result.domain_name)

print("Registrar:", result.registrar)

print("Registrant:", result.registrant)

print("Creation Date:", result.creation_date)

print("Expiration Date:", result.expiration_date)

print("Updated Date:", result.updated_date)

print("DNSSEC:", result.dnssec)

print("Name Servers:")

for server in result.name_servers:
    print("  -", server)

print("Status:")

for status in result.status:
    print("  -", status)

print("Emails:")

for email in result.emails:
    print("  -", email)

print("Abuse Contact:", result.abuse_contact)

print("=" * 60)