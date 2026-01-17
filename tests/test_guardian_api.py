import requests
from fetchers.guardian_api import GuardianAPIFetcher


class MockResponse:
    def __init__(self, json_data, status_code=200):
        self._json = json_data
        self.status_code = status_code

    def json(self):
        return self._json

    def raise_for_status(self):
        if self.status_code != 200:
            raise requests.HTTPError()


def mock_guardian_response(*args, **kwargs):
    return MockResponse(
        {
            "response": {
                "results": [
                    {
                        "webTitle": "Guardian Test",
                        "webUrl": "https://theguardian.com/test",
                        "fields": {"bodyText": "Guardian test content"},
                    }
                ]
            }
        }
    )


def test_guardian_fetcher_success(monkeypatch):
    monkeypatch.setenv("GUARDIAN_API_KEY", "fake")
    monkeypatch.setattr(requests, "get", mock_guardian_response)

    fetcher = GuardianAPIFetcher()
    result = fetcher.fetch()

    assert len(result) == 1
    assert result[0]["source"] == "guardian"
