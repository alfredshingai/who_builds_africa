# Firecrawl evidence store

`scripts/firecrawl_ingest.py` writes one JSON file per captured source here.

Each file contains the URL, Firecrawl metadata, the captured markdown, and the
result of checking every requested verbatim quote against that markdown. The
files are intentionally not committed: they can contain full page text that is
not ours to redistribute, and the reviewed evidence lives in
`data/curated/claims.csv` as short quotations.

Run the offline quote-gate test any time:

```bash
python scripts/firecrawl_ingest.py --self-test
```

Capture a source and verify its curated claims:

```bash
python scripts/firecrawl_ingest.py "https://example.com/source" \
  --source-id wba_src_01HREAL487
```

See `docs/FIRECRAWL.md` for the full workflow and `blog/` for the public write-up.
