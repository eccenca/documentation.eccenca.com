---
title: "UUIDv1 to UUIDv6"
description: "Generate UUIDv6 from a UUIDv1."
icon: octicons/cross-reference-24
tags:
    - TransformOperator
    - PythonPlugin
---

# UUIDv1 to UUIDv6

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This operator is part of the
    [cmem-plugin-uuid](https://pypi.org/project/cmem-plugin-uuid/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-uuid`

    This documentation is based on plugin version 3.1.0.


UUIDv6 is a field-compatible version of UUIDv1, reordered for
improved DB locality. It is expected that UUIDv6 will primarily be
used in contexts where there are existing v1 UUIDs. Systems that do
not involve legacy UUIDv1 SHOULD consider using UUIDv7 instead.


## Parameter

`None`

## Advanced Parameter

`None`
