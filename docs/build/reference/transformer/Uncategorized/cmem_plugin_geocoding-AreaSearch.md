---
title: "Find addresses in area"
description: "List the addresses (or other places) inside a polygon or box with OGC services or open geocoders."
icon: octicons/cross-reference-24
tags:
    - TransformOperator
    - PythonPlugin
---

# Find addresses in area

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This operator is part of the
    [cmem-plugin-geocoding](https://pypi.org/project/cmem-plugin-geocoding/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-geocoding`

    This documentation is based on plugin version 1.1.0.


This transform asks a geocoding service for all places inside an area and
returns an attribute of each of them - by default its label, e.g. the full
address.

## Inputs

Every value of the input is an area of its own: a WGS84 WKT `POLYGON` or
`MULTIPOLYGON` (`lon lat`, holes respected) or a box `west,south,east,north`.
The output holds one value per result, so one area becomes many values.

## Services

The services are the same as for **Geocode address**, which describes them,
except Nominatim. BKG (OpenSearch) and Géoplateforme search the area itself;
the WFS types and OGC OpenSearch Geo search the box around it, and only the
results inside the area are kept.

## Caveats

- **At most the maximum number of results per area.** Large areas are cut off,
  not paged - split them up or raise the maximum.
- **Géoplateforme returns at most 50 results per area.**
- **Photon has no area search.** It returns the places nearest to the area's
  center within the circle around the area, so large areas are incomplete.
- **Nominatim cannot search an area**; with it, every area yields an error that
  says so.
- **A value that cannot be processed does not stop the run.** It yields no value
  and an error in the execution report, e.g. when the service rejects a request.
- **Cached results can be outdated.** With the persistent cache, results are
  reused across runs until their retention ends, even if the service has changed.
- **The license is part of the URL.** The default BKG service `gdz_geokodierung`
  allows storing results. `gdz_ortssuche` does not: its results must not end up in
  a dataset or graph, which the output of a transformation usually does.
- **Places are matched by their point.** A street lies inside an area when its
  point does, whatever its extent.


## Parameter

### Output

Attribute of a result that is returned as value.

- ID: `output`
- Datatype: `string`
- Default Value: `label`



### Type

Kind of place to look for. Not applied to OpenSearch Geo services, nor where the type is marked as unsupported by the service.

- ID: `place_type`
- Datatype: `string`
- Default Value: `house`



### Maximum results

Number of results returned per area (at most 1000).

- ID: `max_results`
- Datatype: `Long`
- Default Value: `100`



### API type

Interface of the geocoding service.

- ID: `api`
- Datatype: `string`
- Default Value: `bkg-osgts`



### Service URL

Base URL of the service, or the URL of its OpenSearch description document. Leave empty to use the public instance of the API type, which is also suggested. An access key issued by the provider can be part of the URL.

- ID: `url`
- Datatype: `string`
- Default Value: `None`



### Context



- ID: `context`
- Datatype: `PluginContext`
- Default Value: `None`

## Advanced Parameter

### Filter

Restricts the results. BKG OpenSearch: query syntax, e.g. 'bundesland:Sachsen'. WFS: property=value conditions, e.g. 'bundesland=Sachsen'. Géoplateforme, Photon: extra URL parameters, e.g. 'lang=de'.

- ID: `filter_query`
- Datatype: `string`
- Default Value: `None`



### WFS mapping

Feature type and properties of a WFS, as key=value entries separated by ';': typename and geometry (required), version, and output names mapped to WFS properties, e.g. 'street=str_name; housenumber=hnr; postcode=plz'. Quoted values are constants, e.g. 'city="Berlin"'. Extends or overrides the preset of the WFS API types. Suggestions are read from the service once its URL is set - pick the suggested public instance for the presets.

- ID: `wfs_mapping`
- Datatype: `string`
- Default Value: `None`



### Username

User name for HTTP basic authentication. Leave empty if the service needs none.

- ID: `username`
- Datatype: `string`
- Default Value: `None`



### Password

Password for HTTP basic authentication.

- ID: `password`
- Datatype: `password`
- Default Value: `None`



### Timeout

Timeout of a single request in seconds. Requests answered with 429, 502, 503 or 504 are retried up to three times.

- ID: `timeout`
- Datatype: `double`
- Default Value: `30.0`



### Ignore errors

If enabled, a value that cannot be processed yields no output and a warning in the log instead of an error in the execution report.

- ID: `ignore_errors`
- Datatype: `boolean`
- Default Value: `false`



### Persistent cache

Where results are kept across runs, so repeated requests cost no service call. Not available for services whose license forbids storing results (BKG 'ortssuche').

- ID: `cache_store`
- Datatype: `string`
- Default Value: `none`



### Cache graph

Named graph of the persistent cache. It is shared by every task that uses it, and created on first write.

- ID: `cache_graph`
- Datatype: `scheme:string`
- Default Value: `urn:cmem-plugin-geocoding:cache`



### Cache file

Project file (JSON) of the persistent cache, created on first write. Write it as 'project_id:file' (suggested) - a task reloaded by DataIntegration does not know its project, and the cache is off for a file without one. Holds at most 5000 entries; the whole file is rewritten at most every 5 seconds, so results of the last seconds of a run may not be saved.

- ID: `cache_file`
- Datatype: `string`
- Default Value: `geocoding-cache.json`



### Cache retention (days)

Stored results older than this are fetched again and replaced. 0 keeps them forever.

- ID: `cache_retention_days`
- Datatype: `Long`
- Default Value: `90`



### Cache mode

How the persistent cache is used.

- ID: `cache_mode`
- Datatype: `string`
- Default Value: `read-write`
