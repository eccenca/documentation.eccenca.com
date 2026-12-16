---
title: "Select random entities"
description: "Select X random entities from an input dataset."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Select random entities

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-random](https://pypi.org/project/cmem-plugin-random/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-random`

    This documentation is based on plugin version 0.7.1.

This workflow task selects X random entities from an input dataset
using the standard pseudo-random generator (reservoir sampling).

The task supports only flat entities. Hierarchical entities are ignored.


## Parameter

### Number of Entities

How many entities should be selected.

- ID: `number_of_entities`
- Datatype: `Long`
- Default Value: `10`

## Advanced Parameter

`None`
