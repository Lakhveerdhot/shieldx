from enum import Enum


class TargetType(str, Enum):
    DOMAIN = "Domain"
    SUBDOMAIN = "Subdomain"
    IPV4 = "IPv4"
    IPV6 = "IPv6"
    LOCALHOST = "Localhost"


class ScopeType(str, Enum):
    SINGLE_HOST = "Single Host"
    DOMAIN = "Domain"
    ORGANIZATION = "Organization"
    NETWORK = "Network"