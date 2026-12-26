"""Render a static catalogue from the current Git checkout. No network or packages."""
from __future__ import annotations

import argparse
import html
from html.parser import HTMLParser
from pathlib import Path
import shutil
import subprocess
from urllib.parse import quote


FEATURED = {"rattle-lab.html": "lab", "Rattle-course-offline.html": "book"}
MARKER = "<!-- additional pages -->"
IGNORED = {"node_modules", "__pycache__"}


class Head(HTMLParser):
    """Read just the metadata. Never execute or embed submitted markup."""
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.title = ""
        self.description = ""
        self.done = False

    def handle_starttag(self, tag, attrs):
        if self.done:
            return
        if tag == "title":
            self.in_title = True
        elif tag == "body":
            self.done = True
        elif tag == "meta":
            fields = dict(attrs)
            if (fields.get("name") or "").lower() == "description":
                self.description = fields.get("content") or ""

    def handle_data(self, data):
        if self.in_title and not self.done:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "head":
            self.done = True


def clean(value, size):
    value = " ".join(value.split())
    return html.escape(value if len(value) <= size else value[:size - 1] + "…")


def card(file, name):
    parser = Head()
    with file.open(encoding="utf-8-sig", errors="replace") as source:
        for _ in range(32):
            chunk = source.read(8192)
            if not chunk:
                break
            try:
                parser.feed(chunk)
            except (AssertionError, ValueError):
                break
            if parser.done:
                break
    title = clean(parser.title, 120) or html.escape(file.stem)
    description = clean(parser.description, 180)
    path = html.escape(name)
    url = "./" + quote(name, safe="/")
    return f"""<article class="card doc" data-file="{path}">
 <div class="art" aria-hidden="true"><svg viewBox="0 0 540 218" preserveAspectRatio="xMidYMid slice"><use href="#document" width="540" height="218"/></svg></div>
 <div class="info">
  <h2><a class="open" href="{url}">{title}<svg class="ui" aria-hidden="true"><use href="#arrow"/></svg></a></h2>
  <p>{description}</p>
  <div class="stats">
   <span class="filepath"><svg class="ui" aria-hidden="true"><use href="#file"/></svg><bdi>{path}</bdi></span>
   <a class="icon" href="{url}" download><svg class="ui" aria-hidden="true"><use href="#download"/></svg></a>
  </div>
 </div>
</article>"""


def build(root, out):
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise ValueError("Choose a new or empty output directory.")
    template = (root / "index.html").read_text(encoding="utf-8")
    if template.count(MARKER) != 1:
        raise ValueError("index.html is reserved for Rattle Hub. Rename your new page.")
    out.mkdir(parents=True, exist_ok=True)
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    pages = {}
    for path in files.decode("utf-8").split("\0"):
        if not path or path == "index.html":
            continue
        item = Path(path)
        if any(p.startswith(".") or p in IGNORED for p in item.parts):
            continue
        src = root / item
        if src.is_symlink() or not src.is_file() or not src.resolve().is_relative_to(root):
            continue
        dst = out / item
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        if item.suffix.lower() in (".htm", ".html"):
            pages[path] = dst

    for name, kind in FEATURED.items():
        start, end = f"<!-- {kind} start -->", f"<!-- {kind} end -->"
        if name not in pages:
            left, _, block = template.partition(start)
            template = left + block.partition(end)[2]
    extra = sorted(pages.keys() - FEATURED.keys(), key=lambda k: (k.casefold(), k))
    index = template.replace(MARKER, "\n".join(card(pages[n], n) for n in extra))
    if index.count('<a class="open"') != len(pages):
        raise ValueError("Catalogue count does not match the published HTML files.")
    (out / "index.html").write_text(index, encoding="utf-8")
    (out / ".nojekyll").touch()
    print(f"Generated {len(pages)} links, including {len(extra)} new or uncurated pages.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    build(Path(__file__).resolve().parents[2], cli.parse_args().output.resolve())
