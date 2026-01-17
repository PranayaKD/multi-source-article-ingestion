# 📰 Multi-Source Article Ingestion Pipeline

A **production-oriented, fault-tolerant article ingestion system** that fetches articles from multiple heterogeneous sources, normalizes them into a common schema, and stores them as structured JSON.

This project emphasizes **engineering discipline**, **graceful failure handling**, **extensibility**, **testing**, and **responsible AI-assisted development**.

---

## 🎯 Objective

The goal of this project is to build a small but realistic ingestion pipeline that:

- Fetches articles from multiple data sources
- Handles different data formats (API, CSV, HTML)
- Normalizes all data into a single schema
- Continues running even when individual sources fail
- Keeps secrets secure (API keys are never committed)
- Is easy to extend, test, and explain

This project focuses on **quality of engineering**, not raw data volume.

---

## 🌐 Supported Data Sources

| Source | Type | Description |
|------|------|-------------|
| Guardian API | Structured API | Primary news source |
| CSV File | Semi-structured | Local fallback ingestion |
| Web Scraper | Unstructured HTML | Simulates real-world instability |

Each source is isolated so a failure in one does **not** break the pipeline.

---

## 🧠 High-Level Architecture

```text
Guardian API  ─┐
CSV File      ├──► Fetchers ───► Normalizer ───► Aggregator ───► articles.json
Web Scraper   ─┘
```
🧩 Design Principles
1. Independent Fetchers

Each data source is implemented as an independent fetcher that follows a shared contract:

fetch() -> List[dict]


Benefits:

Loose coupling

Source-level failure isolation

Easy to add or remove sources

2. Centralized Normalization

All raw data flows through a single normalization function:

normalize_article()


Responsibilities:

Validate required fields

Clean and trim data

Add UTC timestamps

Enforce a consistent schema

This avoids duplicated validation logic across fetchers.

3. Fail-Soft Error Handling

The system is designed to never crash due to a single bad source.

Scenario	Behavior
Missing API key	Skip source
Network / API failure	Log and continue
Invalid article	Skip record
HTML structure change	Return empty list
Unexpected exception	Isolated to that fetcher

This mirrors real-world ingestion pipelines where partial failure is normal.

📦 Normalized Article Schema

Every article is stored in the following format:

{
  "title": "Article title",
  "content": "Full article content",
  "source": "guardian | csv | web",
  "url": "https://example.com",
  "fetched_at": "2026-01-17T07:29:32+00:00"
}

🗂️ Project Structure
multi-source-article-ingestion/
│
├── fetchers/
│   ├── __init__.py
│   ├── base.py
│   ├── common.py
│   ├── guardian_api.py
│   ├── csv_reader.py
│   └── web_scraper.py
│
├── tests/
│   ├── __init__.py
│   ├── test_guardian_api.py
│   ├── test_csv_reader.py
│   ├── test_web_scraper.py
│   └── test_main.py
│
├── output/
│   └── articles.json
│
├── main.py
├── requirements.txt
├── DEVELOPMENT_PROCESS.md
├── sample_data.csv
├── .env
└── .gitignore

⚙️ Setup Instructions
1. Clone the Repository
git clone https://github.com/PranayaKD/multi-source-article-ingestion.git
cd multi-source-article-ingestion

2. Create Virtual Environment
python -m venv venv


Activate it:

Windows

venv\Scripts\activate


macOS / Linux

source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

4. Environment Variables

Create a .env file:

GUARDIAN_API_KEY=your_guardian_api_key_here


⚠️ API keys are never committed. .env is ignored via .gitignore.

▶️ Running the Pipeline
python main.py


Output file:

output/articles.json


The pipeline will:

Fetch from all sources

Normalize data

Skip failures safely

Write combined results to JSON

🧪 Running Tests
pytest


Tests cover:

Individual fetchers

Error handling paths

Normalization logic

End-to-end orchestration

All tests must pass for the pipeline to be considered healthy.

🤖 AI-Assisted Development

AI was used as a development assistant, not as a decision-maker.

AI Helped With:

Initial code scaffolding

Error-handling suggestions

Test case drafts

Human Ownership:

Architecture design

Error-handling philosophy

Validation logic

Final implementation decisions

Refactoring and cleanup

All AI-generated code was reviewed line-by-line.

🔧 Extensibility

Adding a new source requires only:

Create a new fetcher extending BaseFetcher

Implement the fetch() method

Register it in main.py

No existing code needs modification.

🚧 Future Improvements

If extended further, this project could include:

Async ingestion

Retry logic with exponential backoff

Structured JSON logging

Metrics and monitoring

Alerting for persistent failures

Database persistence

👤 Author

Pranaya Kumar Dash
Python Developer | Backend & Data Engineering Enthusiast

⭐ Final Note

This project prioritizes reliability over raw data volume.

It demonstrates:

Production-oriented thinking

Disciplined AI usage

Clean, testable architecture

Graceful failure handling

AI accelerated development — engineering judgment controlled every decision.


---

### ✅ What this README now achieves
- 💼 **Interview-ready**
- ⭐ **Professional GitHub appearance**
- 📖 Easy to scan in under 2 minutes
- 🧠 Clearly explains *why* decisions were made

If you want next, I can:
- 🎤 Do a **real mock interview based on this README**
- 🧠 Give you a **90-second verbal explanation**
- ✉️ Write a **submission email / HR message**
- 🧪 Prepare **scenario-based interview Q&A**

Just say the word 👌
