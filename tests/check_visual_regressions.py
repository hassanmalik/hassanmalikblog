from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
VERSION = "20270101-1"
errors = []

for path in sorted(ROOT.rglob("*.html")):
    if ".worktrees" in path.relative_to(ROOT).parts:
        continue
    text = path.read_text(encoding="utf-8")
    if "<style" in text:
        errors.append(f"{path.relative_to(ROOT)}: page styles belong in assets/styles.css")
    if not re.search(rf'href="(?:\.\./|/)?assets/styles\.css\?v={VERSION}"', text):
        errors.append(f"{path.relative_to(ROOT)}: versioned stylesheet")
    if path.name != "404.html":
        if not re.search(rf'src="(?:\.\./)?assets/main\.js\?v={VERSION}"', text):
            errors.append(f"{path.relative_to(ROOT)}: versioned script")

css = (ROOT / "assets" / "styles.css").read_text(encoding="utf-8")
for retired in ["--serif", "--paper", "--night", "--acid"]:
    if retired in css:
        errors.append(f"assets/styles.css: retired theme token {retired}")
for rule in [
    ".motion-ready [data-motion-cue]",
    ".motion-ready [data-motion-cue].is-visible",
    "@media(prefers-reduced-motion:reduce)",
]:
    if rule not in css:
        errors.append(f"assets/styles.css: motion styling missing {rule}")

script = (ROOT / "assets" / "main.js").read_text(encoding="utf-8")
for behavior in ["prefers-reduced-motion", "IntersectionObserver", "data-motion-cue", "const revealPassedCues"]:
    if behavior not in script:
        errors.append(f"assets/main.js: motion system missing {behavior}")

if errors:
    print("FAIL")
    print("\n".join(f"- {error}" for error in errors))
    sys.exit(1)
print("PASS: one cache-busted stylesheet and theme")
