# Firecrawl demo: a real capture, two exact quotes

This is a recorded run against a live public source, not a fixture.

**Source:** [PPC Harare Commissioning Press Release](https://ppc.africa/media-center/ppc-news/harare-commissioning-press-release)  
**Curated source ID:** `wba_src_01HREAL487`  
**Capture:** Firecrawl scrape, HTTP `200`, `cacheState: hit`, cached `2026-12-16T07:54:10.628Z`, captured for review on `2026-12-17`  
**Result:** `2 verified, 0 missing`

The page states both claims in the same release:

> The new PPC Harare plant, officially commissioned by His Excellency, President Mugabe, is an $82 million, world-class facility that boasts the latest technology in the construction industry.

> PPC Harare plant was built to international standards, with technology and expertise from Sinoma International Engineering from China.

Those are the two quotations stored for this source. The first supports the project value; the second supports the engineering role. Neither is a paraphrase.

## What the gate reported

The captured markdown was replayed through the public source-intake tool:

```text
evidence: data/raw/firecrawl/wba_src_01HREAL487-ppc-africa-media-center-ppc-news-harare-commissioning-press-release-3b91c329c6-20261217T132654Z.json
quotes: 2 verified, 0 missing
```

The evidence record contains the URL, Firecrawl metadata, capture time, the captured markdown and one result per quote, including `match_index`. The raw record stays local and ignored by git; the public evidence is the URL and the short quotations above.

## Reproduce the check

With a Firecrawl key:

```bash
python scripts/firecrawl_ingest.py \
  "https://ppc.africa/media-center/ppc-news/harare-commissioning-press-release" \
  --source-id wba_src_01HREAL487
```

Or replay markdown already returned by a Firecrawl MCP tool, without another API call:

```bash
python scripts/firecrawl_ingest.py \
  "https://ppc.africa/media-center/ppc-news/harare-commissioning-press-release" \
  --source-id wba_src_01HREAL487 \
  --markdown-file captured.md \
  --metadata-json captured.json
```

The `--markdown-file` path makes the exact-match gate usable in an agent workflow where Firecrawl is connected as an MCP server. The metadata file is optional; when supplied, its `metadata` object is stored with the evidence.

## Why this example

It shows the whole contract in one page:

- a real publisher and a stable URL;
- a dated release with a specific value and a named engineering role;
- quotations that can be searched verbatim;
- a machine check that fails on a paraphrase;
- a public record that does not republish the full page.

See the full workflow in [FIRECRAWL.md](FIRECRAWL.md) and the write-up at [Verifying infrastructure claims with Firecrawl](https://whobuildsafrica.pages.dev/blog/verifying-infrastructure-claims-with-firecrawl/).
