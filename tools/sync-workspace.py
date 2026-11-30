"""Synchronize embedded shell assets; --check rejects stale generated pages."""
from pathlib import Path
import re, sys
root=Path(__file__).resolve().parents[1]
check="--check" in sys.argv
for path in ("index.html","illustrations.html","ui-library/index.html","story.html","shop.html"):
    page=root/path
    before=page.read_text(encoding="utf-8")
    after=before
    for tag,ident,src in (("style","studio-shared-css","studio.css"),("script","studio-workspace-js","workspace.js")):
        pattern=rf'<{tag} id="{ident}">[\s\S]*?</{tag}>'
        replacement=f'<{tag} id="{ident}">\n'+(root/src).read_text(encoding="utf-8").strip()+f'\n</{tag}>'
        after,count=re.subn(pattern,lambda _:replacement,after)
        if count!=1: raise SystemExit(f"{path}: missing or duplicate {ident}")
    if before!=after:
        if check: raise SystemExit(f"{path}: embedded workspace assets are stale; run python tools/sync-workspace.py")
        page.write_text(after,encoding="utf-8")
print("Workspace HTML/CSS/JS versions match")
