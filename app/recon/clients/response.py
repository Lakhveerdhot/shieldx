import json

from dataclasses import dataclass


@dataclass
class HTTPResponse:

    status_code: int

    headers: dict

    text: str

    url: str

    elapsed: float

    def json(self):

        return json.loads(self.text)