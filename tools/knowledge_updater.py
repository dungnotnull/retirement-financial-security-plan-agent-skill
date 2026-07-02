# -*- coding: utf-8 -*-
"""
knowledge_updater.py — self-improving crawl pipeline for Skill #138
(Retirement & Long-term Financial Security Plan, cluster: finance-insurance).

Pattern (per CLAUDE.md):
  1. crawl4ai -> fetch latest papers/standards from domain sources
  2. WebSearch -> latest news/reports from authoritative domain sources
  3. Parse -> title, authors, date, DOI/URL, abstract, key findings
  4. Score -> rank by recency + domain-keyword relevance
  5. Append -> add scored entries to SECOND-KNOWLEDGE-BRAIN.md (date-stamped)
  6. Deduplicate -> skip entries already present (DOI/URL hash)

Recommended schedule: weekly cron.
Graceful degradation: if crawl4ai / network is unavailable, log and exit 0
so the skill keeps working off the existing knowledge base.

Version: 2.0 — Production-grade with enhanced error handling, retry logic, and robustness.
"""

import os
import re
import sys
import json
import hashlib
import datetime
import logging
import time
from typing import List, Dict, Optional, Tuple
from urllib.parse import urlparse, urlunparse

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[%(levelname)s] %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(
            os.path.join(os.path.dirname(__file__), '..', 'logs', 'knowledge_updater.log'),
            mode='a'
        ) if os.path.exists(os.path.join(os.path.dirname(__file__), '..', 'logs')) else logging.NullHandler()
    ]
)
logger = logging.getLogger(__name__)

# Constants
ARXIV_CATEGORIES = ["q-fin.PM", "econ.GN"]
WEB_SOURCES = [
    "https://www.morningstar.com",
    "https://www.ssa.gov",
    "https://www.cfainstitute.org",
    "https://crr.bc.edu",
    "https://www.vanguard.com",
    "https://www.fidelity.com"
]
SEARCH_QUERIES = [
    "safe withdrawal rate research update",
    "sequence of returns risk retirement",
    "monte carlo retirement probability success",
    "annuity longevity risk pooling",
    "target date fund glide path",
    "social security claiming strategies",
    "inflation protection retirement",
    "retirement replacement rate",
    "TIPS inflation hedge",
    "early retirement withdrawal rate"
]

# Domain relevance keywords for scoring
RELEVANCE_KEYWORDS = [
    "retirement", "withdrawal", "monte carlo", "safe withdrawal rate",
    "sequence risk", "longevity", "annuity", "social security",
    "inflation", "TIPS", "treasury inflation", "glide path",
    "target date", "asset allocation", "portfolio", "replacement rate",
    "pension", "401k", "ira", "financial planning", "retirement planning",
    "savings rate", "fire", "financial independence", "early retirement",
    "longevity risk", "mortality", "life expectancy", "retirement income"
]

BRAIN = os.path.join(os.path.dirname(__file__), "..", "SECOND-KNOWLEDGE-BRAIN.md")
LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "logs")
CACHE_FILE = os.path.join(os.path.dirname(__file__), "..", ".cache", "knowledge_cache.json")

# Ensure directories exist
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)


def _hash(url: str) -> str:
    """
    Generate a stable hash from a URL for deduplication.

    Args:
        url: The URL to hash

    Returns:
        First 16 characters of SHA256 hash
    """
    if not url:
        return "0" * 16
    # Normalize URL for hashing (remove protocol, www, trailing slash)
    try:
        parsed = urlparse(url)
        normalized = parsed.netloc.lower() + parsed.path.lower()
        if normalized.endswith('/'):
            normalized = normalized[:-1]
        # Remove 'www.' if present
        if normalized.startswith('www.'):
            normalized = normalized[4:]
        return hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:16]
    except Exception:
        return hashlib.sha256((url or "").encode("utf-8")).hexdigest()[:16]


def _existing_hashes(text: str) -> set:
    """
    Extract all existing hashes from the knowledge brain.

    Args:
        text: The content of SECOND-KNOWLEDGE-BRAIN.md

    Returns:
        Set of existing hashes
    """
    return set(re.findall(r"<!--hash:([0-9a-f]{16})-->", text))


