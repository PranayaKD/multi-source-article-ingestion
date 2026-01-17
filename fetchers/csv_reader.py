import csv
from typing import List, Dict

from fetchers.base import BaseFetcher
from fetchers.common import normalize_article


class CSVFetcher(BaseFetcher):
    source_name = "csv"
    REQUIRED_COLUMNS = {"title", "content"}

    def __init__(self, file_path: str):
        self.file_path = file_path

    def fetch(self) -> List[Dict]:
        articles: List[Dict] = []

        try:
            with open(self.file_path, newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                if not reader.fieldnames:
                    return articles

                if not self.REQUIRED_COLUMNS.issubset(reader.fieldnames):
                    return articles

                for row in reader:
                    title = row.get("title")
                    content = row.get("content") or "Content not available"

                    try:
                        article = normalize_article(
                            title=title,
                            content=content,
                            source=self.source_name,
                            url=None,
                        )
                        articles.append(article)
                    except ValueError:
                        continue

        except (FileNotFoundError, UnicodeDecodeError):
            return []

        return articles
