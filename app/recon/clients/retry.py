import time


class RetryPolicy:

    def __init__(

        self,

        retries=3,

        delay=2,

        backoff=2,

    ):

        self.retries = retries

        self.delay = delay

        self.backoff = backoff

    def wait(self, attempt):

        time.sleep(

            self.delay *

            (self.backoff ** (attempt - 1))

        )