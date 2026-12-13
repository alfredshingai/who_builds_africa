# Writing for the Africa Contract Footprints blog

Blog posts are written in Markdown here in `blog_src/`, then built into
static HTML under `blog/` by `scripts/build_site.py` (Python standard
library only — nothing to install).

## Publish a post

1. Copy `_template.md` to a new file named after the post, e.g.
   `my-post-title.md`. The filename becomes the page address:
   `/blog/my-post-title/`
2. Fill in the front matter between the `---` lines:
   - `title:` (required) — the headline
   - `date:` (required) — `YYYY-MM-DD`
   - `excerpt:` — card/search summary. Optional; defaults to the first paragraph.
   - `tags:` — comma-separated labels
   - `author:` — optional byline addition
3. Write the post under the front matter.
4. Build and preview:

   ```bash
   python3 scripts/build_site.py
   python3 -m http.server 8137 --bind 127.0.0.1   # http://localhost:8137/blog/
   ```

5. Commit **both** this source file and the generated `blog/` pages
   (and the regenerated root `index.html`), then push — deployment
   serves committed static files only.

Posts are listed newest-first on `/blog/` and the three newest appear
in the homepage "Latest from the blog" section. Deleting a source file
and rebuilding removes its generated page.

## Supported Markdown

Headings `#`–`######`, paragraphs, **bold**, *italic*, `` `code` ``,
links `[text](url)`, images `![alt](src)`, unordered/ordered lists,
blockquotes (`>`), horizontal rules (`---`), fenced code blocks.
Nested lists and tables are not supported — keep prose simple, the
same discipline the database applies to claims.

Images: put files under `blog/` assets you reference (e.g.
`blog/images/…` — note the builder removes unknown *directories*
directly under `blog/`, so keep images in `blog/images/`), or link
externally. Reference them root-relative: `![Alt text](/blog/images/name.jpg)`.

## The welcome post

`welcome-to-africa-contract-footprints.md` is a starter piece written
at launch. Edit it freely or delete it and rebuild.
