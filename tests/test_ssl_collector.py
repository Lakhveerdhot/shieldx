from app.osint.collectors import SSLCollector


collector = SSLCollector()

result = collector.collect("google.com")

print("=" * 60)

print("Success:", result.success)

print("Error:", result.error)

print("Target:", result.target)

print("Subject:", result.subject)

print("Issuer:", result.issuer)

print("Version:", result.version)

print("Serial Number:", result.serial_number)

print("Valid From:", result.not_before)

print("Valid Until:", result.not_after)

print("Expired:", result.expired)

print("Days Remaining:", result.days_remaining)

print("Subject Alternative Names:")

for san in result.subject_alt_names:

    print(" -", san)

print("=" * 60)