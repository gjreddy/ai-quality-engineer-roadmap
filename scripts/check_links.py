"""Check links in every Markdown file. Local files and headings always; web links with --external."""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)\s]+)\)")


def anchors(path: Path) -> set:
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    heads = re.findall(r"^#+\s+(.+)$", text, flags=re.M)
    return {re.sub(r"[^\w\- ]", "", h.lower()).strip().replace(" ", "-") for h in heads}


def fetch(url: str) -> tuple:
    out = subprocess.run(["curl", "-sL", "-o", "/dev/null", "-m", "25", "-A", "Mozilla/5.0",
                          "-w", "%{http_code} %{url_effective}", url],
                         capture_output=True, text=True).stdout
    code, _, final = out.partition(" ")
    return url, code, final


bad, external = [], set()
for md in sorted(ROOT.rglob("*.md")):
    for link in LINK.findall(md.read_text(encoding="utf-8")):
        if link.startswith("http"):
            external.add(link)
            continue
        target, _, frag = link.partition("#")
        path = (md.parent / target).resolve() if target else md
        if not path.exists():
            bad.append(f"{md.relative_to(ROOT)}: missing {link}")
        elif frag and frag not in anchors(path):
            bad.append(f"{md.relative_to(ROOT)}: no heading {link}")

if "--external" in sys.argv:
    with ThreadPoolExecutor(12) as pool:
        for url, code, final in pool.map(fetch, sorted(external)):
            if code != "200":
                bad.append(f"{code} {url}")
            elif "--verbose" in sys.argv and final.rstrip("/") != url.rstrip("/"):
                print(f"redirect {url} -> {final}")

print("\n".join(bad) or f"OK: local links fine, {len(external)} web links found")
sys.exit(bool(bad))
