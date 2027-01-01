from pathlib import Path
import json
import sys

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
errors = []

home = BeautifulSoup((ROOT / "index.html").read_text(encoding="utf-8"), "html.parser")
about = BeautifulSoup((ROOT / "about.html").read_text(encoding="utf-8"), "html.parser")
experience = BeautifulSoup((ROOT / "experience.html").read_text(encoding="utf-8"), "html.parser")

home_text = home.get_text(" ", strip=True).lower()
about_text = about.get_text(" ", strip=True).lower()
experience_text = experience.get_text(" ", strip=True).lower()

for anchor in ["data-engineering", "technical-programs"]:
    if not experience.select_one(f"#{anchor}"):
        errors.append(f"Experience page is missing recruiter destination: #{anchor}")

home_links = {link.get("href") for link in home.select("a[href]")}
for target in ["experience.html", "contact.html"]:
    if target not in home_links:
        errors.append(f"homepage is missing recruiter CTA to {target}")

if "staff and principal engineers" in about_text:
    errors.append("About page retains inflated Staff/Principal positioning")
if "solutions architect" not in about_text:
    errors.append("About page does not present a coherent Solutions Architect identity")
for phrase in ["data engineering", "ai engineering", "software engineering", "technical program leadership"]:
    if phrase not in about_text:
        errors.append(f"About page is missing recruiting path: {phrase}")

if not experience.select_one(".experience-lens"):
    errors.append("Experience page lacks an architecture capability summary")
for capability in ["technical discovery", "solution design", "delivery and adoption"]:
    if capability not in experience_text:
        errors.append(f"Experience page is missing capability: {capability}")

experience_roles = experience.select(".timeline-item .timeline-role")
if len(experience_roles) != 5:
    errors.append("Experience page must present five leadership-oriented role titles")
elif any("lead" not in role.get_text(" ", strip=True).lower() for role in experience_roles):
    errors.append("Each experience role must foreground a leadership scope")

official_roles = [
    role.get_text(" ", strip=True).removeprefix("Official role:").strip()
    for role in experience.select(".timeline-item .official-role")
]
expected_official_roles = [
    "Senior Data Engineer / Software Engineer",
    "Technical Program Manager",
    "Technical Program Manager",
    "Release & Testing Manager",
    "Data Engineer — Logistics & Reverse Logistics",
]
if official_roles != expected_official_roles:
    errors.append(f"Experience page must preserve verified official titles: {official_roles}")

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

print("PASS: About, Experience and homepage role positioning")
