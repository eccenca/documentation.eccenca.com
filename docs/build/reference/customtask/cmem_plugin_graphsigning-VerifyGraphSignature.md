---
title: "Verify Graph Signature"
description: "Verify Knowledge Graphs against their companion proof graphs, signature documents, or both."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Verify Graph Signature

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-graphsigning](https://pypi.org/project/cmem-plugin-graphsigning/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-graphsigning`

    This documentation is based on plugin version 0.5.0.


Verify a Knowledge Graph against its companion proof graph, a signature document, or both at
once. The graph's data triples are canonicalized (RDFC-1.0) and hashed again, and every
signature found is checked against that one digest.

## Ports

The input port carries either signature documents - JSON-LD files, as **Create Graph
Signature** writes them, each naming the graphs it describes - or a plain list of `graph_iri`
values, whose companion proof graphs are then checked. The port is replaced by a parameter when
a single graph is configured on the task itself, and that graph is checked against its
companion proof graph.

One entity leaves per signature checked - usually one per graph, and one each where a graph
carries several:

- `graph_iri` - the graph that was verified
- `sha256hash` - the hex-encoded SHA-256 digest recomputed from the graph's data triples,
  empty where a graph from a list had no signature to check
- `is_verified` - the string `True` or `False`
- `signature_source` - what was checked: `embedded` (the companion proof graph), `document`,
  `digest` (a document recording a digest with no signature, so only the content was
  compared), `both` (a document and the companion proof graph, which agreed), `conflict` (the
  two disagreed, which forces `False`), or `none` (nothing to check)
- `key_source` - whose key decided it: `external` (the key configured on this task),
  `embedded` (a key the signature supplied about itself, through its `did:key` or an embedded
  `sec:publicKeyMultibase`), or `none`. Where both kinds decided a result, it is `embedded`,
  the weaker of the two
- `verification_method` - the key that decided it, where the signature names one

## Where this task fits

It checks what **Create Graph Signature** produces, and the two default to the same shape, so
they wire together untouched: directly, or through a file dataset holding the documents.
**Remove Graph Signature** emits a graph list this task reads.

## What a signature has to satisfy

Each `sec:proof` typed `sec:DataIntegrityProof` is checked on its own. Its signature has to
match its own statements together with the recomputed digest, so an edited proof fails exactly
as edited data does. It also has to state `sec:assertionMethod` as its only purpose, name a
cryptosuite this task implements (`eddsa-rdfc-2022` or `rsa-rdfc1-sha256-2026`), carry an
`eddsa-rdfc-2022` signature in base58btc, and not be past a stated `sec:expiration`. Any of
these failing is reported as `is_verified=False` with no reason of its own; the reason is only
in the task log.

## Caveats

- **A key a signature supplies about itself proves consistency, not authorship.** Whoever
  altered the data can equally re-sign it with their own key. Configure a key you trust and
  branch on `key_source`, not on `is_verified` alone. A signature naming one key through
  `did:key` and embedding another fails.
- A verification method other than a `did:key` is never dereferenced, so its controller
  document, and whether it authorizes the key for `sec:assertionMethod`, go unchecked. Proof
  chains (`sec:previousProof`) are not followed, and a `sec:domain`, `sec:challenge` or
  `sec:nonce` is signed but never compared against an expected value.
- **No key length is required of a signature being checked.** A proof made with a short RSA key
  verifies like any other, and `is_verified=True` says the signature matches rather than that
  the key behind it is strong enough to rely on; **Create Graph Signature** refuses such a key
  when it signs, but a proof another tool wrote carries no such guarantee. Where key strength
  matters, read `verification_method` and check the key it names.
- Several signatures on one graph yield one row each. Whether any, all or a quorum must hold is
  for the workflow reading them to decide.
- A document and a companion proof graph carrying one signature each are reconciled into a
  single row. `both` says the two verdicts agreed - also when both failed, and also when two
  different keys signed - and `verification_method` then names the document's key only. Where
  either side carries several signatures, every one is reported as a row of its own instead.
- A document carrying only a digest is compared on that digest alone; the graph's companion
  proof graph is not consulted for it.
- A graph with no companion proof graph reads as unsigned, `is_verified=False` with
  `signature_source="none"`: nothing could be checked, which is not the same as a failed
  check. That includes a graph carrying proof-shaped triples in its own data, and a
  `sec:proof` resource not typed as a proof.
- A document is read in the form **Create Graph Signature** writes it. A W3C secured document
  from another implementation, with its proof embedded and its contexts referenced remotely,
  cannot be read.
- The digest covers content, not the graph IRI, so a proof moved to another graph with
  identical content verifies there too.
- A cancelled run hands on the rows for the graphs checked so far.
- A graph that does not exist fails the run, unless it has no companion proof graph and is
  not named in a document. Canonicalization is capped at five seconds per graph; a graph
  exceeding that fails the run with a timeout.


## Parameter

### Input Graph

The Knowledge Graph to verify against its companion proof graph. Leave empty to take graphs or signature documents from the input port instead; setting this parameter removes that port.

- ID: `input_graph`
- Datatype: `scheme:string`
- Default Value: `None`



### Input

What arrives on the input port. Has no effect while Input Graph is set.

- ID: `input_shape`
- Datatype: `string`
- Default Value: `signature-documents`

## Advanced Parameter

### External Public Key

PEM-encoded Ed25519 or RSA public key to check every signature with, overriding any key a signature names or embeds itself. It is read when the task runs, so a malformed key fails the run rather than the configuration.

- ID: `external_public_key`
- Datatype: `string`
- Default Value: `None`



### Resolve owl:imports

If enabled, resolves owl:imports before recomputing the digest. It has to match the setting the signature was created with. Cannot be combined with Input Graph.

- ID: `resolve_owl_imports`
- Datatype: `boolean`
- Default Value: `false`
