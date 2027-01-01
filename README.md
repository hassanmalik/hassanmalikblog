# hassanmalikblog

Personal technical publication for **Hassan Malik** focused on AI architecture, biotech software, scientific workflows, data systems, production engineering, and technical leadership.

## Live site

**https://demoisnotdone.com/**

The `/LOL` search tool on the same domain is a separate app and is not in this repository. The menu links to it, and its link preview uses `assets/lol-card.png`.

## Local preview

```bash
python -m http.server 8080
```

Then open `http://localhost:8080`.


## Publishing

GitHub Pages deploys the site from the `main` branch, so merging or pushing to `main` publishes it. The custom domain is set in `CNAME`.

When you change `assets/styles.css`, `assets/main.js` or `assets/visitor-counter.mjs`, update the `?v=` value in every page and the `VERSION` value in `tests/check_visual_regressions.py` and `tests/check_visitor_counter.py`, so browsers load the new file.

## Structure

- `index.html` — homepage
- `blog.html` — publication index and taxonomy
- `lab.html` — architecture experiments
- `about.html` — biography
- `contact.html` — contact routes
- `posts/` — long-form technical essays
- `assets/` — the one stylesheet every page shares, JavaScript and favicon

No package manager or build step is required.

## Verification

Install the development-only HTML parser with `python -m pip install -r requirements-dev.txt`, then run the complete publication check suite:

```powershell
python tools/check_site.py
```

## Publication taxonomy

Every post has three required `<article>` attributes:

- `data-pillar` — one of the six engineering domains shown on the Writing page.
- `data-archetype` — Build, Scale, Migrate, Optimize, Harden, Design, or Strategize.
- `data-article-type` — Original Essay or Publication Review.

Article context displays the same `Pillar × Archetype` classification and focused `.topic-tag` labels. Publication reviews must link to a first-party source in `.source-note`, state that the review is independent, paraphrase source claims, and avoid implying first-hand operation of the reviewed system.

When adding an article, give it a publish date in `.article-meta`, `article:published_time` and the JSON-LD `datePublished`, add its dated card to `blog.html`, add its canonical URL to `sitemap.xml`, provide unique title/description/Open Graph metadata and valid JSON-LD, then run the full verification command.


## SEO/content update (2026-08-22)

The publication now targets Principal Software Engineering, Applied AI, AI Architecture, Distributed Systems, Biotech/Life Sciences, Enterprise RAG, LLM Evaluation, and Forward Deployed Engineering search intent.
