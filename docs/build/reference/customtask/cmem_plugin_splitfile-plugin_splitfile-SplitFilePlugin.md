---
title: "Split file"
description: "Split a file into multiple parts with a specified size."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Split file

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-splitfile](https://pypi.org/project/cmem-plugin-splitfile/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-splitfile`

    This documentation is based on plugin version 1.2.0.

A task splitting a text file into multiple parts with a specified size.

## Options

### Input filename

The input file to be split.  
_Example:_ An input file with the name _input.nt_ will be split into files with the names _input\_000000001.nt_,
_input\_000000002.nt_,   _input\_000000003.nt_, etc.  
⚠️ Existing files will be overwritten!

### Chunk size

The maximum size of the chunk files.

### Size unit

The unit of the size value: kilobyte (KB), megabyte (MB), gigabyte (GB), or number of lines (Lines).

### Delete input file

Delete the input file after splitting.

### Include header

Include the header in each split. The first line of the input file is treated as the header.

### Use internal projects directory

Use the internal projects directory of DataItegration to fetch and store files, instead of using the API.
If enabled, the "Internal projects directory" parameter has to be set.

### Internal projects directory

The path to the internal projects directory. If "Use internal projects directory" is disabled,
this parameter has no effect.


## Parameter

### Input filename

The input file to be split.

- ID: `input_filename`
- Datatype: `string`
- Default Value: `None`



### Chunk size

The maximum size of the chunk files.

- ID: `chunk_size`
- Datatype: `double`
- Default Value: `None`



### Size unit

The unit of the size value: kilobyte (KB), megabyte (MB), gigabyte (GB), or number of lines (Lines).

- ID: `size_unit`
- Datatype: `string`
- Default Value: `MB`



### Include header

Include the header in each split. The first line of the input file is treated as the header.

- ID: `include_header`
- Datatype: `boolean`
- Default Value: `false`



### Delete input file

Delete the input file after splitting.

- ID: `delete_file`
- Datatype: `boolean`
- Default Value: `false`

## Advanced Parameter

### Use internal projects directory

Use the internal projects directory of DataIntegration to fetch and store files, instead of using the API. If enabled, the "Internal projects directory" parameter has to be set.

- ID: `use_directory`
- Datatype: `boolean`
- Default Value: `false`



### Internal projects directory

The path to the internal projects directory. If "Use internal projects directory" is disabled, this parameter has no effect.

- ID: `projects_path`
- Datatype: `string`
- Default Value: `/data/datalake`
