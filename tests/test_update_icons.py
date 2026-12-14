"""Test the eccenca icon updater"""
from pathlib import Path

from tools.update_icons import local_only, parse_icon_names, write_icons

TSX = """import * as icons from "@carbon/react/icons";
import { transform } from "./transformIcon";

const canonicalIcons = {
    "application-explore": icons.Explore,
    "artefact-errorlog": icons.WarningOther, // FIXME: we may check for a better icon

    "artefact-ruleblock": transform(icons.Fragments, 90),
    "item-missing": icons.DoesNotExist,
    undefined: icons.Undefined,
};

const canonicalIconNames: Record<ValidIconName, CarbonIconType> = canonicalIcons;
export type CarbonIconType = IconType;
"""


def carbon(svg: str) -> dict:
    """A Carbon metadata entry with one asset."""
    return {"assets": [{"optimized": {"data": svg}}]}


CARBON = {
    "Explore": carbon("<svg>explore</svg>"),
    "WarningOther": carbon("<svg>warning</svg>"),
    "Fragments": carbon("<svg>fragments</svg>"),
    "Undefined": carbon("<svg>undefined</svg>"),
}


def test_parse_icon_names() -> None:
    """Every icon line is found, with its Carbon id and the transform flag."""
    icons = parse_icon_names(TSX)
    assert icons == {
        "application-explore": {"carbon_id": "Explore", "transformed": False},
        "artefact-errorlog": {"carbon_id": "WarningOther", "transformed": False},
        "artefact-ruleblock": {"carbon_id": "Fragments", "transformed": True},
        "item-missing": {"carbon_id": "DoesNotExist", "transformed": False},
        "undefined": {"carbon_id": "Undefined", "transformed": False},
    }


def test_parse_icon_names_old_format_finds_nothing() -> None:
    """The multi-line format of 2022 is no longer recognized."""
    old = (
        "const canonicalIcons = {\n"
        '    "item-question": {\n'
        "        small: icons.Help16,\n"
        "        large: icons.Help32,\n"
        "    },\n"
        "};\n"
    )
    assert parse_icon_names(old) == {}


def test_parse_icon_names_outside_the_object() -> None:
    """Lines outside the canonicalIcons object are not icons."""
    assert parse_icon_names('    "application-explore": icons.Explore,\n') == {}


def test_write_icons(tmp_path: Path) -> None:
    """Plain icons are written, transformed and unknown ones are reported."""
    (tmp_path / "application-explore.svg").write_text("<svg>old</svg>", encoding="utf-8")
    (tmp_path / "graph-insights.svg").write_text("<svg>by hand</svg>", encoding="utf-8")

    icons = parse_icon_names(TSX)
    result = write_icons(icons, CARBON, tmp_path)

    assert result == {
        "written": ["application-explore", "artefact-errorlog", "undefined"],
        "transformed": ["artefact-ruleblock"],
        "unknown": ["item-missing (DoesNotExist)"],
    }
    assert (tmp_path / "application-explore.svg").read_text(encoding="utf-8") == "<svg>explore</svg>"
    assert not (tmp_path / "artefact-ruleblock.svg").exists()
    # a hand-made icon is neither deleted nor overwritten
    assert (tmp_path / "graph-insights.svg").read_text(encoding="utf-8") == "<svg>by hand</svg>"
    assert local_only(icons, tmp_path) == ["graph-insights"]
