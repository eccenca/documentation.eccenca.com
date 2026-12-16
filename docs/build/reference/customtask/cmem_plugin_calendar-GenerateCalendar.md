---
title: "Generate calendar"
description: "Generate a calendar reference graph of days, weeks, months, quarters, half-years, years and decades."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Generate calendar

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-calendar](https://pypi.org/project/cmem-plugin-calendar/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-calendar`

    This documentation is based on plugin version 0.5.2.


Generates a calendar as a reference graph: one resource per day, week, month, quarter,
half-year, year and decade in a span, linked into a hierarchy and labelled in the
languages you ask for.

## Input and output

The task reads nothing and sends triples on its output port, ready for a knowledge graph
dataset. Connect **Annotate holidays and working days** between the two to add statutory
holidays and working-day claims.

## A span that follows the data

The span can arrive at run time instead of being configured. Leave **From** and **To**
empty and connect a task to this one's **config port** that produces one row with the
columns `span_from` and `span_to` - the names of the two parameters, which is what makes
them override. A **SPARQL Select query** over the graph the calendar is for does it:

```sparql
SELECT (MIN(STR(?period)) AS ?span_from) (MAX(STR(?period)) AS ?span_to)
WHERE { ?report <https://vocab.eccenca.com/bwa/reportingPeriod> ?period . }
```

The calendar then stretches as the data does, and nobody has to remember to widen it in
January. With both parameters empty and no config port, the task fails rather than
falling back to a span of its own: a calendar quietly covering the wrong years is worse
than a run that stops.

## Where the task sits

A calendar reference graph exists so that business data can point at a calendar
*resource* instead of carrying a date literal. Once a date is a resource, shapes can
carry documentation and dashboard configuration for it. Link your own data to the day,
and reach the week, month, quarter and year by following the hierarchy.

Day IRIs are built from the base IRI and the ISO date, so a mapping needs no special
operator: `concat("https://ns.eccenca.com/calendar/day/", <your date>)`.

The vocabulary the triples use, and a catalog of shapes for them, are installed by the
**Install vocabulary and shapes** action rather than generated here. The action installs
them as a Marketplace package, so both graphs are listed there with their origin and can
be removed again from the same place.

## Caveats

- **Two hierarchies, not one.** A day belongs to a month and to an ISO week, and the
  two do not nest: an ISO week can span two months and two years. Weeks therefore reach
  the year through their own ISO week-year link, which for a handful of days in December
  and January names a different year than the month chain does.
- **Each resource links to the next generated level only.** Leaving a level out shortens
  the chain rather than leaving a link pointing at a resource nobody describes.
- **A period at the edge of the span keeps its real bounds.** First day, last day and day
  count describe the period as it is in the world, never as the span clipped it.
- **Links to the preceding and following period stop at the span.** The first and last
  resource of each level have no neighbour link, so no link leaves the graph.
- **The recurring positions are described by the vocabulary, not here.** A day links
  to `calendar:Monday` and a month to `calendar:November`, and the calendar vocabulary -
  installed by the action above - is what says what those are. A graph that has to stand
  on its own can describe them itself; the advanced parameter says so.
- **The vocabulary says what the classes are.** A calendar graph holds resources and
  links; the classes, their tree and the recurring positions are described by the
  calendar vocabulary, which the action above installs. A generated graph is normally
  read as part of an integration graph, and that graph is where an `owl:imports` of the
  vocabulary and a `shui:managedClasses` of `calendar:CalendarResource` and
  `calendar:Jurisdiction` belong - the task cannot write either, since it never learns
  which graph its triples are written to.


## Parameter

### From

The first day of the calendar, given as a day (2026-11-10), a month (2026-11) or a year (2026). A month or a year starts at its first day. Leave it empty when the span arrives on the config port; the task then fails rather than generating a calendar nobody asked for.

- ID: `span_from`
- Datatype: `string`
- Default Value: `None`



### To

The last day of the calendar, given as a day, a month or a year. A month or a year ends at its last day. Leave it empty when the span arrives on the config port.

- ID: `span_to`
- Datatype: `string`
- Default Value: `None`



### Levels

The levels to generate, comma separated: day, week, month, quarter, half-year, year, decade.

- ID: `levels`
- Datatype: `string`
- Default Value: `day,week,month,quarter,half-year,year,decade`



### Base IRI

The namespace the generated resources live in. Their local names are the level and the ISO notation, for example day/2026-11-10.

- ID: `base_iri`
- Datatype: `string`
- Default Value: `https://ns.eccenca.com/calendar/`



### Languages

The languages to label the resources in, comma separated. Weeks, half-years and decades carry their ISO notation in every language, because the Unicode CLDR has no wording for them.

- ID: `languages`
- Datatype: `string`
- Default Value: `en`

## Advanced Parameter

### Numbers of the position

If enabled, every resource carries the numbers of where it sits in the calendar: weekday, day of month, day of year, ISO week, month, quarter, half-year, year and ISO week-year. A dashboard can then group and filter on them without following a link.

- ID: `include_ordinals`
- Datatype: `boolean`
- Default Value: `true`



### First day, last day and length

If enabled, every week, month, quarter, half-year, year and decade carries its first day, its last day and the number of days it covers. A day carries its own date in any case.

- ID: `include_boundaries`
- Datatype: `boolean`
- Default Value: `true`



### Leap year flag

If enabled, a year says whether it has 366 days.

- ID: `include_flags`
- Datatype: `boolean`
- Default Value: `true`



### Links to the period before and after

If enabled, every resource links to the preceding and the following one of its own level, which is what a comparison with the period before follows. The first and last resource of each level have no such link, so none of them leaves the generated span.

- ID: `include_navigation`
- Datatype: `boolean`
- Default Value: `true`



### Links to the recurring position

If enabled, a day links to its weekday and a month, quarter and half-year to the recurring position it is - so that every Monday, or every November, can be grouped, documented and reported on as one resource.

- ID: `include_enumerations`
- Datatype: `boolean`
- Default Value: `true`



### Describe the recurring positions here

If enabled, the weekday, month, quarter and half-year resources are described in this graph as well as linked to: their type, their number and their name in each language. Left off, they are only linked, and the calendar vocabulary describes them - it owns them, and carries their names in more languages than one graph needs. Enable it for a calendar that has to stand on its own, such as one exported to a deployment without the vocabulary installed.

- ID: `describe_recurring_positions`
- Datatype: `boolean`
- Default Value: `false`



### Periods the span does not cover completely

What happens to a week, month, quarter, half-year, year or decade that the span covers only in part.

- ID: `partial_periods`
- Datatype: `string`
- Default Value: `mark`
