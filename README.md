# WHO BUILDS AFRICA?

**Powered by the Africa Contract Footprints database**

> An open-source, source-tracked map and database documenting foreign participation in African infrastructure and development across time.

[![License: MIT](https://img.shields.io/badge/Code-MIT-green.svg)](LICENSE)
[![License: ODbL](https://img.shields.io/badge/Data-ODbL--1.0-blue.svg)](LICENSE-DATA)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey.svg)](LICENSE-DOCS)

**Initial focus:** Zimbabwe, Kenya, Ethiopia (expands to all African countries)

---

### What "builds" means

Neutral and evidence-led. A participation record may be:

financing · designing · constructing · engineering · supplying equipment · consulting · developing · operating · maintaining · managing · joint venture / consortium

We never imply a company built an entire project if evidence only shows financing, supply, or subcontracting. Every role is explicitly labelled.

### The product is the database

The map is the exploration interface; the real product is the structured, historically inclusive, source-tracked, versioned, auditable database behind it.

- **Historically inclusive:** any accessible period, including pre-2000, archived/scanned/non-English sources
- **Uncertainty preserved:** missing/unknown/approx dates, conflicting claims, and location precision are explicit - never invented
- **Evidence > narrative:** every material claim links to source + verbatim passage + evidence strength

### Explore (MVP)

- Interactive map of Africa → country → project markers (sized/shaped by precision)
- Filters: country, foreign origin, sector, role, status, year/range
- Project pages: timeline, organizations & roles, contract values, sources with evidence labels
- Downloads: CSV / JSON / GeoJSON / GeoPackage / SQLite - versioned releases

Live site: **Cloudflare Pages** - https://whobuildsafrica.pages.dev, auto-deployed from `main` on every push. The site is served from the repository root; `data/releases/` is static. See `app/` for local dev.

### Repository Structure

```
schema/          JSON Schema + vocabularies + ER diagram
data/curated/    validated CSVs (source of truth, PR-reviewed)
data/releases/   versioned exports (GeoJSON, GPKG, SQLite)
samples/         synthetic sample records (clearly labelled SYNTHETIC)
scripts/         validate.py, build.py, firecrawl_ingest.py (pydantic + Frictionless)
data/geo/        Africa country boundaries (Natural Earth 50m, public domain)
app/             static site (Astro + Svelte + MapLibre GL JS, self-hosted boundaries)
docs/            methodology, dictionary, sourcing guide (MkDocs)
```

### Quick Start (local)

```bash
git clone https://github.com/alfredshingai/who_builds_africa.git
cd who_builds_africa
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt  # pydantic, frictionless, etc.

# validate curated data
python scripts/validate.py --all

# build release artifacts from curated CSVs
python scripts/build.py --out data/releases/v0.1.0

# run static site (after Phase 3)
cd app && npm install && npm run dev
```

### Firecrawl source intake

The public evidence workflow uses Firecrawl to capture a source, then checks every proposed quotation against the captured markdown before it enters `data/curated/`.

```bash
# offline quote-gate test; no API key or network needed
python scripts/firecrawl_ingest.py --self-test

# capture a page and verify all curated quotes for one source
python scripts/firecrawl_ingest.py "https://example.com/source" \
  --source-id wba_src_01HREAL487

# replay markdown already returned by Firecrawl (for example through MCP)
python scripts/firecrawl_ingest.py "https://example.com/source" \
  --source-id wba_src_01HREAL487 \
  --markdown-file captured.md --metadata-json captured.json
```

Set `FIRECRAWL_API_KEY` in the environment or in the gitignored `.env` for normal use. See [`docs/FIRECRAWL.md`](docs/FIRECRAWL.md), the [recorded PPC capture](docs/FIRECRAWL_DEMO.md) (`2 verified, 0 missing`) and the public write-up, [Verifying infrastructure claims with Firecrawl](blog/verifying-infrastructure-claims-with-firecrawl/index.html). Raw captures stay local because full page text may not be ours to redistribute.

### Licenses

- **Code** → MIT (`LICENSE`)
- **Database** → ODbL-1.0 (`LICENSE-DATA`) - attribution + share-alike
- **Docs** → CC BY 4.0 (`LICENSE-DOCS`)
- **Source quotes** → remain © publishers (short quotations for evidence)
- **Map boundaries** → Natural Earth, public domain - see `NOTICE.md`

### Attribution

When you use the data, cite: `Africa Contract Footprints / WHO BUILDS AFRICA? (https://github.com/alfredshingai/who_builds_africa), ODbL-1.0, Release vX.Y.Z`

See `CITATION.cff` and `data/releases/*/CITATION.md`.

### Contributing

Read `CONTRIBUTING.md`, `DATA_METHODOLOGY.md`, `SOURCING_GUIDE.md`, `REVIEW_POLICY.md`. All public submissions are PR-reviewed before publication. Corrections: see `CORRECTIONS.md`.

Special thanks to [JJTGG (JAYJAYTGG)](https://github.com/JJTGG) for the mobile-first UI/UX improvements.

### Governance

See `GOVERNANCE.md` - maintainer: @alfredshingai, open to co-maintainers, transparent review, no paid gate.

---

The site runs on free and open-source tools with no proprietary map or runtime API. Firecrawl is an optional source-intake tool and is not required to read or reuse the data.
