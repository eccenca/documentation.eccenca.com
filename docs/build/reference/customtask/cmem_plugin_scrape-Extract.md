---
title: "Extract entities from HTML"
description: "Scrape HTML documents into entities with CSS or XPath selectors."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Extract entities from HTML

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-scrape](https://pypi.org/project/cmem-plugin-scrape/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-scrape`

    This documentation is based on plugin version 1.0.0.


Reads HTML documents and emits their content as entities: one entity per element
matched by a selector, with each configured property as a path on it.

## What flows through the ports

HTML arrives from one of three places - the code field of this task, entities
carrying it as text, or files on an input port. Reading from the code field, the task
declares no input port and starts the workflow.

Entities leave on the output port, with the paths the extraction spec declares plus
two the task writes itself: the document a match came from and its position within
that document. Because the spec names every property, those paths are known before
the task runs, so a mapping can be built on them without executing the workflow
first. A property whose selector matches nothing stays on the entity as an empty
value rather than disappearing from the schema.

## Where the task sits

Downstream of anything producing HTML - a REST request, a task that lists and
downloads files, or project resources - and upstream of a transformation that maps
the entities into a graph. **Extract from HTML** is the transform operator for the
other case, where markup already sits in a property of entities you have.

This task reaches no network at all: it only reads documents it is given, and it
renders nothing. Markup a site builds in the browser with JavaScript was never in
the document, so it cannot be extracted from it - for that, and for anything behind
a login form or interactive pagination, use the Apify plugin, which drives a real
browser.

## Selectors

`selector` is CSS and `xpath` is XPath, at either level of the spec. Both are
evaluated relative to the matched element - except that an XPath beginning with `/`
or `//` is resolved against the whole document however deep the element sits, which
returns matches from the entire page. That is legal and occasionally intended, so it
is reported as a warning rather than refused.

CSS can never reach `<head>`, because it only matches descendants of the element it
is relative to. Page-level values - the title, a `meta` description, a canonical
link - therefore belong in the `document` block, which is evaluated once against the
document root and repeated on every entity of that document.

## Caveats

- **Whitespace is collapsed by default.** A property yields the text of the matched
  element and all its descendants, with runs of whitespace collapsed and the result
  stripped. Set `normalize: false` to keep the document's own spacing. Inner HTML is
  never normalized, since collapsing whitespace inside markup changes what it means.
- **Relative links are only resolved when a base is known.** With a base URL
  configured, or a `<base href>` in the document, links are made absolute before
  extraction; otherwise an `href` arrives exactly as written. A link that cannot be
  resolved is left alone instead of failing the document.
- **The encoding comes from the document.** Files are read as bytes, so the character
  set is taken from the byte-order mark and from `<meta charset>` as a browser would
  take it. Set the encoding parameter for a document that declares the wrong one; it
  applies to files, since bytes are the only thing an encoding can be applied to.
  HTML that arrives as text - from the code field or from an entity - is read as
  UTF-8, any charset declaration it carries is ignored, and the encoding parameter
  does nothing but write a warning into the report. Text that reached an entity in
  the wrong character set cannot be repaired here: **Crawl web pages** has an
  encoding of its own for that, and its file target mode avoids the question.
- **Entities are emitted while documents are still being read.** A batch is not
  validated up front, so a document failing halfway through a run fails the task
  after the entities of the documents before it have already been handed on.
- **Identity is positional.** An entity's URI is built from the document it came from
  and the position of the match within it, so re-running over an unchanged document
  produces the same URIs - and inserting a row shifts the URIs of everything after
  it.


## Parameter

### Source / Input Mode

Where the HTML documents come from.

- ID: `source_mode`
- Datatype: `string`
- Default Value: `code`



### HTML Source Code (when using the *code* input)

The document itself, used in the 'code' source mode.

- ID: `source_code`
- Datatype: `code-xml`
- Default Value: `<!-- Add your HTML here (and select 'code' as input mode). -->`



### Extraction Spec

What to extract, as a YAML mapping. `selector` picks the element an output entity is made from; leave it out to get one entity per document. `properties` are read from each of those elements, `document` once per document. A property is a CSS selector, or a mapping with `selector` (CSS) or `xpath` (XPath) plus `attribute`, `content` (text, html or attribute), `multiple` and `normalize`. `selector: table.results tr document: title: title description: {selector: 'meta[name=description]', attribute: content} properties: name: td.name url: {selector: a, attribute: href} tags: {selector: .tag, multiple: true}`

- ID: `spec`
- Datatype: `code-yaml`
- Default Value:

``` yaml
properties:
  title: title

```



### Base URL

The address the documents were fetched from. Relative links are made absolute against it before extraction, so an extracted href is usable as an IRI. Left empty, a `<base href>` in the document is still honored.

- ID: `base_url`
- Datatype: `string`
- Default Value: `None`

## Advanced Parameter

### Tolerate Unusable Input

If enabled, a document that cannot be read or parsed is reported and skipped instead of stopping the task. A batch in which every document fails remains an error, since something arrived and none of it could be used.

- ID: `tolerate_unusable_input`
- Datatype: `boolean`
- Default Value: `false`



### Provenance Prefix

Prepended to the two paths this task writes itself - the source document and the match index - so that neither can collide with a property of the same name. A property colliding with the result is rejected.

- ID: `provenance_prefix`
- Datatype: `string`
- Default Value: `_`



### Maximum Document Size (MB)

Documents larger than this are treated as unusable input rather than parsed. The parsed document is held in memory, so this bounds what one page can cost the deployment.

- ID: `max_document_size`
- Datatype: `Long`
- Default Value: `50`



### Encoding

Reads every document in this character set instead of the one it declares. Needed only for a document whose declaration is wrong, and only usable in the 'file' source mode: HTML that arrives as text has already been decoded by whatever produced it.

- ID: `encoding`
- Datatype: `string`
- Default Value: `None`



### Input Schema Type / Class

The type the input port asks for, used in the 'entities' source mode. Change it when the preceding task delivers entities of a different type.

- ID: `input_schema_type`
- Datatype: `string`
- Default Value: `urn:x-eccenca:html-document`



### Input Schema Path / Property

The path the HTML document is read from, used in the 'entities' source mode. Change it when the preceding task carries the document in a differently named path.

- ID: `input_schema_path`
- Datatype: `string`
- Default Value: `html`
