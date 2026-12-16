---
title: "Extract from HTML"
description: "Scrape values out of HTML markup with a CSS or XPath selector."
icon: octicons/cross-reference-24
tags:
    - TransformOperator
    - PythonPlugin
---

# Extract from HTML

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This operator is part of the
    [cmem-plugin-scrape](https://pypi.org/project/cmem-plugin-scrape/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-scrape`

    This documentation is based on plugin version 1.0.0.


Applies a selector to each input value and emits what it matches.

Every input value is read as an HTML document, so this operator is for a path that
carries markup: a description field, a stored page, the body of a response. Each
match becomes an output value, which means one input value can produce several
values, and a value whose selector matches nothing produces none at all rather than
an empty string.

Exactly one input is required; the operator fails when connected to none or to more
than one.

Use **Extract entities from HTML** instead where a whole document is to become
entities. That task takes a YAML spec describing many properties at once, while this
operator extracts a single value within a mapping.

Caveats worth knowing:

- **Nothing is rendered here either.** The operator reads the markup it is given, so
  content a site builds in the browser with JavaScript is absent from it in the same
  way it is absent from a fetched page.
- **The value is read as a whole document.** A fragment is parsed as one anyway, so
  `html`, `head` and `body` elements may be added around it, and a selector written
  against the fragment still matches.
- **Relative links stay relative.** There is no document to take a base URL from
  here, so an extracted `href` is exactly what the markup says.
- **Whitespace is collapsed by default.** Runs of whitespace in the matched text are
  collapsed and the result stripped, which can be turned off. Inner HTML is never
  normalized.


## Parameter

### Selector

Where to look in each input value.

- ID: `selector`
- Datatype: `string`
- Default Value: `None`



### Selector Language

Which language the selector is written in.

- ID: `selector_language`
- Datatype: `string`
- Default Value: `css`



### Content

What to take from each match.

- ID: `content`
- Datatype: `string`
- Default Value: `text`



### Attribute

Which attribute to read, when the content is an attribute. Naming one selects that content without choosing it above.

- ID: `attribute`
- Datatype: `string`
- Default Value: `None`

## Advanced Parameter

### Normalize Whitespace

If enabled, runs of whitespace in an extracted value are collapsed into single spaces and the result is stripped. Markup taken as inner HTML is never normalized.

- ID: `normalize_whitespace`
- Datatype: `boolean`
- Default Value: `true`
