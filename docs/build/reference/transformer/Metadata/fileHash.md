---
title: "File hash"
description: "Computes a file hash using the selected algorithm."
icon: octicons/cross-reference-24
tags:
    - TransformOperator
---

# File hash

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->



Computes a file hash using the selected algorithm and returns it as a hexadecimal string. If no file
is selected, the operator uses the file of the input dataset. It ignores individual input values.

## Hash algorithms

The default algorithm is `SHA256`. The operator supports algorithms from the Secure Hash Algorithms
family as well as `MD2` and `MD5` from the Message-Digest Algorithm family. Some supported algorithms
are vulnerable to collision attacks and are unsuitable for security-sensitive use.
[Secure Hash Algorithms](https://en.wikipedia.org/wiki/Secure_Hash_Algorithms) · [Message-Digest Algorithm](https://en.wikipedia.org/wiki/MD5)

## Caching

The operator caches the hash and recalculates it when the file changes. For large files, calculating
the hash for the first time or after an update can take a while.


## Parameter

### File

File for which the hash sum will be calculated. If left empty, the file of the input dataset is used.

- ID: `file`
- Datatype: `resource`
- Default Value: `None`



### Algorithm

The hash algorithm to be used.

- ID: `algorithm`
- Datatype: `string`
- Default Value: `SHA256`

## Advanced Parameter

`None`
