# `task update:explore-configuration` Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give the release manager one command that refreshes the six Explore backend configuration reference pages from a GitLab build artifact, with front matter, the generated marker and the Markdown linter applied.

**Architecture:** A new `dec-tool` subcommand, `tools/update_explore_configuration.py`, split into a pure transform (front matter + marker + body → page text) and a thin `glab api` fetch layer, so the transform is unit-testable without network. A `Taskfile.yml` task wraps it, guards on `glab` being installed and prints `git diff --stat` afterwards. This follows `update:di-reference` and `update:integrations`, not `update:vpat` (which is inline shell because it only copies PDFs and transforms nothing).

**Tech Stack:** Python 3.11, click 8.5, pytest 9.1, rumdl 0.0.194, Task 3, `glab` CLI.

**Spec:** This document. It was produced by a grilling session on ticket CMEM-8168; every decision below was taken explicitly, and the "Decisions already taken" section records them with the reasoning so an executor does not re-open them.

**Plan location note:** The writing-plans default is `docs/superpowers/plans/`. That is wrong in this repository — `docs/` is the published documentation tree, and a file there would be linted by `check:rumdl`, flagged by `check:navigation` as missing from `nav.yml` and crawled by `check:links`. Plans belong in `tasks/`, next to `spec.md`, `backlog.md` and `handoff.md`, which is tracked but outside `DOCS_PATHS`.

## Global Constraints

- All commits must be signed: `git commit -S`. Never pass `--no-gpg-sign`.
- The six target files are **generated**. Never hand-edit them. A finding in them becomes a ticket against the generator.
- `task check:offline` is the gate. `task format:fix` before it.
- `glab` is the only credential path. This repository never reads a GitLab token itself.
- GitLab project: `elds/explore` (API-encoded `elds%2Fexplore`). Artifact directory: `backend/src/webapp/build/configdoc`. CI job: `build_explore`.
- Target directory: `docs/deploy-and-configure/configuration/explore/dataplatform`.
- Canonical marker string, byte for byte: `<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->`
- Python style in `tools/`: module docstring, typed signatures, `click.echo` not `print`, `pathlib.Path` not `os.path`.
- One sentence per line in Markdown this repository publishes. This plan is in `tasks/`, so that rule does not bind it.

---

## Background an executor needs

The six files come from the Gradle task `createApplicationConfigMarkdown` in `backend/src/webapp/build.gradle` of `elds/explore`. It reads six `*_template.yml` files under `backend/src/webapp/src/main/resources/configdoc/` and writes six `*-full.md` into `backend/src/webapp/build/configdoc/`. That is the whole file set; there is no seventh.

GitLab has no API that lists the files in a job artifact. The only options are downloading the whole `artifacts.zip` (388 MB for this job) or fetching known paths individually. We fetch known paths.

Fetching by ref — `projects/:id/jobs/artifacts/:ref/raw/:path?job=build_explore` — looks convenient and is **not usable**: it serves only the latest *fully successful pipeline* for a ref. The `cypress_e2e` jobs in `elds/explore` are flaky, so most release tags have a red pipeline around a green `build_explore`. Verified: `v26.3.0` and `v26.2.0` resolve; `v26.2.4`, `v26.1.5`, `v26.2.3` and `v26.2.2` all return 404 while their `build_explore` job succeeded. Hence an explicit job id.

Artifacts of the most recent job per ref are kept indefinitely; older jobs expire after two weeks.

The 26.3 generator emits the marker as line 1 of each file. The 26.2 and 26.1 generators do not emit it at all. Both must produce the same result here.

### Layout the transform must produce

On-disk `application-virtuoso-full.md` today, which the first run must reproduce:

```text
1|---
2|tags:
3|    - Configuration
4|---
5|
6|<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->
7|
8|
9|## Configuration for connecting to Virtuoso backend
```

The artifact body for the same file starts at what is line 6 above, with the same two blank lines following it. So: existing front matter, one blank line, one canonical marker, then the artifact body with its own leading marker removed.

### Front matter is not uniform

| File | tags |
| --- | --- |
| `application-full.md` | `Configuration` |
| `application-graphdb-full.md` | `Configuration` |
| `application-inmemory-full.md` | `Configuration` |
| `application-virtuoso-full.md` | `Configuration` |
| `application-http-full.md` | `Configuration`, `Docker` |
| `application-oauth-full.md` | `Configuration`, `Security` |

