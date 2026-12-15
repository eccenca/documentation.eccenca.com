"""Update the Explore backend configuration reference from a GitLab build"""

import re

import click

GITLAB_PROJECT = "elds%2Fexplore"
ARTIFACT_DIR = "backend/src/webapp/build/configdoc"
EXPECTED_JOB = "build_explore"
TARGET_DIR = "docs/deploy-and-configure/configuration/explore/dataplatform"

MARKER = "<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->"

# Both marker spellings used in this repository, so a run normalizes either one.
MARKER_PATTERN = re.compile(
    r"^\s*<!--\s*(?:this file was generated|auto-generated).*?-->\s*$",
    re.IGNORECASE,
)

DEFAULT_FRONT_MATTER = "---\ntags:\n    - Configuration\n---\n"

# The files `createApplicationConfigMarkdown` in backend/src/webapp/build.gradle
# of elds/explore produces, one per *_template.yml it reads. GitLab offers no way
# to list an artifact directory, so the set is spelled out here. Another source -
# the DataIntegration activity reference, say - is an entry in this table.
SOURCES = (
    (f"{ARTIFACT_DIR}/application-full.md", "application-full.md"),
    (f"{ARTIFACT_DIR}/application-oauth-full.md", "application-oauth-full.md"),
    (f"{ARTIFACT_DIR}/application-inmemory-full.md", "application-inmemory-full.md"),
    (f"{ARTIFACT_DIR}/application-graphdb-full.md", "application-graphdb-full.md"),
    (f"{ARTIFACT_DIR}/application-virtuoso-full.md", "application-virtuoso-full.md"),
    (f"{ARTIFACT_DIR}/application-http-full.md", "application-http-full.md"),
)


JOB_IN_URL = re.compile(r"/jobs/(\d+)")


def parse_job(reference: str) -> str:
    """The numeric job id, from a bare id or from any GitLab job URL."""
    reference = reference.strip()
    if reference.isdigit():
        return reference
    found = JOB_IN_URL.search(reference)
    if not found:
        raise click.ClickException(
            f"Not a GitLab job id or job URL: {reference}\n"
            "Expected 337598, or a URL such as "
            "https://gitlab.eccenca.com/elds/explore/-/jobs/337598/artifacts/browse/"
        )
    return found.group(1)


def front_matter_of(text: str) -> str:
    """The leading YAML front matter block of a Markdown file, trailing newline included.

    Empty when the text does not open with one.
    """
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---\n", 3)
    if end == -1:
        return ""
    return text[: end + len("\n---\n")]


def strip_marker(body: str) -> str:
    """The body without the generated marker lines in front of its first content.

    The 26.3 generator writes a marker as line 1, older ones write none. Taking
    whatever is there off here lets render_page put exactly one back.
    """
    lines = body.split("\n")
    index = 0
    while index < len(lines):
        if MARKER_PATTERN.match(lines[index]):
            del lines[index]
            continue
        if lines[index].strip():
            break
        index += 1
    return "\n".join(lines)


def render_page(front_matter: str, body: str) -> str:
    """One reference page: the front matter it already had, one marker, the fetched body."""
    return f"{front_matter or DEFAULT_FRONT_MATTER}\n{MARKER}\n{strip_marker(body)}"
