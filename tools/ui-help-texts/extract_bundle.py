#!/usr/bin/env python3
"""Extracts the UI texts of one module from the Explore bundle, side by side in all languages.

The Explore frontend embeds its i18next dictionaries as JSON.parse('...') literals in main.js, one per language
and namespace. A namespace is found by the title it carries, for example "Companion Management".

usage: extract_bundle.py <main.js> <English title> <out.json>
       for example: extract_bundle.py main.js "Companion Management" dist/ui-help-texts/companion-management.bundle.json

The output is a list of {"key", "en", "de", "fr"} with dotted keys, in the order of the English dictionary.
"""
import json
import re
import sys


def js_string(text, start):
    """Reads the single-quoted JavaScript string that starts at text[start] == "'", returns (value, end)."""
    out, i = [], start + 1
    while text[i] != "'":
        if text[i] == "\\":
            nxt = text[i + 1]
            if nxt == "u":
                out.append(chr(int(text[i + 2:i + 6], 16)))
                i += 6
                continue
            if nxt == "x":
                out.append(chr(int(text[i + 2:i + 4], 16)))
                i += 4
                continue
            out.append({"n": "\n", "t": "\t", "r": "\r"}.get(nxt, nxt))
            i += 2
            continue
        out.append(text[i])
        i += 1
    return "".join(out), i + 1


def dictionaries(text):
    """All JSON dictionaries embedded as JSON.parse('...')."""
    for m in re.finditer(r"JSON\.parse\('", text):
        try:
            raw, _ = js_string(text, m.end() - 1)
            data = json.loads(raw)
        except (ValueError, IndexError):
            continue
        if isinstance(data, dict):
            yield data


def flatten(data, prefix=""):
    for key, value in data.items():
        path = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            yield from flatten(value, path)
        else:
            yield path, value


def main():
    bundle, title, out = sys.argv[1:4]
    text = open(bundle, encoding="utf8", errors="replace").read()
    found = [d for d in dictionaries(text) if isinstance(d.get("title"), str)]
    en = next(d for d in found if d["title"] == title)
    keys = set(en)
    # the other languages: dictionaries with (nearly) the same top-level keys
    others = [d for d in found if d is not en and len(keys & set(d)) >= 0.9 * len(keys)]
    langs = {"en": dict(flatten(en))}
    for d in others:
        flat = dict(flatten(d))
        # tell the language apart by a few words of the title
        lang = "de" if re.search(r"Verwaltung|[äöüß]", d["title"]) else "fr" if re.search(r"Gestion|[éèàç]", d["title"]) else "xx"
        langs[lang] = flat
    rows = [{"key": k, **{l: langs[l].get(k) for l in langs}} for k in langs["en"]]
    json.dump(rows, open(out, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print(f"{len(rows)} keys, languages: {', '.join(langs)} -> {out}")


if __name__ == "__main__":
    main()
