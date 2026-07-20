from app.services import DNSManager


resolver = DNSManager.create_resolver()

print("Resolver Created")
print("Nameservers :", resolver.nameservers)
print("Timeout     :", resolver.timeout)
print("Lifetime    :", resolver.lifetime)

answer = resolver.resolve("google.com", "A")

print()

print("Google A Records")

for record in answer:

    print(record)