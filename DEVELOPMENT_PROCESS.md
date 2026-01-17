Project: Multi-Source Article Ingestion Pipeline
1. Objective

Build a small but production-oriented ingestion system that fetches articles from multiple heterogeneous sources, normalizes them into a common schema, and saves them as JSON.

The focus of this project is on engineering discipline, error handling, extensibility, and AI-assisted development, not on raw data volume.

2. Problem Understanding

The task required building ingestion connectors for data sources with very different characteristics:

Structured source: Guardian API

Semi-structured source: Local CSV file

Unstructured source: Web scraping

Key Constraints

Each source must be isolated

Failures in one source must not break the pipeline

Output must be normalized into a single schema

API keys must not be committed

Code must be testable and maintainable

AI assistance is allowed, but ownership and review are mandatory

Definition of Success

The pipeline runs end-to-end

Partial failures are handled gracefully

All tests pass

Design decisions can be clearly explained

3. High-Level Design

The system is designed around independent fetchers that follow a shared contract.

Each Fetcher
    → fetch() → List[dict] (normalized articles or empty list)

Benefits of This Design

Sources can be added or removed without changing the pipeline

Failures are isolated to individual sources

Ownership boundaries are clear and testable

Core Components

BaseFetcher – enforces a common interface

normalize_article – central normalization and validation logic

Individual fetchers – Guardian API, CSV, Web scraper

main.py – orchestrates execution and output

4. Task Breakdown & Implementation
Task 1: Define a Common Schema

A normalized article schema was defined with the following fields:

title

content

source

url

fetched_at (UTC ISO-8601)

This ensures all downstream consumers receive consistent data regardless of source.

Task 2: Shared Utilities

The normalize_article() function was implemented to:

Validate required fields

Trim whitespace

Add timestamps centrally

Raise clear errors for invalid data

Why this matters:
Validation logic lives in one place, avoiding duplication and inconsistencies across fetchers.

Task 3: CSV Fetcher

The CSV fetcher:

Reads local CSV files safely

Handles missing or malformed rows

Skips invalid rows instead of failing the pipeline

Design decision:
A single bad row should never block ingestion of valid data.

Task 4: Guardian API Fetcher

The Guardian API was chosen because:

It is officially supported

It offers an unlimited free tier

It is more stable than scraping HTML

Handled explicitly:

Missing API key

Network errors and timeouts

Empty or partial API responses

Invalid articles (skipped, not fatal)

Failures return an empty list and are logged.

Task 5: Web Scraper

The web scraper represents unstructured ingestion, where failures are expected.

Key decisions:

Explicit validation of required HTML elements

Avoid tight coupling to brittle selectors

Fail safely by returning empty results

Never crash the pipeline

Important:
The scraper is intentionally conservative. If the website structure changes, a warning is logged and processing continues. This mirrors real production ingestion systems.

Task 6: Orchestration (main.py)

The main pipeline:

Instantiates each fetcher

Executes them sequentially

Aggregates results

Writes combined output to articles.json

Each fetcher is isolated so:

One failure does not affect others

The pipeline always completes

Task 7: Logging

Lightweight logging was added to:

Record skipped sources

Capture API failures

Observe scraper instability

Aid debugging without crashing the system

Logging is informational and intentionally non-noisy.

Task 8: Testing

Tests were written for:

Individual fetchers

Pipeline orchestration

Error-handling paths

Tests validate:

No crashes

Correct normalization

Graceful handling of missing or invalid data

5. AI-Assisted Development Process

AI was used as an assistant, not an owner.

How AI Was Used

Generating initial function scaffolds

Suggesting error-handling patterns

Drafting basic test cases

How Ownership Was Maintained

Problems were broken into small tasks before prompting

Every AI output was reviewed line-by-line

Code lacking validation or clarity was rejected

AI-generated code was refactored to fit the architecture

Example Iteration

Initial AI output raised exceptions for missing fields.
This was rejected and replaced with logic that skips invalid records, aligning better with ingestion system expectations.

All final design decisions and structure are my own.

6. Error Handling Philosophy

The system follows fail-soft ingestion principles:

Missing API key → skip source

Network error → log and continue

Invalid article → skip record

HTML change → return empty list

Crashes are avoided by design.

Rationale:
In real ingestion systems, partial failure is normal. Observability is more valuable than strict failure.

7. Extensibility

Adding a new source requires:

Creating a new fetcher implementing fetch()

Returning normalized articles

Registering it in main.py

No existing code needs modification.

8. Future Improvements

Given more time, I would:

Add structured (JSON) logging

Implement retries with exponential backoff

Add metrics for fetch success rates

Introduce async fetching for scale

Add alerting for persistent failures

9. Summary

This project demonstrates:

Clear problem breakdown

Disciplined AI usage

Production-oriented error handling

Ownership of design decisions

Maintainable, testable code

The goal was not to scrape the most data, but to build a reliable ingestion system that behaves predictably under failure, which reflects real backend engineering work.

Final Note

AI accelerated development, but engineering judgment controlled every decision.
The result is clean, understandable, and extensible code that I can confidently explain, debug, and evolve.