import socket


class DNSValidator:

    def validate(self, subdomains):

        for subdomain in subdomains:

            try:

                socket.gethostbyname(
                    subdomain.hostname
                )

                subdomain.resolved = True

            except socket.gaierror:

                subdomain.resolved = False

        return subdomains