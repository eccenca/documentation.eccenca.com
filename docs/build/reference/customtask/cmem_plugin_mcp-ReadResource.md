---
title: "Read MCP resource"
description: "Read resources from a Model Context Protocol server as files."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Read MCP resource

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-mcp](https://pypi.org/project/cmem-plugin-mcp/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-mcp`

    This documentation is based on plugin version 1.0.0.

Reads resources from a Model Context Protocol server and emits them as
files, so everything that already consumes file entities - PDF extraction, CSV combination,
file inputs to a language model - can work on them.

**One task for both kinds of resource.** A concrete URI such as `file:///notes.md` is read
directly. A parameterised one such as `db://table/{name}` is expanded first, using the
variables template below, so a workflow does not have to know which kind it is handling.
Both arrive from **List MCP resources** on the same output.

**Variables are explicit.** The template renders a JSON object of values for the URI's
variables, read from the incoming entity with `{{entity.path.<name> | tojson}}`. The
`tojson` filter quotes and escapes the value, so it is written without quotes. A variable the
template leaves without a value is an error rather than an empty expansion: expanding
`db://table/{name}` to `db://table/` would read something, just not the thing that was
asked for.

**URI expansion follows RFC 6570**, so the operators a server may use - `{+path}`,
`{?query}`, `{/segments}` - behave the way the specification says rather than the way
string substitution would.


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



### URI path

The path of the incoming entity that carries the resource URI. **List MCP resources** emits it as `uri`.

- ID: `uri_path`
- Datatype: `string`
- Default Value: `uri`



### Resource URI

Read this URI instead of taking one from the input. Leave empty to read the URI each entity carries. May itself be a URI template.

- ID: `uri_template`
- Datatype: `string`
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



### Template variables

A JSON object giving values for the variables of a parameterised URI, for example `{"name": {{entity.path.table | tojson}}}`. Ignored when the URI has no variables.

- ID: `variables`
- Datatype: `code-jinja2`
- Default Value: `{}`
