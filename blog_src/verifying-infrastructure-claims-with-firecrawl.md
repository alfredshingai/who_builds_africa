---
title: Verifying infrastructure claims with Firecrawl
date: 2026-12-16
excerpt: How a web capture becomes checkable evidence, and why every quotation in this database has to survive an exact-match gate.
tags: firecrawl, methodology, open-source
---

A database about who builds African infrastructure is only useful if you can check it. Press releases paraphrase. Procurement notices omit values. News articles compress a project's history into a sentence. A model-generated summary can sound precise while quietly changing a date or a role.

Africa Contract Footprints handles that problem with a narrow rule: every claim carries a publisher, a URL and a **verbatim quote** from the page. The quote is not decoration. It is the part a reader can search for, read in context and disagree with.

The new public source-intake tool, [`scripts/firecrawl_ingest.py`](https://github.com/alfredshingai/who_builds_africa/blob/main/scripts/firecrawl_ingest.py), makes that rule executable. It uses [Firecrawl](https://firecrawl.dev) to capture a page as markdown, then tests proposed quotations against the captured text before anything is curated.

## Capture, then verify

The workflow is intentionally small:

```bash
python scripts/firecrawl_ingest.py --self-test

python scripts/firecrawl_ingest.py "https://example.com/source" \
  --source-id wba_src_01HREAL487
```

The first command runs offline and checks the quote gate itself. The second loads every quotation already recorded for that source, captures the page once through Firecrawl's v2 scrape endpoint, and reports how many quotes matched.

```text
evidence: data/raw/firecrawl/wba_src_01HREAL487-example-com-source-...json
quotes: 2 verified, 0 missing
```

A missing quote exits with code `2` and prints the unmet text. The default is strict because the useful failure is the one that stops a paraphrase from being presented as evidence.

Matching collapses whitespace, but it does not fuzzy-match. Punctuation, spelling, numbers and names have to survive. If a page says "about US$82 million" and a proposed claim says "US$82 million contract", the gate can confirm the figure appears but the reviewer still has to decide whether "contract" is supported. That is a human judgement, not a string comparison.

## A real capture

This is not a fixture. Firecrawl captured the [PPC Harare commissioning press release](https://ppc.africa/media-center/ppc-news/harare-commissioning-press-release) (`wba_src_01HREAL487`): HTTP 200, a cached page from 16 December 2026, captured for review the next day. The same release states both claims:

> The new PPC Harare plant, officially commissioned by His Excellency, President Mugabe, is an $82 million, world-class facility that boasts the latest technology in the construction industry.

> PPC Harare plant was built to international standards, with technology and expertise from Sinoma International Engineering from China.

Replayed through the quote gate, the capture reported:

```text
evidence: data/raw/firecrawl/wba_src_01HREAL487-ppc-africa-media-center-ppc-news-harare-commissioning-press-release-...-20261217T132654Z.json
quotes: 2 verified, 0 missing
```

The full markdown stays in the ignored local evidence file. The public record is the URL, the two quotations and the claim rows that point to them. The exact run is documented in [`docs/FIRECRAWL_DEMO.md`](https://github.com/alfredshingai/who_builds_africa/blob/main/docs/FIRECRAWL_DEMO.md).

## What the capture contains

Each capture writes a JSON file under `data/raw/firecrawl/` with the URL, Firecrawl metadata, capture time, the markdown and one result per quote. The file is ignored by git. Full page text may not be ours to redistribute, and the durable public evidence is the short quotation and URL in `data/curated/claims.csv`.

The tool needs no third-party Python package. Set `FIRECRAWL_API_KEY` in the environment or in the repository's gitignored `.env` for normal use. Keyless requests work at lower limits, but can be refused from VPN or proxy addresses, which is why the documentation recommends a free key.

## Why this matters for the Zimbabwe batch

The latest release adds 16 documented projects and 18 sources, from the PPC Harare cement plant and Huaxin's Mount Hampden grinding station to the Dinson Manhize steel complex, Zimplats' smelter and solar projects, Arcadia and Bikita lithium sulphate plants, and a set of smaller grid, water and defence projects.

Those records also show the limits of the method. Some sources confirm a project's capacity but not its cost. Some give a publication date rather than a commissioning date. Some name a contractor for one phase and stay silent on another. The database records the gaps as blanks or as `uncorroborated`; it does not fill them with a plausible number.

That is the standard the Firecrawl tool is built to protect: capture the page, quote it exactly, and let the absence of evidence remain visible.

## A reproducible public build

The repository is meant to be a working example, not a claim about a private pipeline. It includes the capture tool, an offline self-test, a documented evidence schema and the same validation commands used for the published release. Firecrawl supplies the capture; the review and the data model remain open to inspection.

Read the full guide at [`docs/FIRECRAWL.md`](https://github.com/alfredshingai/who_builds_africa/blob/main/docs/FIRECRAWL.md), explore the [map](/app/), or [suggest a correction](https://github.com/alfredshingai/who_builds_africa/issues) with the evidence attached.
