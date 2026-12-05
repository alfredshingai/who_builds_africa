# Notices & Attribution

## WHO BUILDS AFRICA? - Licensing Split

- **Code** (`/app`, `/scripts`, `/src`, workflows): MIT - see `LICENSE`
- **Database** (`/data/curated`, `/data/releases` and exports): ODbL-1.0 - see `LICENSE-DATA`
- **Documentation** (`README.md`, `/docs`, `DATA_*.md`): CC BY 4.0 - see `LICENSE-DOCS`
- **Source excerpts** (`verbatim_quote` in `claims.csv`): © their publishers, short quotations only

## Map & Geographic Data

- Map rendering: **MapLibre GL JS** (BSD-3-Clause)
- Boundaries: **Natural Earth** 50m admin-0 countries (public domain), self-hosted at
  `data/geo/africa_countries.geojson`; rebuild with `scripts/build_countries_geojson.py`.
- Tiles: none. The map makes no external tile requests and needs no OSM tile attribution.
- Geocoding: **Nominatim** (if self-hosted, GPL-2.0; hosted courtesy limits apply)
- Display on map: `Country boundaries © Natural Earth (public domain)`

## Third-Party Data

Facts extracted from public sources remain with their publishers. This project only organizes citations. See `DATA_METHODOLOGY.md` and each record's `sources` for publisher attribution.

## Privacy

No personal data is collected. Records describe organizations and public projects only.
