import os
import requests
from typing import List, Dict
from requests.exceptions import RequestException, Timeout
from dotenv import load_dotenv

from fetchers.base import BaseFetcher
from fetchers.common import normalize_article

load_dotenv()  


class GuardianAPIFetcher(BaseFetcher):
    source_name = "guardian"
    BASE_URL = "https://content.guardianapis.com/search"

    def __init__(self, query: str = "India", page_size: int = 5):
        self.api_key = os.getenv("GUARDIAN_API_KEY")
        self.query = query
        self.page_size = page_size

    def fetch(self) -> List[Dict]:
        articles: List[Dict] = []

        if not self.api_key:
            print("Guardian API key missing")  # temporary debug
            return articles

        try:
            response = requests.get(
                self.BASE_URL,
                params={
                    "q": self.query,
                    "page-size": self.page_size,
                    "show-fields": "bodyText",
                    "api-key": self.api_key,
                },
                timeout=10,
            )
            response.raise_for_status()
        except (Timeout, RequestException) as e:
            print(f"Guardian request failed: {e}")  # temporary debug
            return articles

        results = response.json().get("response", {}).get("results", [])

        print(f"Guardian results fetched: {len(results)}")  # temporary debug

        for item in results:
            try:
                article = normalize_article(
                    title=item.get("webTitle"),
                    content=item.get("fields", {}).get("bodyText") or "Content not available",
                    source=self.source_name,
                    url=item.get("webUrl"),
                )
                articles.append(article)
            except ValueError:
                continue

        return articles
