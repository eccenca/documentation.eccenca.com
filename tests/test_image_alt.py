"""Test the alt text check of the Markdown sources (.claude/docs-guidelines/repo-conventions.md, "Alt text")"""
from pathlib import Path

import pytest

from tools.image_alt import find_problems, is_generated


@pytest.mark.parametrize(
    "markdown, problem",
    [
        ('![](dialog.png){ class="bordered" }', "empty alt text"),
        ("![ ](dialog.png)", "empty alt text"),
        ("![image](dialog.png)", 'placeholder alt text "image"'),
        ("![Screenshot](dialog.png)", 'placeholder alt text "Screenshot"'),
        ("![dialog.png](dialog.png)", 'alt text is the file name "dialog.png"'),
        ("![create-dataset](./img/create-dataset.png)", 'alt text is the file name "create-dataset"'),
        ("![Registry-Editor.png](22-1-Registry-Editor.png)", 'alt text is the file name "Registry-Editor.png"'),
        ('<img src="a.svg" alt="diagram.SVG">', 'alt text is the file name "diagram.SVG"'),
        ('<img src="dialog.png" width="20%"/>', "no alt attribute"),
        ('<img src="dialog.png" alt="">', "empty alt text"),
        ('<img alt="image" src="dialog.png">', 'placeholder alt text "image"'),
    ],
)
def test_an_image_without_a_usable_alt_text_is_listed(markdown, problem):
    assert [p for _, _, p in find_problems(markdown)] == [problem]


@pytest.mark.parametrize(
    "markdown",
    [
        '![Create new JSON dataset dialog](dialog.png){ class="bordered" width="50%" }',
        '![Schema of a statement annotation](schema.png "Schema")',
        '<img src="dialog.png" alt="Get Data dialog" width="20%"/>',
        "![](arrow.svg){ .off-glb }",  # decorative, opted out of the lightbox
        '<img src="arrow.svg" class="icon" alt="">',
        "`![](not-an-image.png)` in inline code",
        "Some text without any image.",
        '![Create](create.png){ class="bordered" }',  # a one-word stem naming the button it shows
        "![Jep](https://img.shields.io/github/stars/ninia/jep?style=plastic)",  # a badge URL without a file name
    ],
)
def test_an_image_with_a_usable_or_decorative_alt_text_passes(markdown):
    assert find_problems(markdown) == []


def test_images_in_code_fences_are_ignored():
    text = "```markdown\n![](example.png)\n```\n\n    ```\n    ![image](indented.png)\n    ```\n"
    assert find_problems(text) == []


def test_the_line_and_source_are_reported():
    text = "# Title\n\nIntro.\n\n![Good alt](a.png)\n![](b.png)\n"
    assert find_problems(text) == [(6, "b.png", "empty alt text")]


@pytest.mark.parametrize(
    "page, generated",
    [
        ("docs/explore-and-author/graph-exploration/graph-insights/concepts.md", True),
        ("docs/explore-and-author/graph-exploration/graph-insights/features/canvas-ui.md", True),
        ("docs/explore-and-author/graph-exploration/graph-insights/index.md", False),
        ("docs/explore-and-author/graph-exploration/graph-insights/navigating-to-cmem.md", False),
        ("docs/build/snowflake-tutorial/index.md", False),
    ],
)
def test_graph_insights_pages_synced_from_upstream_count_as_generated(page, generated):
    assert is_generated(Path(page), "# Title\n") is generated


def test_a_page_with_the_marker_counts_as_generated():
    assert is_generated(Path("docs/x/index.md"), "<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->\n")