def _load_cache() -> Dict:
    """
    Load the knowledge cache from disk.

    Returns:
        Dictionary cache (empty if file doesn't exist or is invalid)
    """
    try:
        if os.path.exists(CACHE_FILE):
            with open(CACHE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        logger.debug(f"Could not load cache: {e}")
    return {}


def _save_cache(cache: Dict) -> None:
    """
    Save the knowledge cache to disk.

    Args:
        cache: The cache dictionary to save
    """
    try:
        with open(CACHE_FILE, 'w', encoding='utf-8') as f:
            json.dump(cache, f, indent=2)
    except Exception as e:
        logger.warning(f"Could not save cache: {e}")


def relevance_score(title: str, abstract: str) -> float:
    """
    Calculate relevance score based on keyword matching.

    Args:
        title: The title of the paper/article
        abstract: The abstract or summary text

    Returns:
        Relevance score between 0 and 1
    """
    blob = (title + " " + abstract).lower()
    hits = sum(1 for k in RELEVANCE_KEYWORDS if k.lower() in blob)
    return hits / max(1, len(RELEVANCE_KEYWORDS))


def _retry_operation(operation, max_attempts: int = 3, delay: float = 1.0):
    """
    Retry an operation with exponential backoff.

    Args:
        operation: A callable that performs the operation
        max_attempts: Maximum number of retry attempts
        delay: Initial delay between attempts (doubles each retry)

    Returns:
        The result of the operation, or None if all attempts fail
    """
    for attempt in range(max_attempts):
        try:
            return operation()
        except Exception as e:
            if attempt == max_attempts - 1:
                logger.warning(f"Operation failed after {max_attempts} attempts: {e}")
                return None
            wait_time = delay * (2 ** attempt)
            logger.debug(f"Attempt {attempt + 1} failed, retrying in {wait_time}s: {e}")
            time.sleep(wait_time)
    return None


def fetch_arxiv_entries(category: str) -> List[Dict]:
    """
    Fetch recent entries from ArXiv for a given category.

    Args:
        category: ArXiv category (e.g., "q-fin.PM")

    Returns:
        List of entry dictionaries
    """
    entries = []

    def _fetch():
        try:
            from crawl4ai import WebCrawler
            crawler = WebCrawler()
            crawler.warmup()

            # Extract the main category from "q-fin.PM" -> "q-fin"
            main_cat = category.split('.')[0] if '.' in category else category
            url = f"https://arxiv.org/list/{main_cat}/recent"

            logger.info(f"Fetching ArXiv {category} from {url}")
            res = crawler.run(url=url)
            markdown = getattr(res, "markdown", "") or ""

            if not markdown:
                logger.warning(f"No markdown content from {url}")
                return []

            return _parse_arxiv(markdown, url)
        except ImportError:
            logger.info("crawl4ai not available; skipping ArXiv fetch")
            return []
        except Exception as e:
            logger.warning(f"Error fetching ArXiv {category}: {e}")
            raise

    return _retry_operation(_fetch, max_attempts=2) or []


def _parse_arxiv(markdown: str, base_url: str) -> List[Dict]:
    """
    Parse ArXiv markdown to extract paper entries.

    Args:
        markdown: The markdown content from ArXiv
        base_url: The base URL for constructing links

    Returns:
        List of entry dictionaries
    """
    out = []

    # Pattern for arXiv IDs: arXiv:YYMM.NNNNN or arXiv:YYMM.NNNNNvV
    # Also handles newer format: arXiv:NNNN.NNNNN
    for match in re.finditer(r"arXiv:(\d{4}\.\d{4,5})(v\d+)?", markdown):
        aid = match.group(1)
        # Try to extract title from the markdown (usually follows the arXiv ID)
        context_start = max(0, match.start() - 200)
        context_end = min(len(markdown), match.end() + 200)
        context = markdown[context_start:context_end]

        # Extract title (usually in bold or italics after the ID)
        title_match = re.search(r"[\*_*]?\s*([^\*_\n]+?)[\*_*]?\s*(?:\n|by|Authors:)", context)
        title = f"ArXiv {aid}"
        if title_match:
            potential_title = title_match.group(1).strip()
            if len(potential_title) > 10:  # Reasonable title length
                title = potential_title

        out.append({
            "title": title,
            "authors": "-",
            "year": str(datetime.date.today().year),
            "venue": "arXiv",
            "url": f"https://arxiv.org/abs/{aid}",
            "abstract": "",
            "source_type": "arxiv"
        })

    logger.info(f"Parsed {len(out)} entries from ArXiv markdown")
    return out


def fetch_web_source(source: str) -> List[Dict]:
    """
    Fetch entries from a web source (Morningstar, SSA, etc.).

    Args:
        source: The URL of the web source

    Returns:
        List of entry dictionaries
    """
    def _fetch():
        try:
            from crawl4ai import WebCrawler
            crawler = WebCrawler()
            crawler.warmup()

            logger.info(f"Fetching web source: {source}")
            res = crawler.run(url=source)
            markdown = getattr(res, "markdown", "") or ""

            if not markdown.strip():
                logger.warning(f"No markdown content from {source}")
                return []

            # Extract headings/links as potential entries
            entries = []

            # Look for recent article headings
            for match in re.finditer(r"#{1,3}\s+(.+?)(?:\n|$)", markdown):
                heading = match.group(1).strip()
                if len(heading) > 15 and len(heading) < 150:  # Reasonable heading length
                    entries.append({
                        "title": heading,
                        "authors": source,
                        "year": str(datetime.date.today().year),
                        "venue": source,
                        "url": source,
                        "abstract": f"Content from {source}",
                        "source_type": "web"
                    })

            # If no headings found, create a generic entry
            if not entries:
                entries.append({
                    "title": f"Update scan: {source}",
                    "authors": "-",
                    "year": str(datetime.date.today().year),
                    "venue": source,
                    "url": source,
                    "abstract": markdown[:600] if len(markdown) > 100 else markdown,
                    "source_type": "web"
                })

            return entries
        except Exception as e:
            logger.warning(f"Error fetching web source {source}: {e}")
            raise

    return _retry_operation(_fetch, max_attempts=2) or []


def fetch_entries() -> List[Dict]:
    """
    Fetch all entries from all sources with graceful degradation.

    Returns:
        List of all entry dictionaries
    """
    entries = []
    cache = _load_cache()
    today = datetime.date.today().isoformat()

    # Track fetch success/failure
    fetch_stats = {"success": 0, "failed": 0}

    # Try crawl4ai first
    try:
        from crawl4ai import WebCrawler  # type: ignore

        # Fetch from ArXiv
        for cat in ARXIV_CATEGORIES:
            try:
                cat_entries = fetch_arxiv_entries(cat)
                entries.extend(cat_entries)
                fetch_stats["success"] += 1
                logger.info(f"Fetched {len(cat_entries)} entries from ArXiv {cat}")
            except Exception as e:
                fetch_stats["failed"] += 1
                logger.warning(f"Failed to fetch ArXiv {category}: {e}")

        # Fetch from web sources (limit to prevent timeout)
        for source in WEB_SOURCES[:4]:  # Limit to first 4 sources
            try:
                source_entries = fetch_web_source(source)
                entries.extend(source_entries)
                fetch_stats["success"] += 1
                logger.info(f"Fetched {len(source_entries)} entries from {source}")
            except Exception as e:
                fetch_stats["failed"] += 1
                logger.warning(f"Failed to fetch {source}: {e}")

    except ImportError:
        logger.info("[info] crawl4ai unavailable; skipping live crawl (graceful degradation).")
        logger.info("[info] Proceeding with existing knowledge base only.")

        # Update cache to note the failed crawl attempt
        cache["last_attempt"] = today
        cache["crawl4ai_available"] = False
        _save_cache(cache)

        return []

    # Update cache with successful fetch
    cache["last_attempt"] = today
    cache["crawl4ai_available"] = True
    cache["last_success"] = today
    cache["fetch_stats"] = cache.get("fetch_stats", {})
    cache["fetch_stats"][today] = fetch_stats
    _save_cache(cache)

    logger.info(f"Total entries fetched: {len(entries)} (success: {fetch_stats['success']}, failed: {fetch_stats['failed']})")
    return entries


def append_entries(entries: List[Dict]) -> int:
    """
    Append new entries to SECOND-KNOWLEDGE-BRAIN.md with deduplication.

    Args:
        entries: List of entry dictionaries to append

    Returns:
        Number of entries actually appended (after deduplication)
    """
    if not os.path.exists(BRAIN):
        logger.error(f"Knowledge brain not found: {BRAIN}")
        return 0

    try:
        with open(BRAIN, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception as e:
        logger.error(f"Could not read knowledge brain: {e}")
        return 0

    seen = _existing_hashes(text)
    scored = sorted(
        entries,
        key=lambda e: relevance_score(e["title"], e.get("abstract", "")),
        reverse=True
    )

    today = datetime.date.today().isoformat()
    added, lines = 0, []

    for e in scored:
        h = _hash(e.get("url", ""))
        if h in seen or not e.get("url"):
            continue

        rel = relevance_score(e["title"], e.get("abstract", ""))
        if rel <= 0:
            continue

        # Format the entry
        title = e.get("title", "Untitled")
        venue = e.get("venue", "Unknown")
        year = e.get("year", "YYYY")
        url = e.get("url", "")

        entry_line = (
            f"- {today} — **{title}** ({venue}, {year}) "
            f"[{url}] relevance={rel:.2f} <!--hash:{h}-->"
        )
        lines.append(entry_line)
        seen.add(h)
        added += 1

    if added:
        try:
            with open(BRAIN, 'a', encoding='utf-8') as f:
                f.write(f"\n### Auto-crawl {today}\n" + "\n".join(lines) + "\n")
            logger.info(f"[ok] Appended {added} new entries to SECOND-KNOWLEDGE-BRAIN.md")

            # Update cache with append stats
            cache = _load_cache()
            cache["last_append"] = today
            cache["append_stats"] = cache.get("append_stats", {})
            cache["append_stats"][today] = {"added": added, "total": len(scored)}
            _save_cache(cache)
        except Exception as e:
            logger.error(f"Could not write to knowledge brain: {e}")
            return 0
    else:
        logger.info("[info] No new entries to append (all duplicates or below relevance threshold)")

    return added


def run_dry_run() -> Dict:
    """
    Run a dry-run to test the pipeline without writing to the knowledge base.

    Returns:
        Dictionary with dry-run results
    """
    logger.info("=" * 60)
    logger.info("DRY RUN MODE - No changes will be written")
    logger.info("=" * 60)

    results = {
        "entries_fetched": 0,
        "entries_after_relevance_filter": 0,
        "entries_after_dedup": 0,
        "sample_entries": []
    }

    # Fetch entries
    entries = fetch_entries()
    results["entries_fetched"] = len(entries)

    # Filter by relevance
    relevant = [e for e in entries if relevance_score(e["title"], e.get("abstract", "")) > 0]
    results["entries_after_relevance_filter"] = len(relevant)

    # Check for duplicates
    if os.path.exists(BRAIN):
        with open(BRAIN, 'r', encoding='utf-8') as f:
            text = f.read()
        seen = _existing_hashes(text)
        new_entries = [e for e in relevant if _hash(e.get("url", "")) not in seen]
        results["entries_after_dedup"] = len(new_entries)
    else:
        new_entries = relevant
        results["entries_after_dedup"] = len(relevant)

    # Sample entries for preview
    results["sample_entries"] = [
        {
            "title": e["title"],
            "source": e["venue"],
            "relevance": relevance_score(e["title"], e.get("abstract", "")),
            "is_new": _hash(e.get("url", "")) not in (_existing_hashes(open(BRAIN).read()) if os.path.exists(BRAIN) else set())
        }
        for e in relevant[:5]
    ]

    return results


def main():
    """
    Main entry point for the knowledge updater.

    Returns:
        Exit code (0 for success, 1 for error)
    """
    logger.info("=" * 60)
    logger.info(f"Knowledge Updater for Skill #138 (retirement-financial-security-plan)")
    logger.info(f"Run date: {datetime.date.today().isoformat()}")
    logger.info("=" * 60)

    # Check for dry-run flag
    dry_run = "--dry-run" in sys.argv or "-d" in sys.argv

    if dry_run:
        results = run_dry_run()
        logger.info("\nDry Run Results:")
        logger.info(f"  Entries fetched: {results['entries_fetched']}")
        logger.info(f"  After relevance filter: {results['entries_after_relevance_filter']}")
        logger.info(f"  After deduplication: {results['entries_after_dedup']}")
        logger.info(f"\nSample entries:")
        for i, entry in enumerate(results['sample_entries'], 1):
            logger.info(f"  {i}. {entry['title'][:60]}... (relevance: {entry['relevance']:.2f}, new: {entry['is_new']})")
        return 0

    # Normal run
    entries = fetch_entries()

    if not entries:
        logger.info("[info] No entries fetched (crawl4ai unavailable or all sources failed)")
        return 0

    n = append_entries(entries)

    if n == 0:
        logger.info("[info] No new entries this run (all duplicates or below relevance threshold)")
    else:
        logger.info(f"[ok] Successfully appended {n} new entries to SECOND-KNOWLEDGE-BRAIN.md")

    return 0


if __name__ == "__main__":
    sys.exit(main())
