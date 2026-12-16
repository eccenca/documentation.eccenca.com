---
title: "Remove Graph Signature"
description: "Delete a Knowledge Graph's companion proof graph, leaving the data triples untouched and the graph unsigned."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Remove Graph Signature

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-graphsigning](https://pypi.org/project/cmem-plugin-graphsigning/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-graphsigning`

    This documentation is based on plugin version 0.5.0.


Delete a Knowledge Graph's companion proof graph, leaving the data triples exactly as they
were and the graph unsigned. Nothing is written in its place, and the data graph itself is
never read or rewritten.

## Ports

Graph IRIs arrive on the input port, as `graph_iri` values, and are processed in order. The
port is replaced by a parameter when a single graph is configured on the task itself.

One entity leaves per processed graph, carrying its `graph_iri` alone - the same graph list the
input port reads, so the graphs can be handed straight on.

## Where this task fits

It undoes what **Create Graph Signature** writes into a companion proof graph. Its output
feeds **Create Graph Signature** to sign the graphs afresh, or **Verify Graph Signature**
reading a graph list, which then reports `signature_source="none"` for every graph.

## Caveats

- **Every signature goes, not only yours.** A companion proof graph holds the signatures of
  everyone who signed the graph, and this task deletes it whole, whatever it contains. There
  is no way to remove one signature and keep another, so a graph that should carry your
  signature alone has to be stripped and signed again.
- A graph with no companion proof graph - including one that does not exist, and one carrying
  proof-shaped triples in its own data - is left untouched and still appears in the output.
- A cancelled run hands on only the graphs processed so far.


## Parameter

### Input Graph

The Knowledge Graph to remove the signatures from. Leave empty to take graph IRIs from the input port instead; setting this parameter removes that port.

- ID: `input_graph`
- Datatype: `scheme:string`
- Default Value: `None`

## Advanced Parameter

`None`
