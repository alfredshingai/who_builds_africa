# UI/UX contribution review

**Contributor:** JAYJAYTGG (JJTGG), independent open-source contribution.

## Proposed pull request

**Title:** Improve the mobile-first, evidence-led geospatial explorer and public site

The homepage, explorer and editorial pages share a coherent visual system.
The explorer prioritizes search, filters, map/list/table switching and
source-backed evidence. Directory searches announce matching counts; keyboard
users can access chart data and apply filters without a canvas interaction.
The map retains precision-aware geometry and country-level fallback semantics.
The release is v0.9.30 (452 projects, 54 countries).

### Review scope

- `scripts/site_templates/home.html`, `index.html`, `scripts/build_site.py`:
  generated public overview, release cards, map and downloads.
- `app/index.html`, `assets/explorer.css`: responsive explorer, shared URL
  state, evidence dialog, filters, directory and analytics improvements.
- `assets/design-system.css`, `assets/home.css`, `assets/editorial.css`,
  `scripts/site_templates/blog_index.html`, `scripts/site_templates/post.html`,
  `blog/**/index.html`: shared site styles and generated editorial pages.
- `tests/frontend.test.cjs`, `tests/frontend-browser.cjs`,
  `.github/workflows/frontend-browser.yml`, `.github/workflows/validate.yml`:
  real-release regression checks and cross-engine browser CI.

### Verification

- Run `python scripts/build_site.py` twice; generated HTML must be deterministic.
- Run `node --test tests/frontend.test.cjs` from the repository root.
- Inspect the browser workflow on this branch. It tests 320, 390, 768 and
  1440px widths, evidence and keyboard focus, filters, table, CSV download,
  directories, chart interaction, editorial pages, actual Chromium map
  layers, and unavailable-map recovery. It saves screenshots, axe results
  and logs. A local readiness budget is not a real-world performance benchmark.
- Check upstream validation workflow and compare the contribution against
  current upstream. Data, source records and release artifacts must be unchanged
  relative to the reconciled upstream revision.

### Boundaries

This is a static frontend contribution, not a database, schema, sourcing,
licensing or API redesign. Analytics origin totals count organization-country
relations, not participation totals; the existing USD-value chart now includes
the open-ended 5bn+ bin. The prose and charts remain descriptive, not measures
of influence or impact. Inline event handlers and CDN runtime dependencies
remain; automated axe checks are not a complete accessibility audit. Locale
coverage remains partial, and real-device testing is a separate follow-up.

No upstream pull request is submitted without JAYJAYTGG's approval.
