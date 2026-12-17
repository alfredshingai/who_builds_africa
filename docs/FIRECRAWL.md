# Firecrawl source intake

Africa Contract Footprints accepts a claim only when a reviewer can point to the
publisher, the exact page, and the exact words that support it. Firecrawl is the
capture layer for that workflow: it fetches a public page, returns readable
markdown, and lets us test every quotation against the captured text before the
claim reaches `data/curated/`.

Firecrawl is not a truth oracle. It retrieves a page. The reviewer still decides
whether the page is authoritative, whether the claim is being read correctly,
and whether a date, value or role is being assumed rather than stated.

## Quick start

The tool is standard-library Python, so it needs no extra package:

```bash
python scripts/firecrawl_ingest.py --self-test
```

The self-test checks the quote gate offline. To capture a page, set an API key
in the environment or in the repository's gitignored `.env`:

```bash
export FIRECRAWL_API_KEY="fc-..."
python scripts/firecrawl_ingest.py "https://example.com/source" \
  --quote "the exact sentence you intend to cite"
```

The v2 scrape endpoint also works keyless at lower limits, but keyless requests
can be refused from VPN or proxy addresses. A free key avoids that failure mode.

## Verify a curated source

Pass a curated `source_id` and the script loads every quote recorded for that
source in `data/curated/claims.csv`, captures the page once, and checks each
quote against the markdown:

```bash
python scripts/firecrawl_ingest.py "https://example.com/source" \
  --source-id wba_src_01HREAL487
```

Example result:

```text
evidence: data/raw/firecrawl/wba_src_01HREAL487-example-com-source-...json
quotes: 2 verified, 0 missing
```

If any quote is missing, the command prints the unmet quote and exits with code
`2`. Use `--allow-miss` only when you are deliberately auditing a mismatch.

Matching is deliberately literal. Whitespace is collapsed, but punctuation,
spelling, numbers and names must match the captured page. A paraphrase is not a
verbatim quote. This is the point: the gate should fail when the evidence does
not say what the claim says.

## Replay a capture without another API call

If Firecrawl already returned the markdown, for example through a connected MCP
tool, pass it to the same gate instead of scraping again:

```bash
python scripts/firecrawl_ingest.py "https://example.com/source" \
  --source-id wba_src_01HREAL487 \
  --markdown-file captured.md \
  --metadata-json captured.json
```

`--markdown-file` holds the captured markdown. The optional
`--metadata-json` can be the whole Firecrawl response or its `metadata` object;
it is stored with the evidence. The command still exits `2` when a curated
quote is missing.

For a recorded example against a live source, see
[`FIRECRAWL_DEMO.md`](FIRECRAWL_DEMO.md).

## What gets stored

Every capture writes one ignored JSON file under `data/raw/firecrawl/` with:

- the URL and Firecrawl metadata;
- the UTC capture time and HTTP status;
- the full captured markdown;
- one result per quote: `verified`, `match_index`, and the normalized text.

Raw captures are not committed because a full page may not be ours to
redistribute. The durable public evidence remains the short quotation and source
URL in `data/curated/claims.csv`.

## Review workflow

1. **Discover** candidate sources with Firecrawl search or a normal web search.
2. **Capture** the authoritative page with `scripts/firecrawl_ingest.py`.
3. **Verify** that each proposed quote is present in the captured markdown.
4. **Curate** only what the source actually states. Leave unknown values blank;
   do not infer them from another project.
5. **Validate** the database and duplicate checks before opening a PR.

## Cost, caching and access

A markdown scrape costs one credit per page. JSON extraction and targeted
highlights cost more; PDFs cost per page. Use search or a site map to choose the
few pages that matter instead of crawling whole domains.

Firecrawl may serve a cached copy. Pass `--max-age 0` for a live fetch, or a
larger window for stable historical pages:

```bash
python scripts/firecrawl_ingest.py "https://example.com/source" \
  --source-id wba_src_01HREAL487 --max-age 0
```

Do not bypass paywalls, logins or robots restrictions. Record a source as
paywalled or inaccessible instead. Short quotations are stored as evidence; full
page text stays in the ignored local capture.

## Reproducible public build

This repository is also a working Firecrawl example:

- one-command, dependency-free capture;
- an exact-quote gate that can run offline in CI;
- a documented evidence schema;
- a public write-up at `/blog/verifying-infrastructure-claims-with-firecrawl/`;
- a reproducible dataset build from the same curated CSVs.

See the repository [README](../README.md) for the full build and validation
commands.
