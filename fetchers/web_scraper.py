import requests
from typing import List, Dict
from bs4 import BeautifulSoup
from requests.exceptions import RequestException, Timeout

from fetchers.base import BaseFetcher
from fetchers.common import normalize_article


class WebScraperFetcher(BaseFetcher):
    source_name = "web"

    def __init__(self, article_url: str):
        self.article_url = article_url

    def fetch(self) -> List[Dict]:
        articles: List[Dict] = []

        try:
            response = requests.get(self.article_url, timeout=10)
            response.raise_for_status()
        except (Timeout, RequestException):
            return articles

        soup = BeautifulSoup(response.text, "html.parser")

        title_tag = soup.find("h1")
        if not title_tag:
            return articles

        title = title_tag.get_text(strip=True)
        if not title:
            return articles

        paragraphs = soup.find_all("p")
        content_parts = [
            p.get_text(strip=True)
            for p in paragraphs
            if p.get_text(strip=True)
        ]

        if not content_parts:
            return articles

        content = " ".join(content_parts)

        if len(content) < 50:
            content = "Content not available"

        try:
            article = normalize_article(
                title=title,
                content=content,
                source=self.source_name,
                url=self.article_url,
            )
            articles.append(article)
        except ValueError:
            return articles

        return articles
