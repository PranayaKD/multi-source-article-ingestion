import tempfile
import os
from fetchers.csv_reader import CSVFetcher


def test_csv_fetcher():
    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp:
        tmp.write("title,content\nTest,Test content\n")
        path = tmp.name

    fetcher = CSVFetcher(path)
    result = fetcher.fetch()

    os.remove(path)

    assert len(result) == 1
