"""Test the Explore backend configuration reference updater"""

import pytest
from click import ClickException

from tools.update_explore_configuration import (
    DEFAULT_FRONT_MATTER,
    MARKER,
    front_matter_of,
    parse_job,
    render_page,
    strip_marker,
)

FRONT_MATTER = "---\ntags:\n    - Configuration\n---\n"
FRONT_MATTER_HTTP = "---\ntags:\n    - Configuration\n    - Docker\n---\n"

# what the 26.3 generator writes: the marker is line 1
BODY_26_3 = (
    f"{MARKER}\n"
    "\n"
    "\n"
    "## Configuration for connecting to Virtuoso backend\n"
    "\n"
    "Configuration example:\n"
)

# what the 26.2 generator writes: no marker at all
BODY_26_2 = (
    "\n"
    "## Configuration for connecting to Virtuoso backend\n"
    "\n"
    "Configuration example:\n"
)


def test_front_matter_of_reads_the_block() -> None:
    """The leading front matter block comes back verbatim, newline included."""
    assert front_matter_of(FRONT_MATTER + "\nbody\n") == FRONT_MATTER
    assert front_matter_of(FRONT_MATTER_HTTP + "\nbody\n") == FRONT_MATTER_HTTP


def test_front_matter_of_without_front_matter() -> None:
    """A file that does not start with a block has none."""
    assert front_matter_of("## Heading\n") == ""
    assert front_matter_of("") == ""
    assert front_matter_of("---\ntags:\n") == ""


def test_strip_marker_removes_a_leading_marker() -> None:
    """The generator's own marker line is taken off the body."""
    assert strip_marker(BODY_26_3) == (
        "\n\n## Configuration for connecting to Virtuoso backend\n\nConfiguration example:\n"
    )


def test_strip_marker_keeps_a_body_that_has_none() -> None:
    """A 26.2 body is passed through untouched."""
    assert strip_marker(BODY_26_2) == BODY_26_2


def test_strip_marker_removes_every_leading_marker_variant() -> None:
    """Both marker spellings go, even two of them, even after blank lines."""
    body = (
        "\n"
        "<!-- Auto-Generated. Do not edit directly! -->\n"
        f"{MARKER}\n"
        "\n"
        "## Heading\n"
    )
    assert strip_marker(body) == "\n\n## Heading\n"


def test_strip_marker_keeps_a_marker_below_the_first_content() -> None:
    """Only the preamble is normalized, never the body itself."""
    body = f"## Heading\n\n{MARKER}\n"
    assert strip_marker(body) == body


def test_render_page_reproduces_the_current_layout() -> None:
    """Front matter, blank line, one marker, then the body as the generator wrote it."""
    assert render_page(FRONT_MATTER, BODY_26_3) == (
        "---\n"
        "tags:\n"
        "    - Configuration\n"
        "---\n"
        "\n"
        f"{MARKER}\n"
        "\n"
        "\n"
        "## Configuration for connecting to Virtuoso backend\n"
        "\n"
        "Configuration example:\n"
    )


def test_render_page_adds_the_marker_to_an_older_body() -> None:
    """A 26.2 body, which carries no marker, gets exactly one."""
    assert render_page(FRONT_MATTER, BODY_26_2) == (
        "---\n"
        "tags:\n"
        "    - Configuration\n"
        "---\n"
        "\n"
        f"{MARKER}\n"
        "\n"
        "## Configuration for connecting to Virtuoso backend\n"
        "\n"
        "Configuration example:\n"
    )


def test_render_page_keeps_extra_tags() -> None:
    """The Docker tag of application-http-full.md survives a run."""
    assert render_page(FRONT_MATTER_HTTP, BODY_26_3).startswith(FRONT_MATTER_HTTP)


def test_render_page_falls_back_to_a_default_front_matter() -> None:
    """A target that does not exist yet still gets usable front matter."""
    assert render_page("", BODY_26_3).startswith(DEFAULT_FRONT_MATTER)


def test_render_page_is_idempotent() -> None:
    """Running the task twice on the same artifact changes nothing."""
    first = render_page(FRONT_MATTER, BODY_26_3)
    second = render_page(front_matter_of(first), BODY_26_3)
    assert second == first


def test_parse_job_accepts_a_bare_id() -> None:
    """The plain job id passes through."""
    assert parse_job("337598") == "337598"
    assert parse_job("  337598\n") == "337598"


def test_parse_job_accepts_an_artifact_browse_url() -> None:
    """The URL pasted out of the GitLab artifact browser works too."""
    url = (
        "https://gitlab.eccenca.com/elds/explore/-/jobs/337598"
        "/artifacts/browse/backend/src/webapp/build/configdoc/"
    )
    assert parse_job(url) == "337598"


def test_parse_job_accepts_a_plain_job_url() -> None:
    """So does the job page itself."""
    assert parse_job("https://gitlab.eccenca.com/elds/explore/-/jobs/337598") == "337598"


def test_parse_job_rejects_anything_else() -> None:
    """A branch name or a typo is an error, not a request GitLab will 404 on."""
    with pytest.raises(ClickException) as error:
        parse_job("release/26.3")
    assert "337598" in str(error.value)