The tool keeps no table of this. It reads the front matter block off the file on disk and re-emits it verbatim, so tagging stays an editorial decision in the docs tree and a future `title:` survives too.

### Known consequence, accepted by the ticket owner

The first run reverts commit `4aa66808a` (CMEM-8558), which hand-added six `####` provider headings to `application-full.md`, and un-backticks `` `<server name>--<tool name>` ``. It then exits non-zero because `rumdl` reports `MD033 Inline HTML found: <server name>` at `application-full.md:321` and cannot fix it. `.rumdl.toml` already allowlists `name`, `connection`, `tool` and `code` for this generated text but not `server`.

The upstream fix is six `__name` keys in `application_template.yml` plus backticks in one description string — the mechanism already works, `openrouter__name: OpenRouter` is what produces `#### OpenRouter` at line 649 of the artifact. Branch `bugfix/remove-shadow-config-CMEM-8527` does **not** contain it. **Filing that ticket is out of scope for this plan.** Do not add a note about it to the Taskfile; the summary says generically that leftover rumdl issues belong in the generator.

### Decisions already taken — do not re-open

| Question | Decision |
| --- | --- |
| How to address the build | Explicit job id; `JOB=` accepts a bare id or any URL containing `/jobs/<id>` |
| Hand edits in the generated files | Overwrite unconditionally; print `git diff --stat` afterwards |
| Where the logic lives | `dec-tool` Python command, not inline shell |
| Authentication | `glab` only, with a `command -v glab` precondition |
| Front matter | Preserved verbatim from the file on disk; default `tags: [Configuration]` plus a warning when the target is missing |
| File list | Hardcoded six, in a `(artifact path, target name)` table |
| Marker | Normalize: strip any leading marker, emit exactly one canonical marker |
| Lint | `rumdl fmt` to a fixed point, then `rumdl check`; remaining issues are listed and the command exits non-zero |
| Provenance | Look up the job and print one line; warn but do not abort on unexpected name or status |
| Fetch failure | All-or-nothing: fetch all six first, write nothing if any fails |
| Scope | Explore only, but structured so a second source is a table entry |
| Docs | `repo-conventions.md` generator table, Taskfile `summary:`, and the `head -5` probe fix as a separate commit |

---

## File Structure

- **Create** `tools/update_explore_configuration.py` — constants, pure transform, `glab` layer, click command. One file: it is ~150 lines and every part is about one job, matching `update_icons.py` and `update_integrations.py`.
- **Modify** `tools/__init__.py` — one import, one `cli.add_command`.
- **Create** `tests/test_update_explore_configuration.py` — transform and parsing only, no network.
- **Modify** `Taskfile.yml` — the new `update:explore-configuration` task, placed after `update:cmem-client-api` so the `update:` block stays alphabetical-ish as it is today.
- **Modify** `.claude/docs-guidelines/repo-conventions.md` — one generator table row; separately, the probe.
- **Modify** `CLAUDE.md` and `.claude/skills/review-documentation-page/SKILL.md` — the probe, separate commit.

---

## Task 1: The pure transform

**Files:**

- Create: `tools/update_explore_configuration.py`
- Test: `tests/test_update_explore_configuration.py`

**Interfaces:**

- Consumes: nothing.
- Produces:
  - `MARKER: str` — the canonical marker line, no trailing newline.
  - `DEFAULT_FRONT_MATTER: str` — `"---\ntags:\n    - Configuration\n---\n"`.
  - `SOURCES: tuple[tuple[str, str], ...]` — `(artifact path, target file name)` pairs.
  - `front_matter_of(text: str) -> str`
  - `strip_marker(body: str) -> str`
  - `render_page(front_matter: str, body: str) -> str`

- [ ] **Step 1: Write the failing tests**

Create `tests/test_update_explore_configuration.py`:

```python
"""Test the Explore backend configuration reference updater"""

from tools.update_explore_configuration import (
    DEFAULT_FRONT_MATTER,
    MARKER,
    front_matter_of,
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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `poetry run pytest tests/test_update_explore_configuration.py -v`

Expected: collection error, `ModuleNotFoundError: No module named 'tools.update_explore_configuration'`.

- [ ] **Step 3: Write the module**

Create `tools/update_explore_configuration.py`:

```python
"""Update the Explore backend configuration reference from a GitLab build"""

