from pathlib import Path


class PermutationGenerator:

    def __init__(

        self,

        wordlist=None,

    ):

        if wordlist is None:

            wordlist = (

                Path(__file__).parent.parent

                / "wordlists"

                / "permutations.txt"

            )

        self.wordlist = wordlist

    def generate(
        self,
        root_domain: str,
    ) -> list[str]:

        words = []

        with open(

            self.wordlist,

            encoding="utf-8",

        ) as f:

            for line in f:

                word = line.strip()

                if word:

                    words.append(word)

        candidates = []

        for word in words:

            candidates.append(

                f"{word}.{root_domain}"

            )

        return candidates