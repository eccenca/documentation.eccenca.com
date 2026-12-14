"""Update eccenca icons."""
import json
import re
from pathlib import Path
from shutil import rmtree
from subprocess import check_call
from tempfile import mkdtemp

import click
import requests

PACKAGE_JSON = "https://raw.githubusercontent.com/eccenca/gui-elements/{}/package.json"
ICON_NAMES = "https://raw.githubusercontent.com/eccenca/gui-elements/{}/src/components/Icon/canonicalIconNames.tsx"
TIMEOUT = 60

# One icon per line of canonicalIconNames.tsx, the key quoted or not:
#     "item-question": icons.Help,
#     "artefact-ruleblock": transform(icons.Fragments, 90),
#     undefined: icons.Undefined,
ICON_LINE = re.compile(
    r'^\s+"?(?P<name>[a-z0-9-]+)"?:\s+(?P<transform>transform\()?icons\.(?P<carbon_id>\w+)',
    re.IGNORECASE,
)


def parse_icon_names(source: str) -> dict[str, dict]:
    """Map every eccenca icon name in canonicalIconNames.tsx to its Carbon icon.

    The value holds the Carbon module name (`carbon_id`) and whether the icon is
    drawn through transform() - rotated or flipped - in the gui-elements.
    Only the top level of the `const canonicalIcons = {...};` object is read, so
    nested objects - the format before Carbon v11 - yield no icon.
    """
    body = re.search(r"^const canonicalIcons = \{$(.*?)^\};$", source, re.MULTILINE | re.DOTALL)
    if body is None:
        return {}
    icons = {}
    depth = 0
    for line in body[1].splitlines():
        match = ICON_LINE.search(line) if depth == 0 else None
        depth += line.count("{") - line.count("}")
        if match:
            icons[match["name"].lower()] = {
                "carbon_id": match["carbon_id"],
                "transformed": match["transform"] is not None,
            }
    return icons


def load_carbon_icons(carbon_version: str) -> dict[str, dict]:
    """Install @carbon/icons into a temporary directory and load its metadata."""
    tmpdir = mkdtemp()
    click.echo(f"install directory: {tmpdir}")
    try:
        check_call(
            ["npm", "install", "--ignore-scripts", f"@carbon/icons@{carbon_version}"],
            cwd=tmpdir,
        )
        metadata_json = Path(tmpdir) / "node_modules/@carbon/icons/metadata.json"
        with metadata_json.open(encoding="utf-8") as json_data:
            return {
                icon["moduleInfo"]["global"]: icon
                for icon in json.load(json_data)["icons"]
            }
    finally:
        rmtree(tmpdir)
        click.echo(f"delete directory: {tmpdir}")


def write_icons(
    icons: dict[str, dict], carbon_icons: dict[str, dict], output_dir: Path
) -> dict[str, list[str]]:
    """Write an SVG file per icon which is drawn as a plain Carbon icon.

    No file is deleted: icons which exist only in output_dir - added by hand -
    are kept. Icons drawn through transform() are skipped, since the plain
    Carbon SVG would show them the wrong way round.
    """
    result = {"written": [], "transformed": [], "unknown": []}
    for name, icon in sorted(icons.items()):
        if icon["transformed"]:
            result["transformed"].append(name)
            continue
        carbon_icon = carbon_icons.get(icon["carbon_id"])
        if carbon_icon is None:
            result["unknown"].append(f"{name} ({icon['carbon_id']})")
            continue
        svg = carbon_icon["assets"][0]["optimized"]["data"]
        (output_dir / f"{name}.svg").write_text(svg, encoding="utf-8")
        result["written"].append(name)
    return result


def local_only(icons: dict[str, dict], output_dir: Path) -> list[str]:
    """Names of the SVG files in output_dir which are no gui-elements icon."""
    return sorted(path.stem for path in output_dir.glob("*.svg") if path.stem not in icons)


@click.command()
@click.option(
    "--version",
    default="main",
    help="Which version of the GUI elements should be used?",
    show_default=True,
)
@click.option(
    "--output-dir", "-o",
    type=click.Path(exists=True, dir_okay=True, file_okay=False, path_type=Path),
    default="overrides/.icons/eccenca",
    help="Where to save to SVGs?",
    show_default=True,
)
def update_icons(version, output_dir):
    """Update eccenca icons.

    Writes the icons of the eccenca gui-elements as SVG files, from the Carbon
    icons version the gui-elements depend on. Existing files of the same name
    are overwritten; other files in the output directory are kept.
    """
    click.echo(f"used eccenca gui-elements git spec: {version}")
    click.echo(f"used eccenca icon directory: {output_dir}")

    names_source = requests.get(ICON_NAMES.format(version), timeout=TIMEOUT)
    names_source.raise_for_status()
    icons = parse_icon_names(names_source.text)
    if not icons:
        raise click.ClickException(
            f"No icon found in {ICON_NAMES.format(version)} - has its format changed?"
        )
    click.echo(f"found eccenca icons: {len(icons)}")

    package_json = requests.get(PACKAGE_JSON.format(version), timeout=TIMEOUT)
    package_json.raise_for_status()
    carbon_version = package_json.json()["dependencies"]["@carbon/icons"]
    click.echo(f"used carbon icons version: {carbon_version}")
    carbon_icons = load_carbon_icons(carbon_version)
    click.echo(f"loaded carbon icons: {len(carbon_icons)}")

    result = write_icons(icons, carbon_icons, output_dir)
    click.echo(f"written SVG files: {len(result['written'])}")
    if result["transformed"]:
        click.echo(
            "skipped, rotated or flipped in the gui-elements: "
            + ", ".join(result["transformed"])
        )
    kept = local_only(icons, output_dir)
    if kept:
        click.echo(f"kept, not in the gui-elements: {', '.join(kept)}")
    if result["unknown"]:
        raise click.ClickException(
            "Carbon icon not found for: " + ", ".join(result["unknown"])
        )
