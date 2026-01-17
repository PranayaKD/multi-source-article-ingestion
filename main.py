import json
from typing import List, Dict

from fetchers.guardian_api import GuardianAPIFetcher
from fetchers.csv_reader import CSVFetcher
from fetchers.web_scraper import WebScraperFetcher


OUTPUT_FILE = "output/articles.json"


def run_pipeline() -> List[Dict]:
    fetchers = [
        GuardianAPIFetcher(query="India politics", page_size=5),
        CSVFetcher(file_path="sample_data.csv"),
        WebScraperFetcher(
            article_url="https://www.bbc.com/news/world-asia-india-66212345"
        ),
    ]

    all_articles: List[Dict] = []

    for fetcher in fetchers:
        try:
            all_articles.extend(fetcher.fetch())
        except Exception:
            continue

    return all_articles


def save_to_json(articles: List[Dict]) -> None:
    try:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            json.dump(articles, file, indent=2, ensure_ascii=False)
    except OSError:
        pass


def main() -> None:
    articles = run_pipeline()
    save_to_json(articles)


if __name__ == "__main__":
    main()
