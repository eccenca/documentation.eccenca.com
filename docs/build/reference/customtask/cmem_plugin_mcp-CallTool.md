---
title: "Call MCP tool"
description: "Call a tool on a Model Context Protocol server and add its answer to the entity."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Call MCP tool

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-mcp](https://pypi.org/project/cmem-plugin-mcp/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-mcp`

    This documentation is based on plugin version 1.0.0.

Calls one tool of a Model Context Protocol server and adds its answer to
the entity that asked for it.

**Arguments are a template, not form fields.** A tool declares its own `inputSchema`, and
DataIntegration decides a task's parameters when the plugin is loaded, so the arguments
are written as a JSON template instead. Use *Generate arguments template* to get a
skeleton for the selected tool, and `{{entity.path.<name> | tojson}}` to read a value from
the incoming entity. The `tojson` filter quotes and escapes the value, so it is written
without quotes around it - a value containing a quote or a backslash would otherwise break
the JSON. Values are converted to the types the tool declares, so a `"3"` coming from a CSV
column reaches an integer argument as `3`.

**With or without an input.** A template that mentions `entity.` makes the task read from
an input and call the tool once per entity. A template of constants only makes it a single
call with no input port.

**Only the paths the template reads are requested.** The task asks its input for exactly
the `{{entity.path.<name>}}` paths the arguments mention, so those are the input values an
output entity carries next to the answer. Write a path in that form for it to be found.

**The answer is appended.** The result is added to the incoming entity rather than
replacing it, because the correlation between an answer and the row that asked for it
cannot be rebuilt afterwards. An answer adding a path the input already has fails the task
before any call is made, since the two values could not be told apart afterwards.

**Arguments are prepared before the first call.** An entity whose arguments cannot be
built - a value that does not fit the declared type, a document that is not valid JSON -
fails the task before the tool is called for any entity, whatever *On error* says.

**Non-text answers are dropped.** A tool returning an image, audio or an embedded blob has
that content discarded with a warning, since a workflow operator has a single output port
and no second channel to carry it. Use **Read MCP resource** for binary payloads.

**Errors come in two kinds.** A tool reporting failure through `isError` is a routine
answer in this protocol, and *On error* decides whether that fails the entity or is
recorded on it. A server that cannot be reached, or that rejects the request, always fails
the entity regardless of that setting - nothing is known about the row in that case. No
call is ever retried: a tool may file a ticket or send a message, and a retry after a
timeout that in fact succeeded would do it twice.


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



### Tool

The tool to call. The list comes from the server.

- ID: `tool`
- Datatype: `string`
- Default Value: `None`



### Arguments

A JSON object giving the tool its arguments. Read values from the incoming entity with `{{entity.path.<name> | tojson}}`, written without quotes; a template without any `entity.` reference makes this a single call with no input.

- ID: `arguments`
- Datatype: `code-jinja2`
- Default Value: `{}`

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



### Result prefix

Prepended to every path the answer adds. Set it when the answer would add a path the input already has, which fails the task otherwise.

- ID: `result_prefix`
- Datatype: `string`
- Default Value: `None`



### On error

What to do when a tool reports failure. A server that cannot be reached always fails the entity, whichever option is chosen.

- ID: `on_error`
- Datatype: `string`
- Default Value: `stop`



### Concurrent calls

How many calls may be in flight at once. The default of 1 is deliberate: a tool may have side effects, and this protocol does not require one to be idempotent.

- ID: `concurrency`
- Datatype: `Long`
- Default Value: `1`
