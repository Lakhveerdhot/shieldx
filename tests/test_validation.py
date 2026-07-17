from app.core import Validator

print("Domain Tests")
print("----------------")

print(Validator.is_valid_domain("google.com"))
print(Validator.is_valid_domain("ptu.ac.in"))
print(Validator.is_valid_domain("abcd"))


print("\nIP Tests")
print("----------------")

print(Validator.is_valid_ip("192.168.1.10"))
print(Validator.is_valid_ip("999.999.999.999"))


print("\nURL Tests")
print("----------------")

print(Validator.is_valid_url("https://google.com"))
print(Validator.is_valid_url("http://localhost:3000"))
print(Validator.is_valid_url("abcd"))