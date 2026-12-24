from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.h1 = 0
        self.errors = []
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1": self.h1 += 1
        if "id" in attrs:
            if attrs["id"] in self.ids: self.errors.append("duplicate id: " + attrs["id"])
            self.ids.add(attrs["id"])
        if tag == "img" and "alt" not in attrs: self.errors.append("missing image alt")
        for key in ("href","src"):
            if key in attrs: self.links.append(attrs[key])

pages = {path: Page(path) for path in ROOT.rglob("*.html")}
errors = []
for path, page in pages.items():
    errors.extend((str(path.relative_to(ROOT)),e) for e in page.errors)
    if page.h1 != 1: errors.append((str(path.relative_to(ROOT)), "expected one H1"))
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc: continue
        if url.path.startswith("/Good.Games.Website/"):
            target = ROOT / unquote(url.path.removeprefix("/Good.Games.Website/"))
        elif url.path:
            target = (path.parent / unquote(url.path)).resolve()
        else:
            target = path
        if target.is_dir(): target = target / "index.html"
        if not target.is_file():
            errors.append((str(path.relative_to(ROOT)),link,"missing target"))
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append((str(path.relative_to(ROOT)),link,"missing fragment"))
for error in errors: print(*error)
print(f"Checked {len(pages)} HTML pages and all local links; {len(errors)} errors.")
raise SystemExit(bool(errors))
