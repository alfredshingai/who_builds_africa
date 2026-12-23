# API & Data Access - Africa Contract Footprints

All data is static, versioned, and FOSS. No auth, no paid gate. Fetch directly from `https://whobuildsafrica.pages.dev` or GitHub raw.

## Releases

- **Current:** `data/releases/v0.9.25/` - 387 projects (54 countries), 616 orgs, 373 contracts, 747 participations, 585 sources, 1120 claims, 124 financing records, 412 events
- **Previous:** `data/releases/v0.9.19/` and all earlier versions are preserved under `data/releases/`
- **Demo synthetic:** `data/releases/v0.1.0-synthetic/` - 5 synthetic projects (schema demo)
- **Source of truth:** `data/curated/*.csv` - PR-reviewed, `validate.py` enforced

## Files per release

```
data/releases/v0.9.25/
  data.json              # all tables in one JSON (for app)
  projects.json, organizations.json, contracts.json, participation_records.json,
  financing_records.json, sources.json, claims.json, events.json, dates.json, project_locations.json
  projects.geojson       # Point + LineString (corridor), precision in properties
  projects.csv, organizations.csv, ... (CSV mirrors)
  footprints.sqlite      # SQLite with projects table + all CSVs as tables
  CITATION.md
```

## Stable IDs

`wba_prj_*`, `wba_org_*`, `wba_ctr_*`, `wba_par_*`, `wba_src_*`, `wba_clm_*`, `wba_evt_*`, `wba_date_*` - never reused, ULID-based. Use for citations.

## Examples

```bash
# All projects
curl https://whobuildsafrica.pages.dev/data/releases/v0.9.25/projects.json

# GeoJSON for map
curl https://whobuildsafrica.pages.dev/data/releases/v0.9.25/projects.geojson

# One project + its participations
curl https://whobuildsafrica.pages.dev/data/releases/v0.9.25/data.json | jq '.projects[] | select(.id=="wba_prj_01HREAL001")'

# Organizations active in >1 country
curl https://whobuildsafrica.pages.dev/data/releases/v0.9.25/participation_records.json | jq

# CSV download
curl -O https://whobuildsafrica.pages.dev/data/releases/v0.9.25/claims.csv
```

## Pagination, rate limit, caching

No server - CDN cached (`Cache-Control: public, max-age=3600, stale-while-revalidate=86400` via `_headers`). Client loads all 387 projects at once (2.3MB data.json). For future >1k rows, add `?limit=&offset=` in API layer (planned `Datasette`/`PostgREST`).

## Licenses

- Data: ODbL-1.0 (`LICENSE-DATA`) - attribution + share-alike
- Code: MIT (`LICENSE`)
- Docs: CC BY 4.0 (`LICENSE-DOCS`)

Cite: `Africa Contract Footprints / WHO BUILDS AFRICA? v0.9.25, ODbL-1.0, https://github.com/alfredshingai/who_builds_africa`
