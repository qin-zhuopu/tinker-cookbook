# Applied Compute Blog Archive (Markdown)

All 23 blog posts from https://www.appliedcompute.com/blog downloaded and converted to Markdown.

## Output

- `posts_md/` — final Markdown files, one per post. Each has YAML frontmatter:
  - `title` — post title
  - `date` — publish date (e.g. `MAY 8, 2026`)
  - `authors` — author(s), when listed
  - `source` — original URL
- `_raw/` — original downloaded HTML (source data, kept for re-conversion)
- `posts.json` — canonical list of post URLs

## Scripts (reproducibility)

- `download.py` — fetches raw HTML for each post (honors `HTTP_PROXY`/`HTTPS_PROXY` env vars)
- `convert.py` — parses each HTML into Markdown with BeautifulSoup + html2text

## Notes

- Posts come from four sections: `/research`, `/platform`, `/company`, `/case-studies` (the full blog listing, no pagination).
- Math on research posts is preserved as LaTeX source; some inline math may appear with
  duplicate alt-text/rendered fragments due to the CMS's accessible-rendering markup.
- Case-study pages are landing-style articles; their footer labels ("SHARE", "ABOUT THE COMPANY", etc.) are retained in the Markdown.
