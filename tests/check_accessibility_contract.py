from pathlib import Path
from bs4 import BeautifulSoup
import sys

ROOT=Path(__file__).resolve().parents[1]
errors=[]
for path in sorted(ROOT.rglob("*.html")):
    if ".worktrees" in path.relative_to(ROOT).parts:
        continue
    soup=BeautifulSoup(path.read_text(encoding="utf-8"),"html.parser")
    main=soup.find("main",id="main-content")
    skip=soup.find("a",string=lambda value:value and value.strip()=="Skip to content")
    if not main: errors.append(f"{path.relative_to(ROOT)}: main-content")
    if not skip or skip.get("href")!="#main-content": errors.append(f"{path.relative_to(ROOT)}: skip link")
    if not soup.select_one("nav[aria-label] details.mobile-menu > summary"):
        errors.append(f"{path.relative_to(ROOT)}: accessible mobile menu")
    expected=["Experience","Lab","Writing","About","Contact"]
    desktop=[a.get_text(" ",strip=True) for a in soup.select(".desktop-links a, .nav-contact")]
    mobile=[a.get_text(" ",strip=True) for a in soup.select(".mobile-menu a")]
    if desktop!=expected: errors.append(f"{path.relative_to(ROOT)}: desktop menu {desktop}")
    if mobile!=expected: errors.append(f"{path.relative_to(ROOT)}: mobile menu {mobile}")
    if path.parent.name=="posts" and not soup.select_one(".article-next a[href]"):
        errors.append(f"{path.relative_to(ROOT)}: related reading")
if errors:
    print("FAIL")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print("PASS: accessible publication chrome")
