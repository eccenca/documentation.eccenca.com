---
title: "Geocode address"
description: "Look up the coordinates (or other attributes) of addresses and place names with OGC services (BKG OpenSearch Geo and WFS, Berlin WFS) or open geocoders."
icon: octicons/cross-reference-24
tags:
    - TransformOperator
    - PythonPlugin
---

# Geocode address

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This operator is part of the
    [cmem-plugin-geocoding](https://pypi.org/project/cmem-plugin-geocoding/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-geocoding`

    This documentation is based on plugin version 1.1.0.


This transform sends each address to a geocoding service and returns an
attribute of the best result - by default the location as WKT point
`POINT(lon lat)`, ready to be typed as `geo:wktLiteral`. All other outputs carry
the same names for every service: `lat`/`lon` (WGS84) and the address parts of
the GeocodeJSON specification (`street`, `housenumber`, `postcode`, `city`, ...).

## Inputs

With a single input, every input value is an address of its own, written as
free text (e.g. `Karl-Rothe-Straße 10, 04105 Leipzig`). With several inputs,
the values are combined by position into one address - so street, postcode and
city can come from separate paths. When address fields are configured, each
input is sent as the named field of a structured search instead (e.g. inputs
for `street,housenumber,postcode,city`). BKG and Nominatim run a structured
search; the other services search the values as free text.

To get several attributes of the same result (e.g. latitude and longitude), use
this transform once per attribute with identical settings: responses are cached
in memory, so the service is asked only once per address.

## Services

- **BKG** - the geocoding service of the German Federal Agency for Cartography and
  Geodesy, an OGC OpenSearch Geo interface. A free text address is searched as
  written; on request it is read as a query in the syntax of the service instead,
  e.g. `strasse:(Karl-Rothe-Straße) haus:10 ort:Leipzig`.
- **BKG WFS** - the same service through its OGC Web Feature Service 1.1.0
  interface.
- **WFS with address features** - any OGC WFS whose feature type and properties
  are described by the WFS mapping; the **Berlin address register** (open) is a
  ready-made mapping. Such registers are not geocoders: free text is split into
  street, house number, postcode and city first, and matched exactly (case
  insensitive, abbreviated street names like `Str.` included), without a score.
- **INSPIRE Addresses** (OGC WFS 2.0, e.g. North Rhine-Westphalia) - reverse
  geocoding only, so every address yields an error that says so.
- **OGC OpenSearch Geo** - any other service with an OpenSearch description
  document (GeoJSON or Atom responses), searched by free text.
- **Géoplateforme** (IGN, France), **Photon** and **Nominatim** (OpenStreetMap,
  worldwide) - open services with their own, non-OGC APIs.

## Caveats

- **No result yields no value.** An address the service cannot match produces an
  empty result, not an error.
- **A value that cannot be processed does not stop the run.** It yields no value
  and an error in the execution report, e.g. when the service rejects a request.
- **The license is part of the URL.** The default BKG service `gdz_geokodierung`
  allows storing results. `gdz_ortssuche` does not: its results must not end up in
  a dataset or graph, which the output of a transformation usually does.
- **One request per address.** None of the services has a bulk operation; large
  inputs take time and may count against a usage quota. The public Nominatim
  instance allows one request per second and discourages bulk geocoding - run your
  own instance for larger data.
- **Service specific attributes are in the JSON output only**, e.g. the BKG
  quality code `qkz` of a structured search.
- **Cached results can be outdated.** With the persistent cache, results are
  reused across runs until their retention ends, even if the service has changed.
- **Scores differ by service.** BKG and Géoplateforme report a match score;
  Photon and Nominatim do not, so a minimum score keeps all of their results.


## Parameter

### Output

Attribute of a result that is returned as value.

- ID: `output`
- Datatype: `string`
- Default Value: `wkt`



### Address fields

Comma separated address fields, one per input, for a structured search (street, housenumber, street_address, postcode, city, district). Leave empty for free text search.

- ID: `address_fields`
- Datatype: `string`
- Default Value: `None`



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

Restricts the results. BKG OpenSearch: query syntax, e.g. 'bundesland:Sachsen'. WFS: property=value conditions, e.g. 'bundesland=Sachsen'. Géoplateforme, Photon, Nominatim: extra URL parameters, e.g. 'countrycodes=de'.

- ID: `filter_query`
- Datatype: `string`
- Default Value: `None`



### Query syntax

If enabled, a free text address is sent to the BKG OpenSearch service as a query in its own syntax, e.g. 'ort:Leipzig AND strasse:Karl-Rothe-Straße'. Otherwise the characters of that syntax are escaped, so an address like 'Halle (Saale)' or '04205 Leipzig - Miltitz' is searched as written.

- ID: `query_syntax`
- Datatype: `boolean`
- Default Value: `false`



### Minimum score

Results with a lower score are dropped. 0 keeps the service's own filtering.

- ID: `min_score`
- Datatype: `double`
- Default Value: `0.0`



### Maximum results

Number of results returned per input value, best first.

- ID: `max_results`
- Datatype: `Long`
- Default Value: `1`



### Coordinate reference system

EPSG code of the returned coordinates. Latitude and longitude outputs hold northing and easting for projected systems.

- ID: `srs_name`
- Datatype: `string`
- Default Value: `EPSG:4326`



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
