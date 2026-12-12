---
title: "Excel map"
description: "Replaces input values using a mapping table in an XLSX workbook."
icon: octicons/cross-reference-24
tags:
    - TransformOperator
---

# Excel map

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->



Replaces input values using a mapping table in an XLSX workbook.

## Mapping table

The workbook can contain multiple sheets. Select one using the **Sheet name** parameter. The first
sheet is used by default.

Put the source values in the first column and the replacement values in the second column. The
operator skips the header row by default.

```csv
mapFrom,mapTo
<source string>,<target string>
```

Use the formula `=""` to enter an empty string in a cell. If a source value appears in multiple rows,
the operator returns all distinct replacement values for that source.

## Caching

The operator caches the mapping table in memory. It checks for workbook changes every few seconds
while running and reloads the mapping when the workbook changes.


## Parameter

### Excel file

Excel file inside the resources directory containing one or more sheets with mapping tables.

- ID: `excelFile`
- Datatype: `resource`
- Default Value: `None`



### Sheet name

The sheet that contains the mapping table or empty if the first sheet should be taken.

- ID: `sheetName`
- Datatype: `string`
- Default Value: `None`



### Skip lines

How many rows to skip before reading the mapping table. By default the expected header row is skipped.

- ID: `skipLines`
- Datatype: `int`
- Default Value: `1`



### Strict

If set to true, the operator throws validation errors for values it cannot map. If set to false, the chosen conflict strategy will be applied for missing values.

- ID: `strict`
- Datatype: `boolean`
- Default Value: `true`



### Conflict strategy

Determines how values that cannot be found in the mapping table are treated. Only has an effect if 'strict' is set to false. If 'retain' is chosen, the original value will be forwarded. If 'remove' is chosen, no value will be output.

- ID: `conflictStrategy`
- Datatype: `enumeration`
- Default Value: `retain`

## Advanced Parameter

`None`
