from datetime import datetime, timezone
from typing import Optional, Dict


def get_utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def normalize_article(
    *,
    title: Optional[str],
    content: Optional[str],
    source: str,
    url: Optional[str] = None
) -> Dict:
    if not title or not title.strip():
        raise ValueError("Article title is missing or empty")

    if not content or not content.strip():
        raise ValueError("Article content is missing or empty")

    return {
        "title": title.strip(),
        "content": content.strip(),
        "source": source,
        "url": url.strip() if url else "N/A",
        "fetched_at": get_utc_timestamp(),
    }
