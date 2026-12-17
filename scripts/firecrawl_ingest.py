#!/usr/bin/env python3
"""Capture a source with Firecrawl and verify exact evidence quotes.

This is the public, reproducible source-intake tool for Africa Contract
Footprints. It fetches one URL through Firecrawl, stores the markdown evidence
locally, and checks every quote against the captured text before a claim can be
reviewed for data/curated/.

Usage:
    python scripts/firecrawl_ingest.py --self-test
    python scripts/firecrawl_ingest.py URL --quote "exact words from the page"
    python scripts/firecrawl_ingest.py URL --source-id wba_src_01HREAL487
    python scripts/firecrawl_ingest.py URL --source-id wba_src_01HREAL487 --allow-miss
    python scripts/firecrawl_ingest.py URL --source-id wba_src_01HREAL487 \
        --markdown-file captured.md --metadata-json captured.json

Set FIRECRAWL_API_KEY in the environment or in .env for higher rate limits.
The v2 scrape endpoint also works keyless at lower limits.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAIMS = ROOT / "data" / "curated" / "claims.csv"
DEFAULT_OUT = ROOT / "data" / "raw" / "firecrawl"
DEFAULT_ENDPOINT = "https://api.firecrawl.dev/v2/scrape"


def load_api_key():
    key = os.environ.get("FIRECRAWL_API_KEY", "").strip()
    if key:
        return key
    env_path = ROOT / ".env"
    if not env_path.exists():
        return ""
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        if name.strip() == "FIRECRAWL_API_KEY":
            return value.strip().strip('"').strip("'")
    return ""


def normalize(text):
    text = (text or "").replace("\u00a0", " ").replace("\u202f", " ")
    return re.sub(r"\s+", " ", text).strip()


def verify_quotes(markdown, quotes):
    haystack = normalize(markdown)
    results = []
    for quote in quotes:
        needle = normalize(quote)
        if not needle:
            continue
        index = haystack.find(needle)
        results.append({
            "quote": quote,
            "normalized_quote": needle,
            "verified": index >= 0,
            "match_index": index if index >= 0 else None,
        })
    return results


def claims_for_source(source_id):
    if not source_id:
        return []
    if not CLAIMS.exists():
        raise SystemExit(f"Missing claims file: {CLAIMS}")
    with CLAIMS.open(newline="", encoding="utf-8") as f:
        return [row for row in csv.DictReader(f) if row.get("source_id") == source_id]


def scrape(url, api_key, endpoint, only_main_content, max_age, timeout):
    payload = {
        "url": url,
        "formats": ["markdown"],
        "onlyMainContent": bool(only_main_content),
    }
    if max_age is not None:
        payload["maxAge"] = int(max_age)
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8")
            status = response.status
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:1000]
        raise SystemExit(f"Firecrawl HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise SystemExit(f"Firecrawl request failed: {exc.reason}") from exc
    try:
        parsed = json.loads(body)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Firecrawl returned invalid JSON: {body[:500]}") from exc
    if parsed.get("success") is False:
        raise SystemExit(f"Firecrawl error: {parsed.get('error') or parsed}")
    doc = parsed.get("data", parsed)
    markdown = doc.get("markdown") or ""
    if not markdown.strip():
        raise SystemExit("Firecrawl returned no markdown; check the URL or access settings")
    return status, doc, markdown


def slug_for(url, source_id):
    parsed = urllib.parse.urlparse(url)
    host = re.sub(r"[^a-zA-Z0-9]+", "-", parsed.netloc).strip("-").lower()
    path = re.sub(r"[^a-zA-Z0-9]+", "-", parsed.path).strip("-").lower()[:60]
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:10]
    prefix = f"{source_id}-" if source_id else ""
    return f"{prefix}{host or 'source'}-{path or 'root'}-{digest}"


def save_evidence(url, source_id, status, doc, markdown, quotes, out_dir):
    checked = verify_quotes(markdown, quotes)
    verified = sum(1 for item in checked if item["verified"])
    missing = [item for item in checked if not item["verified"]]
    fetched_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    record = {
        "url": url,
        "source_id": source_id or None,
        "fetched_at": fetched_at,
        "endpoint": DEFAULT_ENDPOINT,
        "http_status": status,
        "metadata": doc.get("metadata") or {},
        "quote_check": {
            "total": len(checked),
            "verified": verified,
            "missing": len(missing),
            "results": checked,
        },
        "markdown": markdown,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = out_dir / f"{slug_for(url, source_id)}-{stamp}.json"
    path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path, verified, missing


def self_test():
    markdown = "The plant cost US$82 million.\nIt was commissioned on 16 March 2017."
    quotes = ["US$82 million", "16 March 2017", "not present on this page"]
    checked = verify_quotes(markdown, quotes)
    assert checked[0]["verified"] is True
    assert checked[1]["verified"] is True
    assert checked[2]["verified"] is False
    print("self-test OK: exact normalization and rejection gate work")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("url", nargs="?", help="public source URL to capture")
    parser.add_argument("--source-id", help="curated source ID whose claim quotes should be verified")
    parser.add_argument("--quote", action="append", default=[], help="additional exact quote to verify")
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT), help="evidence directory")
    parser.add_argument("--endpoint", default=os.environ.get("FIRECRAWL_API_URL", DEFAULT_ENDPOINT))
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--max-age", type=int, help="accept Firecrawl cache up to this many milliseconds")
    parser.add_argument("--only-main-content", action="store_true")
    parser.add_argument("--allow-miss", action="store_true", help="exit 0 even when a quote is missing")
    parser.add_argument("--markdown-file", help="verify a previously captured markdown file instead of calling Firecrawl")
    parser.add_argument("--metadata-json", help="Firecrawl response or metadata JSON for --markdown-file")
    parser.add_argument("--self-test", action="store_true", help="run offline quote-gate checks")
    args = parser.parse_args()

    if args.self_test:
        self_test()
        return
    if not args.url:
        parser.error("URL is required unless --self-test is used")
    if args.metadata_json and not args.markdown_file:
        parser.error("--metadata-json requires --markdown-file")

    claims = claims_for_source(args.source_id)
    quotes = [row.get("verbatim_quote", "") for row in claims if row.get("verbatim_quote")]
    quotes.extend(args.quote)
    if args.source_id and not claims:
        raise SystemExit(f"No curated claims found for source_id={args.source_id}")

    if args.markdown_file:
        markdown = Path(args.markdown_file).read_text(encoding="utf-8")
        if not markdown.strip():
            raise SystemExit(f"markdown file is empty: {args.markdown_file}")
        doc = {}
        if args.metadata_json:
            payload = json.loads(Path(args.metadata_json).read_text(encoding="utf-8"))
            doc = payload.get("data", payload)
            if isinstance(doc, dict) and "metadata" not in doc:
                doc = {"metadata": doc}
        status = int((doc.get("metadata") or {}).get("statusCode", 200))
    else:
        api_key = load_api_key()
        status, doc, markdown = scrape(
            args.url,
            api_key,
            args.endpoint,
            args.only_main_content,
            args.max_age,
            args.timeout,
        )
    path, verified, missing = save_evidence(
        args.url,
        args.source_id,
        status,
        doc,
        markdown,
        quotes,
        Path(args.out_dir),
    )
    print(f"evidence: {path}")
    print(f"quotes: {verified} verified, {len(missing)} missing")
    if missing:
        for item in missing:
            print(f"MISSING: {item['quote'][:160]}")
        if not args.allow_miss:
            raise SystemExit(2)


if __name__ == "__main__":
    main()
