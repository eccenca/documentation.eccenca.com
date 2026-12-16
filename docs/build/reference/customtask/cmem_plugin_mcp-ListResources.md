---
title: "List MCP resources"
description: "List the resources and resource templates a Model Context Protocol server offers."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# List MCP resources

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-mcp](https://pypi.org/project/cmem-plugin-mcp/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-mcp`

    This documentation is based on plugin version 1.0.0.

Lists what a Model Context Protocol server exposes as resources, one
entity per resource.

Both kinds appear in the same output. A concrete resource carries its own URI; a resource
template carries a parameterised one such as `db://table/{name}`, is marked with
`is_template`, and lists the variables that have to be supplied before it can be read.
Filter on `is_template` upstream of **Read MCP resource** if you want to treat the two
separately - that task handles either kind without being told which it has.

The entity IRI is the resource's own URI. A resource in MCP *is* a URI, so minting a
second identifier for it would only invent a synonym for something that already has a
name.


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