import re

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
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `poetry run pytest tests/test_update_explore_configuration.py -v`

Expected: 10 passed.

- [ ] **Step 5: Commit**

```bash
git add tools/update_explore_configuration.py tests/test_update_explore_configuration.py
git commit -S -m "add the transform for the Explore configuration reference, CMEM-8168"
```

---

## Task 2: Job reference parsing

**Files:**

- Modify: `tools/update_explore_configuration.py`
- Test: `tests/test_update_explore_configuration.py`

**Interfaces:**

- Consumes: nothing from Task 1.
- Produces: `parse_job(reference: str) -> str` — returns the numeric job id as a string; raises `click.ClickException` on anything else.

- [ ] **Step 1: Write the failing tests**

Append to `tests/test_update_explore_configuration.py` (and extend the import at the top of the file to include `parse_job`):

```python
import pytest
from click import ClickException

from tools.update_explore_configuration import parse_job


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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `poetry run pytest tests/test_update_explore_configuration.py -k parse_job -v`

Expected: collection error, `ImportError: cannot import name 'parse_job'`.

- [ ] **Step 3: Implement**

Add to `tools/update_explore_configuration.py`, after the imports (add `import click` to the import block):

```python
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
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `poetry run pytest tests/test_update_explore_configuration.py -v`

Expected: 14 passed.

- [ ] **Step 5: Commit**

```bash
git add tools/update_explore_configuration.py tests/test_update_explore_configuration.py
git commit -S -m "accept a job id or a job URL for the configuration update, CMEM-8168"
```

---

## Task 3: The glab layer, the lint step and the command

**Files:**

- Modify: `tools/update_explore_configuration.py`
- Modify: `tools/__init__.py:1-35`

**Interfaces:**

- Consumes: `SOURCES`, `GITLAB_PROJECT`, `EXPECTED_JOB`, `TARGET_DIR`, `front_matter_of`, `render_page`, `parse_job` from Tasks 1 and 2.
- Produces: the click command `update_explore_configuration`, exposed as `dec-tool update-explore-configuration`.

No unit tests here: every function in this task is a `subprocess` call to `glab` or `rumdl`, and mocking either would test the mock. Task 7 verifies it end to end against a real job.

- [ ] **Step 1: Add the glab layer**

Add to `tools/update_explore_configuration.py`. Extend the import block with `import json`, `import subprocess` and `from pathlib import Path`:

```python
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
```

- [ ] **Step 2: Add the lint step**

Append to `tools/update_explore_configuration.py`:

```python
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
```

- [ ] **Step 3: Add the command**

Append to `tools/update_explore_configuration.py`:

```python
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
```

- [ ] **Step 4: Register the command**

In `tools/__init__.py`, add the import in alphabetical position after `update_di_reference`:

```python
from tools.update_explore_configuration import update_explore_configuration
```

and the registration after `cli.add_command(update_di_reference)`:

```python
cli.add_command(update_explore_configuration)
```

- [ ] **Step 5: Verify the command is wired up**

Run: `poetry run dec-tool update-explore-configuration --help`

Expected: the help text above, with `--job` listed as required.

Run: `poetry run dec-tool update-explore-configuration --job release/26.3`

Expected: `Error: Not a GitLab job id or job URL: release/26.3` and exit 1, with nothing written.

- [ ] **Step 6: Run the whole unit suite**

Run: `poetry run task test:unit`

Expected: all tests pass, including the 14 from Tasks 1 and 2.

- [ ] **Step 7: Commit**

```bash
git add tools/update_explore_configuration.py tools/__init__.py
git commit -S -m "fetch the Explore configuration reference from a GitLab build, CMEM-8168"
```

---

## Task 4: The Task entry

**Files:**

- Modify: `Taskfile.yml` — insert after the `update:cmem-client-api` task, before `update:shape-reference`

**Interfaces:**

- Consumes: `dec-tool update-explore-configuration` from Task 3.
- Produces: `task update:explore-configuration JOB=<id or URL>`.

- [ ] **Step 1: Add the task**

Insert into `Taskfile.yml`:

