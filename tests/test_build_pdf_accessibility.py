"""Test what the PDF tells assistive technology: PDF/UA, text every font can show, and icons as artifacts (CMEM-8491)"""
import shutil
import subprocess
from collections import Counter
from pathlib import Path

import pytest
from bs4 import BeautifulSoup, Comment

from tools.build_pdf import drop_control_characters

FILTER = Path(__file__).parent.parent / "tools" / "pdf" / "filter.lua"
ICON = '<img src="data:image/svg+xml;base64,PHN2Zy8+" class="icon" alt="">'


def test_control_characters_are_dropped_from_the_text():
    # The cmemc reference carries click's no-rewrap marker, a backspace, which no font can display.
    doc = BeautifulSoup("<pre><code>\x08\n[example.org]\tkey</code></pre><!-- \x08 -->", "html.parser")
    stats = Counter()
    drop_control_characters(doc, stats)
    assert doc.code.string == "\n[example.org]\tkey"
    assert isinstance(doc.contents[-1], Comment)
    assert stats["control characters dropped"] == 2


def typst(html: str) -> str:
    pandoc = shutil.which("pandoc")
    if pandoc is None:
        pytest.skip("pandoc is not installed")
    result = subprocess.run(
        [pandoc, "--from=html", "--to=typst", f"--lua-filter={FILTER}"],
        input=html, capture_output=True, text=True, check=True,
    )
    return result.stdout


def test_an_icon_is_an_artifact():
    assert "#pdf.artifact[#box(image(" in typst(f"<p>{ICON} Build</p>")


def test_an_icon_at_the_start_of_a_link_moves_in_front_of_it():
    out = typst(f'<p><a href="#build">{ICON} Build a knowledge graph</a></p>')
    assert out.index("#pdf.artifact[") < out.index("#link(")
    assert "#link(<build>)[Build a knowledge graph]" in out


def test_an_icon_at_the_end_of_a_link_moves_behind_it():
    out = typst(f'<p><a href="#build">Build {ICON}</a></p>')
    assert "#link(<build>)[Build]" in out
    assert out.index("#link(") < out.index("#pdf.artifact[")


def test_a_link_without_an_icon_stays_as_it_is():
    assert "#link(<build>)[Build a knowledge graph]" in typst('<p><a href="#build">Build a knowledge graph</a></p>')
