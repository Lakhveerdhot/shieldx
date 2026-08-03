from abc import ABC
from requests import Session


class BaseClient(ABC):

    DEFAULT_TIMEOUT = 20

    DEFAULT_HEADERS = {

        "User-Agent": "ShieldX/1.0"

    }

    def __init__(self):

        self.session = Session()

        self.session.headers.update(
            self.DEFAULT_HEADERS
        )