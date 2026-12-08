#!/usr/bin/env python3
"""Joins the dictionary of a module (extract_bundle.py) with the crawl of its UI and runs the mechanical checks.

usage: analyze.py <bundle.json> <crawl.json> <out.md>

The mechanical checks find candidates, they do not decide: every finding is read and judged before it goes
into the report. Wording, correctness against the product and terminology need a person (or a careful read).
"""
import collections
import json
import re
import sys

TERMS = {
    # family: variants that should not appear side by side without a reason
    "application view": [r"\bapplication views?\b", r"\bworkspaces?\b", r"\bviews?\b(?! system message)"],
    "catalog": [r"\bcatalogs?\b", r"\bcatalogues?\b"],
    "named model": [r"\bnamed models?\b", r"(?<!named )\bmodels?\b"],
    "handoff": [r"\bhandoffs?\b", r"\bhand-offs?\b", r"\bhandovers?\b", r"\bhand (?:it |the conversation )?over\b"],
    "task agent": [r"\btask agents?\b", r"\bsub-?agents?\b", r"\bworkers?\b"],
    "tool filter": [r"\bfilter entr(?:y|ies)\b", r"\btool patterns?\b", r"\bpatterns?\b"],
    "Companion": [r"\bCompanion\b", r"\bcompanion\b"],
    "identifier": [r"\bidentifiers?\b", r"\bIds?\b", r"\bIDs?\b"],
}
BRITISH = r"\b\w+(?:ise|ised|ising|isation)\b|\bcolour|\bbehaviour|\bcatalogue|\blabelled|\bcancelled|\bfulfils?\b|\bfulfilment"


def template_regex(text):
    parts = re.split(r"\{\{[^}]+\}\}", text)
    return re.compile("^" + ".+?".join(re.escape(p) for p in parts) + "$", re.S)


def main():
    bundle = json.load(open(sys.argv[1], encoding="utf8"))
    crawl = json.load(open(sys.argv[2], encoding="utf8"))
    out = open(sys.argv[3], "w", encoding="utf8")
    w = lambda s="": out.write(s + "\n")

    # where each dictionary text was seen
    seen = collections.defaultdict(set)
    regexes = [(row["key"], template_regex(row["en"])) for row in bundle if isinstance(row["en"], str) and row["en"].strip()]
    unmatched = []
    for rec in crawl:
        hits = [k for k, rx in regexes if rx.match(rec["text"])]
        for k in hits:
            seen[k].add(rec["place"])
        if not hits:
            unmatched.append(rec)

    w("# Mechanical checks")
    w()
    w(f"Dictionary keys: {len(bundle)}, texts seen in the crawl: {len(crawl)}, keys seen: {len(seen)}.")
    w()

    w("## Missing or untranslated texts")
    w()
    for row in bundle:
        en = row["en"] if isinstance(row["en"], str) else ""
        for lang in ("de", "fr"):
            v = row.get(lang)
            if not v:
                w(f"- `{row['key']}` has no {lang} text (en: {en!r})")
            elif v == en and len(en.split()) > 1:
                w(f"- `{row['key']}` {lang} is identical to en: {en!r}")
    w()

    w("## Help texts: sentence form")
    w()
    helps = [r for r in bundle if re.search(r"help|hint|tooltip|description|empty|info|explanation", r["key"], re.I) and isinstance(r["en"], str)]
    with_period = [r for r in helps if r["en"].rstrip().endswith((".", "!", "?"))]
    without = [r for r in helps if not r["en"].rstrip().endswith((".", "!", "?", ":"))]
    w(f"{len(with_period)} help texts end with a period, {len(without)} do not:")
    w()
    for r in without:
        w(f"- `{r['key']}`: {r['en']!r}")
    w()

    w("## Address and product name")
    w()
    for row in bundle:
        en = row["en"] if isinstance(row["en"], str) else ""
        if re.search(r"\byou(r|rs)?\b", en, re.I):
            w(f"- you: `{row['key']}`: {en!r}")
        if re.search(r"\bCMEM\b", en):
            w(f"- CMEM: `{row['key']}`: {en!r}")
        if re.search(BRITISH, en, re.I):
            w(f"- British spelling?: `{row['key']}`: {en!r}")
    w()

    w("## Placeholders seen")
    w()
    ph = collections.defaultdict(set)
    for rec in crawl:
        if rec["kind"] == "placeholder":
            ph[rec["text"]].add(rec["place"])
    for text, places in sorted(ph.items()):
        w(f"- {text!r}: {', '.join(sorted(places))}")
    w()

    w("## Term variants in the English texts")
    w()
    for family, variants in TERMS.items():
        counts = []
        for v in variants:
            keys = [r["key"] for r in bundle if isinstance(r["en"], str) and re.search(v, r["en"])]
            counts.append((v, len(keys), keys[:6]))
        if sum(1 for _, n, _ in counts if n) > 1:
            w(f"- **{family}**: " + "; ".join(f"`{v}` {n}x (e.g. {', '.join(k)})" for v, n, k in counts if n))
    w()

    w("## Icon buttons without a name, and names used twice in one place")
    w()
    for rec in crawl:
        if rec["kind"] == "icon button without name":
            w(f"- {rec['place']}: {rec['text'][:100]}")
    names = collections.Counter((r["place"], r["text"]) for r in crawl if r["kind"] == "icon button name")
    for (place, text), n in sorted(names.items()):
        if n > 1:
            w(f"- {place}: {n} icon buttons named {text!r}")
    w()

    w("## Texts on screen that are not in the dictionary of the module")
    w()
    w("Hard-coded texts, texts of other namespaces (shared components), or data (names of agents, tools).")
    w()
    skip = {"text", "button"}  # mostly data: agent names, tool names, catalog entries
    for rec in unmatched:
        if rec["kind"] not in skip:
            w(f"- {rec['place']} ({rec['kind']}): {rec['text'][:160]!r}")
    w()

    w("## Dictionary texts not seen in the crawl")
    w()
    w("Shown only in states the crawl does not reach (errors, other agent kinds, running conversations), or unused.")
    w()
    for row in bundle:
        if row["key"] not in seen and isinstance(row["en"], str):
            w(f"- `{row['key']}`: {row['en'][:120]!r}")
    print(f"report -> {sys.argv[3]}")


if __name__ == "__main__":
    main()
