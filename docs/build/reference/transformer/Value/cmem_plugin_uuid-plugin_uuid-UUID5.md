---
title: "UUIDv5"
description: "Generate a UUIDv5"
icon: octicons/cross-reference-24
tags:
    - TransformOperator
    - PythonPlugin
---

# UUIDv5

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This operator is part of the
    [cmem-plugin-uuid](https://pypi.org/project/cmem-plugin-uuid/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-uuid`

    This documentation is based on plugin version 3.1.0.

UUID5 is based on the SHA1 hash of a namespace identifier (which
    is a UUID) and a name (which is a string).

## Parameter

### Namespace

If 'namespace' is not given, the input string is used.

- ID: `namespace`
- Datatype: `string`
- Default Value: `None`



### Namespace as UUID

Applies only if none of the pre-defined namespaces is selected. If enabled, the namespace string needs to be a valid UUID. Otherwise, the namespace UUID is a UUIDv1 derived from the SHA1 hash of the namespace string.

- ID: `namespace_as_uuid`
- Datatype: `boolean`
- Default Value: `false`

## Advanced Parameter

`None`
