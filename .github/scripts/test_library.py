"""Exercise add, rename and delete in a disposable repo, never on the live site."""
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote
from library import build

template = Path(__file__).resolve().parents[2] / "index.html"

with TemporaryDirectory() as temp:
    folder = Path(temp).resolve()
    root = folder / "example"
    root.mkdir()

    def git(*args):
        subprocess.run(["git", *args], cwd=root, check=True)

    def render(name, count):
        git("add", "-A")
        out = folder / name
        build(root, out)
        text = (out / "index.html").read_text(encoding="utf-8")
        assert text.count('<a class="open"') == count
        return text

    git("init", "-q")
    (root / "index.html").write_bytes(template.read_bytes())
    (root / "Rattle-course-offline.html").write_bytes(b"original")
    (root / "rattle-lab.html").write_bytes(b"original")
    assert "Rattle Course" in render("before", 2)

    path = '资料 库/测试 #1 & 50% ?.HTML'
    new = root / path
    new.parent.mkdir()
    new.write_text("""<title>第一课 &amp; &lt;img onerror=1&gt;</title>
    <meta name="description" content="A &quot;quote&quot; and &lt;script&gt;">
    <body><img src="icon.svg"></body>""", encoding="utf-8")
    (new.parent / "icon.svg").write_text("<svg/>")
    (new.parent / "index.html").write_text("no title")
    (root / ".hidden.html").write_text("private")
    (root / "shortcut.html").symlink_to(new)
    (root / ".github").mkdir()
    (root / ".github/ignore.html").write_text("hidden")
    (root / "notes.htm").write_text("<title>Release notes</title>")
    text = render("added", 5)
    assert text.count('href="./' + quote(path) + '"') == 2
    assert "第一课 &amp; &lt;img onerror=1&gt;" in text
    assert 'A &quot;quote&quot; and &lt;script&gt;' in text
    assert "Release notes" in text
    assert (folder / "added" / path).read_bytes() == new.read_bytes()
    assert (folder / "added" / new.parent.name / "icon.svg").is_file()
    assert not (folder / "added" / "shortcut.html").exists()
    assert not (folder / "added" / ".github").exists()
    assert not (folder / "added" / ".hidden.html").exists()
    new.rename(root / "renamed.html")
    (root / "notes.htm").unlink()
    (root / "rattle-lab.html").unlink()
    text = render("changed", 3)
    assert quote(path) not in text and 'href="./renamed.html"' in text
    assert 'href="./rattle-lab.html"' not in text and "Release notes" not in text
    print("Catalogue checks passed.")
