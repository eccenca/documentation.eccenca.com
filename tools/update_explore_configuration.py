"""Update the Explore backend configuration reference from a GitLab build"""

import json
import re
import subprocess
from pathlib import Path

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


def glab_api(path: str) -> str:
    """The body of a GitLab API GET, made through the authenticated glab CLI.

    glab carries the credentials; this repository never reads a token itself.
    """
    result = subprocess.run(
        ["glab", "api", path],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise click.ClickException(f"glab api {path} failed: {result.stderr.strip()}")
    return result.stdout


def print_provenance(job: str) -> None:
    """Name the build the pages come from, and flag a job that looks wrong.

    A warning only: pointing the task at a feature branch or at a renamed CI job
    is unusual but legitimate. A job id that does not resolve at all raises here,
    before anything is written.
    """
    info = json.loads(glab_api(f"projects/{GITLAB_PROJECT}/jobs/{job}"))
    name = info.get("name")
    status = info.get("status")
    click.echo(
        f"job {job} - {name}, ref {info.get('ref')}, "
        f"commit {info.get('commit', {}).get('short_id', '?')}, "
        f"finished {(info.get('finished_at') or '?')[:10]}"
    )
    if name != EXPECTED_JOB:
        click.echo(f"  warning: expected job {EXPECTED_JOB}, this one is {name}", err=True)
    if status != "success":
        click.echo(f"  warning: job status is {status}, not success", err=True)


def fetch_sources(job: str) -> dict[str, str]:
    """The artifact body of every source file, keyed by target file name.

    All of them or none: a half-updated reference, three files from the new
    release and three from the old, would be invisible in the git diff.
    """
    bodies: dict[str, str] = {}
    failures: list[str] = []
    for artifact_path, target_name in SOURCES:
        try:
            bodies[target_name] = glab_api(
                f"projects/{GITLAB_PROJECT}/jobs/{job}/artifacts/{artifact_path}"
            )
        except click.ClickException as error:
            failures.append(f"{artifact_path}: {error.message}")
    if failures:
        raise click.ClickException(
            f"Nothing was written. These artifacts of job {job} could not be fetched:\n  "
            + "\n  ".join(failures)
        )
    return bodies


RUMDL = ["rumdl", "--config", ".rumdl.toml"]


def format_until_stable(paths: list[Path], limit: int = 5) -> None:
    """Run `rumdl fmt` until it stops changing the files.

    One pass is not enough: MD047 (file must end with a newline) is only
    reported after the other fixes have been written, and needs a second pass.
    """
    for _ in range(limit):
        before = [path.read_bytes() for path in paths]
        subprocess.run([*RUMDL, "fmt", *(str(path) for path in paths)], check=False)
        if [path.read_bytes() for path in paths] == before:
            return
    raise click.ClickException(f"rumdl fmt did not settle after {limit} passes")


def remaining_issues(paths: list[Path]) -> str:
    """What `rumdl check` still reports, empty when the files are clean."""
    result = subprocess.run(
        [*RUMDL, "check", *(str(path) for path in paths)],
        capture_output=True,
        text=True,
        check=False,
    )
    return "" if result.returncode == 0 else result.stdout.strip()


@click.command()
@click.option(
    "--job",
    required=True,
    help="Job id or job URL of the build_explore job to copy the artifacts from.",
)
@click.option(
    "--target-dir",
    type=click.Path(exists=True, dir_okay=True, file_okay=False, path_type=Path),
    default=TARGET_DIR,
    show_default=True,
    help="Where to write the reference pages.",
)
def update_explore_configuration(job: str, target_dir: Path) -> None:
    """Update the Explore backend configuration reference from a GitLab build.

    Copies the configuration reference pages out of the artifacts of a
    build_explore job of elds/explore, keeps the front matter each page carries
    today, writes one generated marker and formats the result with rumdl.

    These pages are generated: a hand edit in them is reverted here, by design.
    An issue rumdl still reports afterwards belongs in the configdoc templates
    of elds/explore, not in the Markdown of this repository.
    """
    job_id = parse_job(job)
    print_provenance(job_id)
    bodies = fetch_sources(job_id)

    written: list[Path] = []
    for target_name, body in bodies.items():
        target = target_dir / target_name
        existing = target.read_text(encoding="utf-8") if target.exists() else ""
        if not front_matter_of(existing):
            click.echo(
                f"  warning: {target} has no front matter, writing the default", err=True
            )
        target.write_text(render_page(front_matter_of(existing), body), encoding="utf-8")
        written.append(target)
        click.echo(f"wrote {target}")

    format_until_stable(written)
    issues = remaining_issues(written)
    if issues:
        raise click.ClickException(
            "rumdl still reports issues. They belong in the configdoc templates of\n"
            "elds/explore (backend/src/webapp/src/main/resources/configdoc/),\n"
            "not in the Markdown here:\n\n" + issues
        )
