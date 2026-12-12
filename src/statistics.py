import math

from collections import Counter


class CorpusStatistics:

    def __init__(self, corpus: list[list[str]]) -> None:
        if not corpus:
            raise ValueError("Corpus cannot be empty")

        self.n_docs = len(corpus)

        self.doc_lengths = [
            len(doc) for doc in corpus
        ]

        self.avgdl = (
            sum(self.doc_lengths) / self.n_docs
        )

        self.tf = [
            Counter(doc) for doc in corpus
        ]

        self.df: Counter[str] = Counter()
        self.cf: Counter[str] = Counter()

        for document in corpus:
            self.df.update(set(document))
            self.cf.update(document)

        self.vocabulary = set(self.df)

    def term_frequency(
        self, term: str, doc_id: int
    ) -> int:
        return self.tf[doc_id][term]

    def document_frequency(self, term: str) -> int:
        return self.df[term]

    def collection_frequency(self, term: str) -> int:
        return self.cf[term]

    def idf(self, term: str) -> float:
        df = self.document_frequency(term)

        return math.log1p(
            (self.n_docs - df + 0.5)
            / (df + 0.5)
        )



corpus = [
    ["linux", "linux", "kernel"],
    ["linux", "memory"],
    ["python", "programming"],
]

stats = CorpusStatistics(corpus)

print(stats.n_docs)
print(stats.avgdl)
print(stats.term_frequency("linux", 0))
print(stats.document_frequency("linux"))
print(stats.collection_frequency("linux"))
print(stats.idf("linux"))