```yaml
  update:explore-configuration:
    desc: re-generate the Explore backend configuration reference (needs glab)
    summary: |
      Copies the configuration reference of the Explore backend out of the
      artifacts of a `build_explore` job on gitlab.eccenca.com into
      docs/deploy-and-configure/configuration/explore/dataplatform/, keeps the
      front matter each page carries, writes the "do not change it manually"
      marker and formats the result with rumdl.

      Name the job by its id or by any of its URLs:

        task update:explore-configuration JOB=337598
        task update:explore-configuration JOB=https://gitlab.eccenca.com/elds/explore/-/jobs/337598/artifacts/browse/

      Find it under the release tag in elds/explore: the tag's pipeline, stage
      `build`, job `build_explore`. The pipeline around it is often red, because
      the end-to-end tests are flaky; that does not matter as long as
      `build_explore` itself is green. This is also why the job is named
      explicitly - GitLab serves artifacts by ref only for a fully green
      pipeline. Artifacts of the newest job of a ref are kept, older ones
      expire after two weeks.

      Needs the GitLab CLI, authenticated against gitlab.eccenca.com:

        brew install glab
        glab auth login --hostname gitlab.eccenca.com

      No GitLab token is read by this repository; glab carries the credentials.

      These pages are generated. A hand edit in them is reverted by the next
      run, by design - the task prints `git diff --stat` so that is visible
      before anything is committed. When rumdl still reports an issue
      afterwards, the task fails: fix it in the configdoc templates of
      elds/explore (backend/src/webapp/src/main/resources/configdoc/), never in
      the Markdown here.
    deps:
      - install
    # A precondition rather than `requires: vars: [JOB]`: that reports the
    # missing variable but cannot say what to put in it.
    preconditions:
      - sh: '[ -n "{{.JOB}}" ]'
        msg: |
          JOB is not set. Name the `build_explore` job whose artifacts to copy,
          by its id or by any of its URLs:

            task update:explore-configuration JOB=337598
            task update:explore-configuration JOB=https://gitlab.eccenca.com/elds/explore/-/jobs/337598

          Any URL carrying /jobs/<id> works, the artifact browser's included.

          Find the job in https://gitlab.eccenca.com/elds/explore under the
          release tag: the tag's pipeline, stage `build`, job `build_explore`.
          A red pipeline around a green `build_explore` is fine.

          Full description: task --summary update:explore-configuration
      - sh: command -v glab
        msg: "glab is not installed - see https://gitlab.com/gitlab-org/cli (e.g. brew install glab)"
    cmds:
      # `defer` so the diff is printed even when the rumdl check fails the task:
      # the files have been written by then and the diff is what explains why.
      - defer: git diff --stat -- {{.TARGET_DIR}}
      - poetry run dec-tool update-explore-configuration --job '{{.JOB}}'
    vars:
      TARGET_DIR: docs/deploy-and-configure/configuration/explore/dataplatform
```

- [ ] **Step 2: Verify the task is listed and guarded**

Run: `task --list | grep explore-configuration`

Expected: one line with the `desc` above.

Run: `task update:explore-configuration`

Expected: the precondition refuses with the `JOB is not set` message above, naming both input forms and where to find the job; nothing is written.

- [ ] **Step 3: Verify the YAML still lints**

Run: `poetry run yamllint .`

Expected: no output, exit 0.

- [ ] **Step 4: Commit**

```bash
git add Taskfile.yml
git commit -S -m "add task update:explore-configuration, CMEM-8168"
```

---

## Task 5: Record the generator in the conventions

**Files:**

- Modify: `.claude/docs-guidelines/repo-conventions.md:27-37` (the "Generators (see `Taskfile.yml`)" table)

**Interfaces:**

- Consumes: the task name from Task 4.
- Produces: nothing code depends on.

- [ ] **Step 1: Add the row**

In the generator table of `.claude/docs-guidelines/repo-conventions.md`, add after the `docs/build/integrations/index.md` row:

```markdown
| `docs/deploy-and-configure/configuration/explore/dataplatform/application-*-full.md` | `task update:explore-configuration JOB=<id>` |
```

- [ ] **Step 2: Verify the file still reads correctly**

Run: `sed -n '27,40p' .claude/docs-guidelines/repo-conventions.md`

