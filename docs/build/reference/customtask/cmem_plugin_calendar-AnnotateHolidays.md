---
title: "Annotate holidays and working days"
description: "Add statutory holidays, holiday periods and working day claims to a calendar, per jurisdiction."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Annotate holidays and working days

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-calendar](https://pypi.org/project/cmem-plugin-calendar/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-calendar`

    This documentation is based on plugin version 0.5.2.


Adds statutory holidays, holiday periods and working day claims to a calendar, from the
offline [holidays](https://pypi.org/project/holidays/) package.

## Input and output

The task reads a calendar on its input port and sends it on again with the annotations
added, so it belongs between **Generate calendar** and the knowledge graph dataset. It
finds the days by their date, which is why it needs neither a span nor a base IRI: both
are read from the calendar flowing through it.

## Where the task sits

Everything this task writes is a claim about a jurisdiction, never about the world: a
holiday holds in a country or in one of its regions, and so does a weekend. **Generate
calendar** therefore states the weekday of a day and nothing about whether it is a
working one, and this task states the rest.

A holiday is attributed to the narrowest jurisdiction granting it. A nationwide holiday
belongs to the country, a regional one to each region granting it, and the regions are
linked to their country, so a dashboard can roll up.

## Caveats

- **Coverage is finite and is reported.** Holidays are legislated, so the package carries
  a first and last year per country - 1991 to 2100 for Germany, but 2008 onwards for
  Spain, and school holidays end well before the public ones do. Years outside that range
  produce no annotation, and the execution report names them. A country that supports
  none of the configured categories, or ships no holiday names in a configured language,
  is reported the same way.
- **School holidays arrive as periods.** The package reports each day of a school
  vacation separately; consecutive days with the same name become one period resource,
  and each day links to it.
- **A holiday is labelled with its date and its jurisdiction.** Every German state has a
  `Sommerferien`, and has one every year, so the name alone would leave dozens of
  resources carrying the same label - and the year is not enough either, since a region
  can have two blocks of the same name in one year. A subdivision keeps the name the
  holiday data has for it, which is in one language of its own.
- **Working days follow from the public holidays only.** A day is a working day in a
  jurisdiction when it is not a weekend there and no public holiday falls on it. Without
  the public category configured, no working day claim is made at all. Countries that
  compensate a holiday with a working weekend are not modelled.
- **Several countries are annotated in one run.** They do not interfere, because every
  claim names its jurisdiction - but weekends differ, and so a Friday can be a weekend in
  one jurisdiction and a working day in another in the same graph.


## Parameter

### Countries

The countries to annotate, as ISO 3166-1 alpha-2 codes, comma separated. Every region of a country is included.

- ID: `jurisdictions`
- Datatype: `string`
- Default Value: `None`



### Categories

The holiday categories to annotate, comma separated. Which categories exist depends on the country.

- ID: `categories`
- Datatype: `string`
- Default Value: `public`



### Languages

The languages to take holiday names in, comma separated. A country that ships no names in one of them is named in the report.

- ID: `languages`
- Datatype: `string`
- Default Value: `en`



### How holidays are described

How much structure a holiday gets in the graph.

- ID: `holiday_modelling`
- Datatype: `string`
- Default Value: `occurrences`

## Advanced Parameter

### Base IRI

The namespace for the jurisdictions and holidays this task creates. Left empty, it is taken from the day IRIs of the incoming calendar.

- ID: `base_iri`
- Datatype: `string`
- Default Value: `None`
