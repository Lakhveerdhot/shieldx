class ClientException(Exception):
    pass


class RequestFailed(ClientException):
    pass


class RequestTimeout(ClientException):
    pass


class InvalidResponse(ClientException):
    pass