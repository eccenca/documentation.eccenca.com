# UI help texts

Scripts that collect the help texts of a module of the product UI and run the mechanical checks on them, for the
review of help texts, tooltips, placeholders and messages (CMEM-8484).
The pilot covers Companion Management.

The scripts change nothing in the product: dialogs are opened and cancelled, nothing is saved.
Run them against a test deployment, never against a customer deployment.
The results go to `dist/ui-help-texts/`, which is not committed.

## Steps

1. Download the Explore bundle, `<base URI>/main.js`, to a scratch folder.
    It holds the i18next dictionaries of all modules in all languages.

2. Extract the dictionary of the module, side by side in en, de and fr:

    ```bash
    python3 tools/ui-help-texts/extract_bundle.py <main.js> "Companion Management" \
      dist/ui-help-texts/companion-management.bundle.json
    ```

    The module is found by the `title` of its English dictionary.

3. Walk through the module and record the visible texts with their place:

    ```bash
    node tools/ui-help-texts/crawl-companion-management.js dist/ui-help-texts/companion-management.crawl.json
    ```

    It uses the browser helpers and the connection of `tools/recordings` (`CMEM_BASE_URI`, `OAUTH_*`), see its
    README.
    It records placeholders, button names, labels, help texts, hints and the tooltips it finds by hovering.

4. Join both and run the mechanical checks:

    ```bash
    python3 tools/ui-help-texts/analyze.py dist/ui-help-texts/companion-management.bundle.json \
      dist/ui-help-texts/companion-management.crawl.json dist/ui-help-texts/companion-management.checks.md
    ```

    The checks report missing translations, sentence form, address, product name and spelling, placeholders, term
    variants, buttons without a name, texts on screen that are not in the dictionary, and dictionary texts the walk
    did not reach.

The checks find candidates, they do not decide.
Each candidate is read and judged before it goes into the findings report, and whether a text matches the
behavior of the product is checked in the product.

## Another module

`extract_bundle.py` and `analyze.py` work for any module of the Explore bundle.
The walk is specific to a module: copy `crawl-companion-management.js` and replace the states it visits.
Build has its own bundle, `/dataintegration/core/assets/new-workspace/assets/js/`.
