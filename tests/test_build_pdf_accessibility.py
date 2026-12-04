"""Test what the PDF tells assistive technology: the window title, and icons as artifacts (CMEM-8491)"""
import shutil
import subprocess
from pathlib import Path

import pytest
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject

from tools.build_pdf import display_document_title

FILTER = Path(__file__).parent.parent / "tools" / "pdf" / "filter.lua"
ICON = '<img src="data:image/svg+xml;base64,PHN2Zy8+" class="icon" alt="">'


def blank_pdf(path: Path, preferences: dict | None = None) -> bytes:
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    writer.add_metadata({"/Title": "The documentation"})
    if preferences is not None:
        writer.create_viewer_preferences()
        for key, value in preferences.items():
            writer.root_object["/ViewerPreferences"][NameObject(key)] = value
    writer.write(path)
    return path.read_bytes()


def test_the_viewer_shows_the_document_title(tmp_path):
    pdf = tmp_path / "book.pdf"
    blank_pdf(pdf)
    display_document_title(pdf)
    assert PdfReader(pdf).trailer["/Root"]["/ViewerPreferences"]["/DisplayDocTitle"] == True  # noqa: E712 - a pypdf BooleanObject, not a bool


def test_the_title_goes_in_as_an_incremental_update(tmp_path):
    pdf = tmp_path / "book.pdf"
    original = blank_pdf(pdf, {"/Direction": NameObject("/L2R")})
    display_document_title(pdf)
    assert pdf.read_bytes().startswith(original)
    preferences = PdfReader(pdf).trailer["/Root"]["/ViewerPreferences"]
    assert preferences["/Direction"] == "/L2R"
    assert preferences["/DisplayDocTitle"] == True  # noqa: E712 - a pypdf BooleanObject, not a bool
    assert not list(tmp_path.glob("*.title.pdf"))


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
