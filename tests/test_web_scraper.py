import requests
from fetchers.web_scraper import WebScraperFetcher


class MockHTML:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        pass


def mock_get(*args, **kwargs):
    return MockHTML(
        "<h1>Test Web</h1><p>Paragraph one</p><p>Paragraph two</p>"
    )


def test_web_scraper(monkeypatch):
    monkeypatch.setattr(requests, "get", mock_get)

    fetcher = WebScraperFetcher("https://example.com")
    result = fetcher.fetch()

    assert len(result) == 1
