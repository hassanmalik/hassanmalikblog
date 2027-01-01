from pathlib import Path
from bs4 import BeautifulSoup
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
dates = {}
for path in sorted((ROOT / "posts").glob("*.html")):
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    visible = soup.select_one(".article-meta time[datetime]")
    meta = soup.find("meta", attrs={"property": "article:published_time"})
    schema = [json.loads(s.string).get("datePublished") for s in soup.find_all("script", type="application/ld+json")]
    found = {visible and visible["datetime"], meta and meta.get("content"), next((d for d in schema if d), None)}
    if len(found) != 1 or None in found:
        errors.append(f"posts/{path.name}: publish dates missing or inconsistent {found}")
    else:
        dates[f"posts/{path.name}"] = found.pop()

for page, selector in [("blog.html", ".publication-card"), ("index.html", ".writing-grid article, .feature")]:
    soup = BeautifulSoup((ROOT / page).read_text(encoding="utf-8"), "html.parser")
    for card in soup.select(selector):
        href = card.get("href") or card.select_one("a[href]")["href"]
        shown = card.select_one("time[datetime]")
        if not shown or shown["datetime"] != dates.get(href):
            errors.append(f"{page}: date for {href}")

if errors:
    print("FAIL")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print(f"PASS: consistent publish dates for {len(dates)} articles")