Expected: the table with the new row, columns intact.

- [ ] **Step 3: Commit**

```bash
git add .claude/docs-guidelines/repo-conventions.md
git commit -S -m "record the Explore configuration generator in the conventions, CMEM-8168"
```

---

## Task 6: Fix the generated-file probe

Separate concern from CMEM-8168, same branch, own commit. The documented probe `head -5 <file> | grep -i "generated"` finds **2 of the 534** files that carry a marker, because almost every generated file in this repository has it on line 11 or 12, below the front matter and the first heading. The loose word "generated" also matches 44 hand-written pages that merely use the word. A whole-file grep for the two exact marker strings finds 534 of 534 with no false positives.

**Files:**

- Modify: `CLAUDE.md:38-40`
- Modify: `.claude/docs-guidelines/repo-conventions.md:23-25`
- Modify: `.claude/skills/review-documentation-page/SKILL.md:34-36`

- [ ] **Step 1: Confirm the numbers before changing anything**

```bash
cd /Users/seebi/Repositories/documentation.eccenca.com
marked=$(grep -rlE -i "DO NOT CHANGE IT MANUALLY|Auto-Generated\. Do not edit directly" docs --include="*.md" | wc -l)
loose=$(grep -rli "generated" docs --include="*.md" | wc -l)
head5=$(grep -rli "generated" docs --include="*.md" | while read -r f; do head -5 "$f" | grep -qi generated && echo "$f"; done | wc -l)
echo "exact marker: $marked   loose word: $loose   head -5: $head5"
```

Expected: `exact marker: 534   loose word: 578   head -5: 2`.

- [ ] **Step 2: Replace the probe in all three places**

In each of the three files, replace this fenced block:

```bash
head -5 <file> | grep -i "generated"
```

with:

```bash
grep -liE "DO NOT CHANGE IT MANUALLY|Auto-Generated\. Do not edit directly" <file>
```

In `CLAUDE.md`, the sentence above the block reads "They carry a `generated` marker, except the `graph-insights` files synced from upstream (see `repo-conventions.md`). Check before editing anything:" — leave it as it is, it is still accurate.

- [ ] **Step 3: Verify no occurrence is left**

Run: `grep -rn "head -5" --include="*.md" . | grep -v "^./docs/"`

Expected: no output.

- [ ] **Step 4: Verify the new probe behaves**

```bash
grep -liE "DO NOT CHANGE IT MANUALLY|Auto-Generated\. Do not edit directly" \
  docs/deploy-and-configure/configuration/explore/dataplatform/application-full.md
grep -liE "DO NOT CHANGE IT MANUALLY|Auto-Generated\. Do not edit directly" \
  docs/deploy-and-configure/configuration/explore/index.md
```

Expected: the first prints the path, the second prints nothing and exits 1.

- [ ] **Step 5: Commit**

```bash
git add CLAUDE.md .claude/docs-guidelines/repo-conventions.md .claude/skills/review-documentation-page/SKILL.md
git commit -S -m "make the generated-file check find generated files

head -5 matched 2 of the 534 files that carry a marker: almost all of them
carry it on line 11 or 12, below the front matter. Grepping the whole file
for the two exact marker strings finds all 534, and does not match the 44
hand-written pages that merely use the word generated."
```

---

## Task 7: End-to-end verification

**Files:** none committed. This task runs the finished command against a real build and then restores the tree.

**Important:** the run reverts CMEM-8558 and fails on MD033, both expected and both documented above. **Do not commit the regenerated pages.** The release manager decides when to take a new Explore version; this plan only proves the machinery works.

- [ ] **Step 1: Check that a usable job still exists**

```bash
glab api "projects/elds%2Fexplore/jobs/337598" \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['name'], d['status'], d['ref'], d['artifacts_expire_at'])"
```

Expected: `build_explore success master 2026-12-24T…`. If the artifacts have expired, pick a current one: the newest pipeline of the newest `v26.3.*` tag, job `build_explore`.

```bash
glab api "projects/elds%2Fexplore/pipelines?ref=v26.3.0&per_page=1" \
  | python3 -c "import json,sys; print(json.load(sys.stdin)[0]['id'])"
# then, with that pipeline id:
glab api "projects/elds%2Fexplore/pipelines/<id>/jobs?per_page=100" \
  | python3 -c "import json,sys; print([j['id'] for j in json.load(sys.stdin) if j['name']=='build_explore' and j['status']=='success'])"
```

