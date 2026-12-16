---
title: "List MCP tools"
description: "List the tools a Model Context Protocol server advertises."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# List MCP tools

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-mcp](https://pypi.org/project/cmem-plugin-mcp/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-mcp`

    This documentation is based on plugin version 1.0.0.

Lists the tools a Model Context Protocol server advertises, one entity
per tool, including each tool's input and output schema as JSON.

This is a description of what a server can do, turned into data. Because a tool keeps the
same IRI across runs, two listings taken at different times can be compared - which is how
you notice that a vendor changed a tool's contract. Generating SHACL shapes from one
listing and validating the next against them makes that check part of a workflow.

The three `*_hint` paths come from the server's own tool annotations. They are hints, not
guarantees: the specification is explicit that a client must not make security decisions
on the basis of them, and the party making the claim is the party whose tool would run.


## Parameter

### Server URL

The streamable HTTP endpoint of the MCP server, e.g. `https://example.org/mcp`. Only http(s) is supported; a stdio server would have to be installed inside DataIntegration itself.

- ID: `server_url`
- Datatype: `string`
- Default Value: `None`



### Access token

Sent as `Authorization: Bearer …`. Leave empty when the server needs no authentication, or when an upstream OAuth2 Authentication task supplies the token through the config port.

- ID: `token`
- Datatype: `password`
- Default Value: `None`

## Advanced Parameter

### OAuth2 access token

Filled in automatically by an upstream `OAuth2 Authentication` task through the config port, which supplies it as plain text - so unlike *Access token* above, **anything typed here is stored unencrypted** in the task configuration and in a project export. Leave it empty and use *Access token* when configuring a credential by hand. A token supplied through the config port is also shown in plain text in the workflow execution report, to everyone who can read that report, for as long as the token is valid.

- ID: `oauth_access_token`
- Datatype: `string`
- Default Value: `None`



### Extra headers

Additional request headers, one `Name: value` per line. For servers wanting an API key header or a tenant selector. The Authorization header is set from the access token and cannot be overridden here.

- ID: `extra_headers`
- Datatype: `multiline string`
- Default Value: `None`



### Timeout

Seconds to wait for the server.

- ID: `timeout`
- Datatype: `Long`
- Default Value: `60`



### Maximum response size

Refuse to build entities from a single response larger than this, in bytes. Protects the DataIntegration process from a server returning more than it can hold.

- ID: `max_response_bytes`
- Datatype: `Long`
- Default Value: `16777216`



### Allow insecure transport

Permit a plain `http://` server URL. The access token then travels in clear text, so this is for a server on localhost or a trusted network only.

- ID: `allow_insecure_transport`
- Datatype: `boolean`
- Default Value: `false`



### Server identity

Overrides the server URL when building the IRIs of listed tools. Set it to keep a tool's identity stable when the endpoint moves, or to let staging and production describe the same tools.

- ID: `server_id`
- Datatype: `string`
- Default Value: `None`
