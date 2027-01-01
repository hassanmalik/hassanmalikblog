from pathlib import Path
import json
import sys

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
errors = []

home = BeautifulSoup((ROOT / "index.html").read_text(encoding="utf-8"), "html.parser")
about = BeautifulSoup((ROOT / "about.html").read_text(encoding="utf-8"), "html.parser")

home_text = home.get_text(" ", strip=True).lower()
about_text = about.get_text(" ", strip=True).lower()

home_links = {link.get("href") for link in home.select("a[href]")}
for target in ["contact.html"]:
    if target not in home_links:
        errors.append(f"homepage is missing recruiter CTA to {target}")

if "staff and principal engineers" in about_text:
    errors.append("About page retains inflated Staff/Principal positioning")
if "solutions architect" not in about_text:
    errors.append("About page does not present a coherent Solutions Architect identity")
for phrase in ["data engineering", "ai engineering", "software engineering", "technical program leadership"]:
    if phrase not in about_text:
        errors.append(f"About page is missing recruiting path: {phrase}")

schema = home.select_one('script[type="application/ld+json"]')
if not schema:
    errors.append("homepage Person schema is missing")
else:
    data = json.loads(schema.string)
    job_title = data.get("jobTitle", "")
    if not job_title or job_title.lower() not in home_text:
        errors.append("homepage schema job title does not match the visible role")

if errors:
    print("FAIL")
    print("\n".join(f"- {error}" for error in errors))
    sys.exit(1)

print("PASS: About and homepage role positioning")
