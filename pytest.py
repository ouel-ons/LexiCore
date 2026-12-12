import pytest

from src.statistics import CorpusStatistics


@pytest.fixture
def stats() -> CorpusStatistics:
    return CorpusStatistics([
        ["linux", "linux", "kernel"],
        ["linux", "memory"],
        ["python", "programming"],
    ])


def test_term_frequency(stats):
    assert stats.term_frequency("linux", 0) == 2


def test_document_frequency(stats):
    assert stats.document_frequency("linux") == 2


def test_collection_frequency(stats):
    assert stats.collection_frequency("linux") == 3


def test_average_length(stats):
    assert stats.avgdl == pytest.approx(7 / 3)


def test_unknown_term(stats):
    assert stats.document_frequency("unknown") == 0


def test_idf(stats):
    assert stats.idf("linux") == pytest.approx(
        0.4700036292
    )


def test_empty_corpus():
    with pytest.raises(ValueError):
        CorpusStatistics([])