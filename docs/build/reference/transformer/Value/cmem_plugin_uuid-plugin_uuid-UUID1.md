---
title: "UUIDv1"
description: "Generate a UUIDv1 from a host ID, sequence number, and the current time"
icon: octicons/cross-reference-24
tags:
    - TransformOperator
    - PythonPlugin
---

# UUIDv1

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This operator is part of the
    [cmem-plugin-uuid](https://pypi.org/project/cmem-plugin-uuid/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-uuid`

    This documentation is based on plugin version 3.1.0.


UUIDv1 is generated from a host ID, sequence number, and the current
time.



## Parameter

### Node (default: hardware address)

Node value in the form "01:23:45:67:89:AB", 01-23-45-67-89-AB", or "0123456789AB". If not given, it is attempted to obtain the hardware address. If this is unsuccessful, a random 48-bit number is chosen.

- ID: `node`
- Datatype: `string`
- Default Value: `None`



### Clock sequence (default: random)

If clock sequence is given, it is used as the sequence number. Otherwise a random 14-bit sequence number is chosen.

- ID: `clock_seq`
- Datatype: `string`
- Default Value: `None`

## Advanced Parameter

`None`
