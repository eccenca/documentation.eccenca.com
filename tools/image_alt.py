"""Find images without a usable alt text in the Markdown sources.

A screen reader reads the alt text in place of the image, and the PDF carries it
as the figure's alternate description. An image without one is silent; an image
whose alt text is a placeholder ("image") or its file name tells the reader
nothing (.claude/docs-guidelines/repo-conventions.md, "Alt text").

`dec-tool image-alt` lists every such image in the pages that are not generated
and fails, so `task check:images` catches a new one. It checks Markdown images
(`![alt](src)`) and HTML `<img>` elements. An empty alt text is accepted only on
an image marked decorative with `.off-glb` (Markdown) or `class="... icon ..."`
(HTML). Generated pages are left alone: their generators own them.
"""
from __future__ import annotations

import re
from pathlib import Path, PurePosixPath

import click

DOCS_DIR = Path("docs")
# The marker a generated page carries (.claude/docs-guidelines/repo-conventions.md).
GENERATED_MARK = re.compile(r"generated - do not change it manually|auto-generated", re.IGNORECASE)
# Pages generated without a marker: synced from the Graph Insights user guide (same file, same section).
GRAPH_INSIGHTS = DOCS_DIR / "explore-and-author" / "graph-exploration" / "graph-insights"
UNMARKED_GENERATED = ("concepts.md", "tutorial.md", "features/*.md")
# A Markdown image, with an optional title, and the attribute list that may follow it.
IMAGE = re.compile(r'!\[(?P<alt>[^\]]*)\]\((?P<src>[^)\s]+)(?:\s+"[^"]*")?\)(?P<attrs>\{[^}\n]*\})?')
HTML_IMAGE = re.compile(r"<img\b(?P<attrs>[^>]*)>", re.IGNORECASE)
HTML_ATTR = re.compile(r"""\b(?P<name>alt|src|class)\s*=\s*(?P<q>["'])(?P<value>.*?)(?P=q)""", re.IGNORECASE)
FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`\n]*`")
# An alt text that ends like an image file - "PowerBI-Registry-Editor.png" for 22-1-PowerBI-Registry-Editor.png.
FILE_NAME = re.compile(r"\.(?:png|jpe?g|gif|svg|webp|avif|bmp|tiff?)$", re.IGNORECASE)
# Alt texts that say nothing about the image.
PLACEHOLDERS = {"image", "img", "picture", "photo", "screenshot", "figure", "alt", "bild"}


def alt_problem(alt: str | None, src: str, decorative: bool) -> str | None:
    """Why an alt text is not usable, or None when it is."""
    if alt is None:
        return "no alt attribute"
    text = alt.strip()
    if not text:
        return None if decorative else "empty alt text"
    if text.lower() in PLACEHOLDERS:
        return f'placeholder alt text "{text}"'
    name = PurePosixPath(src.split("?")[0].split("#")[0]).name
    stem = PurePosixPath(name).stem
    # A one-word stem can be a fine alt text ("Create" for create.png, the button it shows);
    # only a name that reads as a file name - with its extension, hyphens or underscores - is one.
    if FILE_NAME.search(text) or (
        name and ((text.lower() == name.lower() and "." in name) or (text.lower() == stem.lower() and re.search(r"[-_]", stem)))
    ):
        return f'alt text is the file name "{text}"'
    return None


def is_generated(page: Path, text: str) -> bool:
    """Whether a generator owns the page: it carries the marker, or it is synced from Graph Insights."""
    if GENERATED_MARK.search("\n".join(text.splitlines()[:15])):
        return True
    try:
        relative = page.relative_to(GRAPH_INSIGHTS)
    except ValueError:
        return False
    return any(relative.match(pattern) and len(relative.parts) == len(Path(pattern).parts) for pattern in UNMARKED_GENERATED)


def find_problems(text: str) -> list[tuple[int, str, str]]:
    """(line, source, problem) for every image in a page without a usable alt text."""
    problems = []
    in_fence = False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = INLINE_CODE.sub("", line)
        for match in IMAGE.finditer(line):
            decorative = "off-glb" in (match.group("attrs") or "")
            problem = alt_problem(match.group("alt"), match.group("src"), decorative)
            if problem:
                problems.append((number, match.group("src"), problem))
        for match in HTML_IMAGE.finditer(line):
            attrs = {m.group("name").lower(): m.group("value") for m in HTML_ATTR.finditer(match.group("attrs"))}
            classes = attrs.get("class", "").split()
            decorative = "icon" in classes or "off-glb" in classes
            problem = alt_problem(attrs.get("alt"), attrs.get("src", ""), decorative)
            if problem:
                problems.append((number, attrs.get("src", "<img>"), problem))
    return problems


@click.command(name="image-alt")
@click.argument("paths", nargs=-1, type=click.Path(exists=True, path_type=Path))
def image_alt(paths: tuple[Path, ...]) -> None:
    """List the images without a usable alt text in pages that are not generated."""
    roots = paths or (DOCS_DIR,)
    pages = sorted({page for root in roots for page in ([root] if root.is_file() else root.rglob("*.md"))})
    count = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        if is_generated(page, text):
            continue
        for number, source, problem in find_problems(text):
            count += 1
            print(f"{page}:{number}: {source}: {problem}")
    if count:
        raise click.ClickException(
            f"{count} images without a usable alt text - see .claude/docs-guidelines/repo-conventions.md, \"Alt text\""
        )
    print("every image has an alt text")
