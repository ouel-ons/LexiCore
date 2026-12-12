from collections import Counter


def term_frequency(tokens: list[str]) -> dict[str, int]:
    return dict(Counter(tokens))
tokens = ["linux", "linux", "kernel", "memory"]

print(term_frequency(tokens))


def term_frequency1(tokens: list[str]) -> dict[str, int]:
    frequencies = {}

    for token in tokens:
        frequencies[token] = frequencies.get(token, 0) + 1

    return frequencies



from collections import Counter


def document_frequency(
    corpus: list[list[str]],
) -> dict[str, int]:

    frequencies = Counter()

    for document in corpus:
        frequencies.update(set(document))

    return dict(frequencies)




import math


def classical_idf(n: int, df: int) -> float:
    if n <= 0 or not 0 < df <= n:
        raise ValueError("Invalid corpus statistics")

    return math.log(n / df)

def smoothed_idf(n: int, df: int) -> float:
    if n <= 0 or not 0 <= df <= n:
        raise ValueError("Invalid corpus statistics")

    return math.log((n + 1) / (df + 1)) + 1

def lucene_idf(n: int, df: int) -> float:
    if n <= 0 or not 0 <= df <= n:
        raise ValueError("Invalid corpus statistics")

    return math.log1p(
        (n - df + 0.5) / (df + 0.5)
    )


def average_document_length(
    corpus: list[list[str]],
) -> float:

    if not corpus:
        return 0.0

    return sum(map(len, corpus)) / len(corpus)