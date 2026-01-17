from main import run_pipeline


class DummyFetcher:
    def fetch(self):
        return [{
            "title": "Dummy",
            "content": "Dummy content",
            "source": "dummy",
            "url": "N/A",
            "fetched_at": "2025-01-01T00:00:00Z",
        }]


def test_pipeline(monkeypatch):
    monkeypatch.setattr("main.GuardianAPIFetcher", lambda *a, **k: DummyFetcher())
    monkeypatch.setattr("main.CSVFetcher", lambda *a, **k: DummyFetcher())
    monkeypatch.setattr("main.WebScraperFetcher", lambda *a, **k: DummyFetcher())

    results = run_pipeline()
    assert len(results) == 3
