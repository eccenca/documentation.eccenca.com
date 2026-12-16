---
title: "Build Packages"
description: "Build package archives from a CPA manifest, using graphs, projects, application views and files from this instance."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Build Packages

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-packages](https://pypi.org/project/cmem-plugin-packages/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-packages`

    This documentation is based on plugin version 1.1.1.


Builds package archives from a CPA manifest.

The manifest lists what belongs in the package. Graphs are exported from the store,
projects from the workspace, application views as they currently stand in Explore, and
text and image files from the file resources of the project this task runs in. All of it
is collected into a single archive, named after the package ID and version taken from
the manifest.

Manifests arrive on the input port, which is replaced by a parameter when the manifest
is configured on the task itself. Each manifest produces one archive.

The archives leave on the output port as `*.cpa` files, ready for the **Publish
Packages** task to upload them to a marketplace service, or for the **Install
Packages** task to install them on this instance. A release workflow typically chains
**Bump Version in Package Manifest**, this task, and then **Publish Packages**.

The manifest is trusted to describe content which is really there. A graph, project,
application view or file it lists but which is missing from this instance makes the task
fail while that content is being exported. Text and image files are read from the project
the task runs in, so a manifest cannot pull auxiliary files out of a different project.

Application views exist only in project packages, and only on eccenca Corporate Memory
26.2 or later; an older instance makes the task fail when it reaches the first view.


## Parameter

### Manifest JSON

The CPA manifest as JSON. If provided, the input port is removed and the package is built from this manifest. If left empty, the manifests are taken from the input port.

- ID: `manifest_file`
- Datatype: `multiline string`
- Default Value: `None`

## Advanced Parameter

`None`