- [ ] **Step 2: Run the task with the URL form**

```bash
task update:explore-configuration \
  JOB=https://gitlab.eccenca.com/elds/explore/-/jobs/337598/artifacts/browse/backend/src/webapp/build/configdoc/
```

Expected, in order:

1. `job 337598 - build_explore, ref master, commit 2238cc78, finished 2026-12-10`
2. six `wrote docs/deploy-and-configure/configuration/explore/dataplatform/…` lines
3. `Error: rumdl still reports issues…` naming `MD033` at `application-full.md:321`
4. the deferred `git diff --stat`, showing `application-full.md` and `application-inmemory-full.md` changed and the other four untouched

The four untouched files are the real proof: the transform reproduces the committed bytes exactly.

- [ ] **Step 3: Confirm the known content delta and nothing else**

```bash
git diff -- docs/deploy-and-configure/configuration/explore/dataplatform/
```

Expected: the six `####` provider headings of CMEM-8558 removed, `` `<server name>--<tool name>` `` un-backticked, and one trailing space inside a YAML fence in `application-inmemory-full.md`. Anything beyond that is a bug in the transform — stop and fix it.

- [ ] **Step 4: Confirm idempotence**

Run the same command a second time, then:

```bash
git stash list >/dev/null; git diff --stat -- docs/deploy-and-configure/configuration/explore/dataplatform/
```

Expected: the same `--stat` as after the first run. A second run must not move a single byte further.

- [ ] **Step 5: Restore the tree**

```bash
git checkout -- docs/deploy-and-configure/configuration/explore/dataplatform/
git status --short
```

Expected: clean, no change under `docs/`.

- [ ] **Step 6: Run the gate**

```bash
task format:fix
task check:offline
task check:links:changed
```

Expected: all green. `check:links:changed` reports "no Markdown file under docs/ changed" if the tree was restored in Step 5 — that is correct, this branch changes no documentation page.

- [ ] **Step 7: Report**

Summarize for the user: the task exists and works, the first real run will revert CMEM-8558 and fail on MD033, and the upstream fix is six `__name` keys plus backticks in `application_template.yml` of `elds/explore`. No ticket was filed for that — it was explicitly left out of scope.

---

## Self-review against the spec

**Acceptance criteria coverage**

| Criterion | Task |
| --- | --- |
| `task update:explore-configuration` exists | 4 |
| fetches the release configdoc and copies it to the correct folder | 3 (fetch), 1 (`SOURCES`, target names), 4 (wiring) |
| adds the needed front matter | 1 (`front_matter_of`, `render_page`, `DEFAULT_FRONT_MATTER`), 3 (reads the target, warns when missing) |
| adds a "do not edit - generated" disclaimer | 1 (`MARKER`, `strip_marker`, `render_page`) |
| runs the Markdown linter on the copied files | 3 (`format_until_stable`, `remaining_issues`) |

**Decisions coverage:** each row of "Decisions already taken" maps to a task — job id and URL (2, 4), overwrite plus `git diff --stat` (4), dec-tool (1–3), glab only (3, 4), front matter from disk (1, 3), hardcoded list (1), marker normalization (1), lint to a fixed point then fail (3), provenance warn-not-block (3), all-or-nothing fetch (3), generalizable table (1), docs (5, 6).

**Type consistency:** `render_page(front_matter: str, body: str) -> str` is called in Task 3 as `render_page(front_matter_of(existing), body)`; `front_matter_of` returns `str`; `parse_job` returns `str` and is passed to `print_provenance(job: str)` and `fetch_sources(job: str)`; `fetch_sources` returns `dict[str, str]` keyed by the second element of `SOURCES`, which is what `target_dir / target_name` consumes; `format_until_stable` and `remaining_issues` both take `list[Path]` and receive `written`. Consistent.

**Not covered, deliberately:** no `--check` mode and no hook into `check:offline` (a drift check would need a job id that CI does not have); `.pages` and `nav.yml` are untouched (the file set does not change); the DataIntegration activity reference is left for a later `SOURCES` entry; the upstream template ticket was taken out of scope by the ticket owner.
