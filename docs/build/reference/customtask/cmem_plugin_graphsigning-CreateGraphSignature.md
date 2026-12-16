---
title: "Create Graph Signature"
description: "Compute a canonical SHA-256 digest of Knowledge Graphs and optionally sign it as a W3C Data Integrity proof."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Create Graph Signature

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-graphsigning](https://pypi.org/project/cmem-plugin-graphsigning/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-graphsigning`

    This documentation is based on plugin version 0.5.0.


Compute a canonical SHA-256 digest (RDFC-1.0) of one or more Knowledge Graphs and, given a
private key, sign each digest as a W3C Data Integrity proof. Without a key the task only
hashes.

## Ports

Graph IRIs arrive on the input port, as `graph_iri` values, and are processed in order. The
port is replaced by a parameter when a single graph is configured on the task itself. Keys
never arrive on a port.

What leaves depends on where the signature goes. Written to documents, it leaves the output
port as JSON-LD files, one for the whole run or one per graph, ready to be stored in a file
dataset beside the data. Written into a companion proof graph, it is already in the store, and
the task declares no output port at all. A run without a key hands on documents that carry the
digest alone, which still record what the content hashed to.

## Where this task fits

Every shape this task produces is one **Verify Graph Signature** reads, and the two default to
the same one, so they wire together untouched. **Remove Graph Signature** takes the
signatures back off a graph, and its output feeds this task again to sign afresh.

## What a proof says

A proof names the key that made it, states its purpose as `sec:assertionMethod`, and records
the algorithm in `sec:cryptosuite`. Its signature covers all of that together with the digest,
so no statement in a proof can be edited afterwards without invalidating it.

An Ed25519 key names itself through its `did:key`, derived from the key material, so it is
named identically in every graph it signs and nothing has to be configured; that identifier
contains the key, so an Ed25519 proof always discloses its public key.

Which key type to use is a choice between interoperability and a recommendation. Ed25519 is
recommended here on interoperability grounds: its keys and signatures are small, it has no
padding or hash settings to get wrong, and its proofs follow the registered
`eddsa-rdfc-2022` cryptosuite, so another conformant implementation checks exactly the bytes
this task signed. It is, however, recommended by no part of BSI TR-02102-1. RSA-PSS is, at a
modulus of 3000 bits or more, which is the floor this task enforces when it is configured -
but RSA proofs use this plugin's own `rsa-rdfc1-sha256-2026` cryptosuite, which only
**Verify Graph Signature** checks. So choose RSA where an organizational key has to be used,
or where TR-02102-1 has to be followed, and Ed25519 where a proof has to be verifiable by
tooling other than this plugin.

## Caveats

- **The digest covers content, not the graph it came from.** The same triples hash the same
  under any IRI, or loaded from a file. The link from a proof to its graph is not signed, so a
  proof moved to another graph with identical content verifies there too.
- Writing into a companion proof graph replaces your own earlier signature and keeps those
  made with other keys; taking those off is what **Remove Graph Signature** is for. A proof is
  yours when it names your verification method or your key's `did:key`, or when your key
  verifies it against the content as it is now. Re-signing unchanged content yields the same
  digest and a new proof, since two signing acts are two proofs.
- A `sec:proof` resource in the companion proof graph that is not typed
  `sec:DataIntegrityProof` is not recognized as a proof, and is dropped the next time any
  signature is written into that graph.
- The companion proof graph is read, changed and replaced in one step per graph. Two runs
  signing the same graph with different keys at the same time can lose one of the two
  signatures.
- The source graph is never written to. Proof-shaped triples already sitting in it are not
  recognized as a signature, and are hashed and signed as ordinary data.
- A proof naming its key through `did:key`, or embedding it, verifies on its own but does not
  say who signed. Anyone able to write the companion proof graph can re-sign altered content
  with their own key; a verifier has to check against a key it trusts.
- With one document for the whole run, a cancelled run writes no document at all rather than
  one covering only the graphs done so far, which would read as a complete, passing set. With
  one document per graph, the documents for the graphs done so far are handed on.
- A graph that does not exist fails the run. Canonicalization is capped at five seconds per
  graph; a graph large or blank-node-heavy enough to exceed that fails the run with a timeout.
- A key that is neither Ed25519 nor RSA, an RSA key with a modulus under 3000 bits, a key the
  passphrase does not open, and incomplete combinations - such as an RSA key with no
  verification method - are refused when the task is configured, not when it runs.
- A signature document is this plugin's own format, not a W3C secured document: it holds the
  proof apart from the data it covers. A standard verifier needs a secured document assembled
  from the graph's data and this proof first.


## Parameter

### Input Graph

The Knowledge Graph to hash. Leave empty to take graph IRIs from the input port instead; setting this parameter removes that port.

- ID: `input_graph`
- Datatype: `scheme:string`
- Default Value: `None`



### Private Key

PEM-encoded Ed25519 or RSA private key that signs each digest. Leave empty to hash without signing. The key type decides the algorithm, so there is nothing else to choose. An RSA key needs a modulus of at least 3000 bits.

- ID: `private_key`
- Datatype: `password`
- Default Value: `None`



### Private Key Passphrase

Passphrase of an encrypted private key. The key-pair actions encrypt the private key they generate with it.

- ID: `private_key_passphrase`
- Datatype: `password`
- Default Value: `None`



### Output

Where each signature goes. Writing into a graph of its own requires a Private Key and removes the output port.

- ID: `output_shape`
- Datatype: `string`
- Default Value: `one-document`

## Advanced Parameter

### Embed Public Key

If enabled, embeds the signing key's public key in each proof as sec:publicKeyMultibase, so the proof can be checked without a key supplied separately. An Ed25519 proof needs no embedded key for that, since its did:key already names the key. Requires a Private Key.

- ID: `embed_public_key`
- Datatype: `boolean`
- Default Value: `false`



### Verification Method IRI

IRI naming the signing key, written as each proof's sec:verificationMethod. Leave empty for an Ed25519 key, which is then named by its did:key; an RSA key requires it.

- ID: `verification_method_iri`
- Datatype: `string`
- Default Value: `None`



### Resolve owl:imports

If enabled, resolves owl:imports before hashing, so the digest and signature cover every graph reachable through the source graph's owl:imports. Verify Graph Signature has to use the same setting.

- ID: `resolve_owl_imports`
- Datatype: `boolean`
- Default Value: `false`



### Proof Validity (days)

Number of days after signing at which each proof expires, written as sec:expiration. 0 writes proofs that never expire.

- ID: `proof_validity_days`
- Datatype: `Long`
- Default Value: `0`
