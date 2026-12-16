---
title: "Import GPS and geo data"
description: "Imports GPX, KML, KMZ, GeoJSON and GML files as GeoSPARQL RDF."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Import GPS and geo data

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-gps](https://pypi.org/project/cmem-plugin-gps/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-gps`

    This documentation is based on plugin version 0.5.0.


Reads GPS and geo files and turns them into RDF with GeoSPARQL geometries. The supported
formats are GPX, KML, KMZ, GeoJSON and GML. Each file becomes a `geo:FeatureCollection`
whose features carry their geometry as WKT in `geo:asWKT`. GPX tracks and routes, and KML
`gx:Track` elements, get their own resources with a length and a point count, and with
start and end time where their points have times, which route points rarely do. The
vocabulary is described in `vocab/gps.ttl` of the plugin repository, it is not installed
by the plugin.

## Input and output

The task takes files on its input port, for example from the **Get project files** task,
and sends RDF quads on its output port, ready to be written to a knowledge graph dataset.
The format is detected from the file extension, and from the content for `.json`, `.xml`
and files without an extension. A file that cannot be recognized fails the task with its
name in the message. For an entry of an archive the name of the entry counts, and messages
and `gps:sourceFile` show it as `archive.zip!entry.gpx`.

The URIs of the created resources are stable. They are built from the base URI, a hash of
project, file path and archive entry, and the position in the document, so the same file
gives the same resources again, and files of the same name in two projects stay apart.

## Caveats

- **Re-importing does not replace anything.** The task only writes. Put **Clear dataset**
  in front of the dataset before a re-import, otherwise old and new triples mix under the
  same URIs.
- **A failed run leaves partial results.** The quads of the files read before the error
  stay in the dataset, and so can quads of the broken file itself, since a file is written
  while it is read. The run fails with the name of the broken file. Fix the file and run the
  workflow again after **Clear dataset**.
- **Skipped content is counted.** Coordinates that are not numbers or lie outside of the
  WGS84 range, unknown elements, unreadable time values and links that are no absolute IRI
  are skipped. A height that is not a number is dropped and its position stays. The
  execution report lists what was skipped and how often, and ends with the number of files
  and quads.
- **The size of a KMZ entry is limited.** An entry that unpacks to more than 256 MiB, or
  beyond 1 MiB to more than 200 times its compressed size, fails the task.
- **Time values can have several datatypes.** KML allows dates and partial dates, so
  `gps:time` holds `xsd:dateTime`, `xsd:date`, `xsd:gYearMonth` or `xsd:gYear` values.
- **Lengths are approximate.** `geo:hasMetricLength` is computed with the haversine
  formula on a sphere and ignores the height. It can differ from `geof:distance` of the
  store by about 0.3%.
- **Other coordinate systems are not converted.** WGS84 is written as longitude and latitude
  without a CRS prefix. For other systems the WKT carries the CRS as a prefix, and `wgs:lat`,
  `wgs:long` and the length are left out. The values follow the axis order of that prefix: a
  GML URN or `def/crs` name is taken as written, while GeoJSON and legacy GML names such as
  `EPSG:4258` are x,y and are turned around when the EPSG definition has the north axis first.
- **Codes newer than the built-in list need a URN.** The axis order comes from a list made
  from version 12.029 of the EPSG dataset. A north-first code that is missing from it cannot
  be recognized from a legacy name or in GeoJSON. Its values stay x,y and so contradict the
  prefix. In GML, use a URN or `def/crs` name for such data.
- **Undeclared 3D data in GML is misread.** A `gml:posList` is a flat list of values. Their
  grouping comes from `srsDimension`, `dimension` or `count`, and EPSG:4979 and EPSG:4937
  default to three values. Any other list without such a declaration is read as 2D, so 3D
  data whose values happen to divide by two ends up with heights among the coordinates.

## Showing tracks on a map

The map service shows `POINT`, `LINESTRING` and `POLYGON` geometries without holes and
ignores the height. It needs the CRS84 prefix for longitude/latitude values, separates
its inputs with `|`, and its request URL is limited to roughly 128 to 256 KB. A long line
would exceed that, so a feature whose WGS84 lines have more points than the display limit
gets a second, simplified line for each of them in `gps:hasSimplifiedGeometry`, on the track
segment, the route or the feature itself. The original geometry stays untouched. Polygons
are not simplified, so a very large polygon cannot be shown. The limit is per feature, a map
over several long tracks can still be too large for the service.

The query below is meant as the value query of a property shape in the knowledge graph
explorer, and needs the Map Service package to be installed. For the resource it is shown
for, a track, route or other feature, it collects the geometries of the resource and of its
segments, uses the simplified lines where there are any, replaces `|` in the label, falls
back to a fixed text for a resource without a label, and embeds the map service. Replace the
graph IRI with your own. It covers WGS84 data. Geometries in
other coordinate systems keep their own CRS prefix, so the query would put the CRS84 prefix in
front of it.

```sparql
PREFIX geo:    <http://www.opengis.net/ont/geosparql#>
PREFIX gps:    <https://vocab.eccenca.com/gps/>
PREFIX rdfs:   <http://www.w3.org/2000/01/rdf-schema#>
PREFIX sf:     <http://www.opengis.net/ont/sf#>
PREFIX sysont: <http://ns.ontowiki.net/SysOnt/>

SELECT (?editor AS ?resource)
FROM <https://example.org/my-graph>
WHERE {
  {
    SELECT (GROUP_CONCAT(?feature; separator="|") AS ?features)
    WHERE {
      <{{shuiResource}}> gps:hasSegment? ?part .
      OPTIONAL { <{{shuiResource}}> rdfs:label ?label }
      {
        ?part gps:hasSimplifiedGeometry ?shown
      } UNION {
        ?part geo:hasGeometry ?shown
        FILTER NOT EXISTS { ?part gps:hasSimplifiedGeometry ?any . ?shown a sf:LineString }
      }
      ?shown geo:asWKT ?wkt .
      BIND(CONCAT(
        "<http://www.opengis.net/def/crs/OGC/1.3/CRS84> ", STR(?wkt),
        "|", REPLACE(COALESCE(?label, "Geometry"), "[|]", "/"),
        "|", "mdi:map-marker",
        "|", "#1d4ed8"
      ) AS ?feature)
    }
  }
  BIND(CONCAT("/dataintegration/workspace/projects/map-service/browse/map-service.html?features=",
              ENCODE_FOR_URI(?features)) AS ?src)
  BIND(CONCAT('<embed width="100%" height="320" frameborder="0" scrolling="no" src="',
              ?src, '"></embed>') AS ?html)
  BIND(STRDT(?html, sysont:Markdown) AS ?editor)
}
```


## Parameter

### File format

The format of the input files.

- ID: `file_format`
- Datatype: `string`
- Default Value: `auto`



### Create track points

If enabled, every point of a track becomes a resource of its own.

- ID: `create_track_points`
- Datatype: `boolean`
- Default Value: `false`



### Base URI

The namespace of the created resources. Changing it changes all URIs.

- ID: `base_uri`
- Datatype: `string`
- Default Value: `urn:gps:`

## Advanced Parameter

### Maximum display points

The maximum number of points of the simplified lines of a feature.

- ID: `max_display_points`
- Datatype: `Long`
- Default Value: `2000`
