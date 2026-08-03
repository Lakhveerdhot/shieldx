import re

DOMAIN_REGEX = re.compile(
    r"^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}$"
)


def normalize_hostname(
    hostname: str,
) -> str:

    hostname = hostname.strip().lower()

    hostname = hostname.rstrip(".")

    if hostname.startswith("*."):

        hostname = hostname[2:]

    hostname = re.sub(
        r"\.+",
        ".",
        hostname,
    )

    hostname = hostname.strip(".")

    return hostname


def remove_duplicate_root(
    hostname: str,
    root_domain: str,
) -> str:

    duplicate = f".{root_domain}.{root_domain}"

    if hostname.endswith(duplicate):

        hostname = hostname[
            : -len(root_domain) - 1
        ]

    return hostname

def is_valid_hostname(
    hostname: str,
) -> bool:

    hostname = normalize_hostname(
        hostname
    )

    if not hostname:

        return False

    if "@" in hostname:

        return False

    if "*" in hostname:

        return False

    if " " in hostname:

        return False

    return bool(
        DOMAIN_REGEX.fullmatch(
            hostname
        )
    )