---
tags:
    - Configuration
---

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->


## Deployment options for explore container

***Property: deploy.apiPrefix***

API prefix for former dataplatform endpoints i.e. /dataplatform

| Category | Value |
|--- | ---: |
| Default | /dataplatform |
| Required | false |
| Valid values | string |
| Environment | DEPLOY_APIPREFIX |

***Property: deploy.post-logout-redirect-uri***

URI where to redirect to when the user logs out

| Category | Value |
|--- | ---: |
| Default | / |
| Required | false |
| Valid values | string |
| Environment | DEPLOY_POST_LOGOUT_REDIRECT_URI |

### Options for additional prometheus metrics endpoint


***Property: deploy.additional-prometheus-endpoint.enabled***


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | DEPLOY_ADDITIONAL_PROMETHEUS_ENDPOINT_ENABLED |

***Property: deploy.additional-prometheus-endpoint.port***


| Category | Value |
|--- | ---: |
| Default | 9091 |
| Required | false |
| Valid values | string |
| Environment | DEPLOY_ADDITIONAL_PROMETHEUS_ENDPOINT_PORT |

***Property: deploy.additional-prometheus-endpoint.context***


| Category | Value |
|--- | ---: |
| Default | /metrics |
| Required | false |
| Valid values | string |
| Environment | DEPLOY_ADDITIONAL_PROMETHEUS_ENDPOINT_CONTEXT |

## License

By default, DataPlatform is subject to the eccenca free Personal, Evaluation and Development License Agreement (PEDAL), a license intended for non-commercial usage. When your delivery includes a dedicated license file, you have to configure DataPlatform to enable your license.
To change the default configuration, you have several options. If the properties under license are not provided the default license included (PEDAL) is used.

In case a dedicated license file is used, different configuration options can overwrite each other. The license is read in the following sequence:

1. license.key property
2. license.file property
3. license.asc file in the same folder, where the application is started from (in Standalone Mode)
4. Fallback to eccenca free Personal, Evaluation and Development License Agreement (PEDAL)


***Property: license.key***

Use this property to specify the license key as a YAML multiline string value of the license.key property.


```yaml
key: |
    -----BEGIN PGP MESSAGE-----
    ...
    ...
    -----END PGP MESSAGE-----
```


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | PGP Key (Message) |
| Conflicts with | license.file |
| Environment | LICENSE_KEY |

***Property: license.file***

Use this property to specify the location of the license file

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | location of the license file |
| Conflicts with | license.key |
| Environment | LICENSE_FILE |

## General platform settings for DataPlatform

This section provides general configuration settings.


### Configuration of Caching

DataPlatform provides caching support which is enabled by default with an in-memory Caffeine cache.

***Property: spring.cache.type***

Use this property to define the type of cache to use. The default type (INFINISPAN) provides a cache based on infinispan
which can be further configured under the custom properties "spring.cache.infinispan"

To disable caching, set the type to NONE (not recommended).


| Category | Value |
|--- | ---: |
| Default | INFINISPAN |
| Required | true |
| Valid values | INFINISPAN, NONE |
| Environment | SPRING_CACHE_TYPE |

***Property: spring.cache.infinispan.mode***


| Category | Value |
|--- | ---: |
| Default | LOCAL |
| Required | false |
| Valid values | string |
| Environment | SPRING_CACHE_INFINISPAN_MODE |

***Property: spring.mvc.async.request-timeout***


| Category | Value |
|--- | ---: |
| Default | 300000 |
| Required | false |
| Valid values | string |
| Environment | SPRING_MVC_ASYNC_REQUEST_TIMEOUT |

***Property: spring.thymeleaf.prefix***


| Category | Value |
|--- | ---: |
| Default | classpath:/public/ |
| Required | false |
| Valid values | string |
| Environment | SPRING_THYMELEAF_PREFIX |

***Property: spring.thymeleaf.mode***


| Category | Value |
|--- | ---: |
| Default | HTML |
| Required | false |
| Valid values | string |
| Environment | SPRING_THYMELEAF_MODE |

***Property: spring.thymeleaf.check-template-location***


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | SPRING_THYMELEAF_CHECK_TEMPLATE_LOCATION |

### Configuration of Chat Memory DataSource

DataSource configuration for the chat memory persistence using HSQLDB.
In production/Docker environments, data is stored in /var/lib/explore/chat-memory.
In development environments, this can be overridden in application-dev.yml.


***Property: spring.datasource.driver-class-name***

JDBC driver class for HSQLDB

| Category | Value |
|--- | ---: |
| Default | org.hsqldb.jdbc.JDBCDriver |
| Required | false |
| Valid values | string |
| Environment | SPRING_DATASOURCE_DRIVER_CLASS_NAME |

***Property: spring.datasource.url***

JDBC URL for HSQLDB file-based database with proper shutdown behavior

| Category | Value |
|--- | ---: |
| Default | jdbc:hsqldb:mem:chatmemory;shutdown=true |
| Required | false |
| Valid values | string |
| Environment | SPRING_DATASOURCE_URL |

***Property: spring.datasource.username***

Database username for HSQLDB

| Category | Value |
|--- | ---: |
| Default | sa |
| Required | false |
| Valid values | string |
| Environment | SPRING_DATASOURCE_USERNAME |

***Property: spring.datasource.password***

Database password for HSQLDB (empty for embedded mode)

| Category | Value |
|--- | ---: |
| Default |  |
| Required | false |
| Valid values | string |
| Environment | SPRING_DATASOURCE_PASSWORD |

### Configuration of Servlet Container


Multipart upload limits config
You may need to set the following parameter values to 2048MB for implementations
that cannot handle large requests


***Property: spring.servlet.multipart.max-file-size***

Use this property to define the maximum size of an uploaded file in number of bytes. Values can use the suffixed "MB" or "KB" (e.g. '1024MB').

**Note:** If DataPlatform is deployed in a Servlet container, make sure to also configure support for large file sizes.


| Category | Value |
|--- | ---: |
| Default | 4096MB |
| Required | false |
| Valid values | string |
| Environment | SPRING_SERVLET_MULTIPART_MAX_FILE_SIZE |

***Property: spring.servlet.multipart.max-request-size***

Use this property to define the maximum size of HTTP request in number of bytes. Values can use the suffixed "MB" or "KB" (e.g. '1024MB').

| Category | Value |
|--- | ---: |
| Default | 4096MB |
| Required | false |
| Valid values | string |
| Environment | SPRING_SERVLET_MULTIPART_MAX_REQUEST_SIZE |

***Property: spring.servlet.multipart.location***

Temporary storage used for multipart upload. This defaults to system property java.io.tmpdir.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | SPRING_SERVLET_MULTIPART_LOCATION |

***Property: spring.jackson.default-property-inclusion***


| Category | Value |
|--- | ---: |
| Default | non_null |
| Required | false |
| Valid values | string |
| Environment | SPRING_JACKSON_DEFAULT_PROPERTY_INCLUSION |

***Property: spring.ai.retry.max-attempts***


| Category | Value |
|--- | ---: |
| Default | 2 |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_RETRY_MAX_ATTEMPTS |

***Property: spring.ai.chat.client.enabled***

Use this property to enable or disable the AI capabilities of Explore


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_CHAT_CLIENT_ENABLED |

#### Configuration of MCP Server

Changeable configuration settings of the companion mcp server and mcp client integration.
Explore can integrate external mcp servers via plain spring ai mcp client configuration
and CMEM MCP servers in the authentication realm of the companion via spring.ai.mcp.client.cmem properties
Every connection is registered under a name and the tools of a connection are exposed to the LLM
as `<server name>--<tool name>`, so that equally named tools of different servers stay
distinguishable and the server of a tool is the part before the first double dash:
  external mcp servers: `external-<connection name>--<tool name>`
  CMEM MCP servers: `cmem-<connection name>--<tool name>`
The server name never contains a double dash itself: underscores and every other character that
is not a letter or a digit are replaced with a single dash in the connection name.
Since the complete tool name must not exceed 64 characters, keep the connection names short.


***Property: spring.ai.mcp.client.cmem***

CMEM MCP Servers requiring bearer token authentication in same realm are configured here
Both SSE and streamable connections are supported.
The configurations under CMEM are the same as Spring AI mcp client configuration.
The name of a connection ("build" in the examples below) is part of the tool names.
For instance for Streamable:
  spring.ai.mcp.client.cmem.streamableConnections.build.url=<https://my-cmem-system>
  spring.ai.mcp.client.cmem.streamableConnections.build.endpoint=/dataintegration/mcp/streamable
For instance for SSE:
  spring.ai.mcp.client.cmem.sseConnections.build.url=<https://cmem-mcp-server.eccenca.com>
  spring.ai.mcp.client.cmem.sseConnections.build.sse-endpoint=/mcp/sse

A connection carries the transport and nothing else. What the companion may do with a
server - whether its tool annotations are believed, which of its tools exist here - is
configured under companion.mcp, keyed by the same connection name.


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_CLIENT_CMEM |

***Property: spring.ai.mcp.client.toolcallback.enabled***


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_CLIENT_TOOLCALLBACK_ENABLED |

#### Server configuration


***Property: spring.ai.mcp.server.name***

Server name for identification

| Category | Value |
|--- | ---: |
| Default | cmem-mcp-server |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_NAME |

***Property: spring.ai.mcp.server.version***

Server version

| Category | Value |
|--- | ---: |
| Default | 1.0.0 |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_VERSION |

***Property: spring.ai.mcp.server.type***

Server type (SYNC/ASYNC) s. <https://docs.spring.io/spring-ai/reference/index.html>

| Category | Value |
|--- | ---: |
| Default | SYNC |
| Required | false |
| Valid values | SYNC, ASYNC |
| Environment | SPRING_AI_MCP_SERVER_TYPE |

***Property: spring.ai.mcp.server.instructions***


| Category | Value |
|--- | ---: |
| Default | This server provides access to Corporate Memory |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_INSTRUCTIONS |

***Property: spring.ai.mcp.server.capabilities.tool***


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_CAPABILITIES_TOOL |

***Property: spring.ai.mcp.server.capabilities.resource***


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_CAPABILITIES_RESOURCE |

***Property: spring.ai.mcp.server.capabilities.prompt***


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_CAPABILITIES_PROMPT |

***Property: spring.ai.mcp.server.capabilities.completion***


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_CAPABILITIES_COMPLETION |

***Property: spring.ai.mcp.server.enabled***

Whether the mcp server is enabled or not

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_ENABLED |

***Property: spring.ai.mcp.server.protocol***

Protocol used for communication between mcp server and client s. <https://docs.spring.io/spring-ai/reference/index.html>

| Category | Value |
|--- | ---: |
| Default | streamable |
| Required | false |
| Valid values | stateless, streamable |
| Environment | SPRING_AI_MCP_SERVER_PROTOCOL |

***Property: spring.ai.mcp.server.streamable-http.mcp-endpoint***

Endpoint for mcp streamable protocol (prefix must be dataplatform)

| Category | Value |
|--- | ---: |
| Default | /dataplatform/mcp/streamable |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_STREAMABLE_HTTP_MCP_ENDPOINT |

***Property: spring.ai.mcp.server.sse-message-endpoint***

Endpoint for mcp sse protocol (prefix must be dataplatform)

| Category | Value |
|--- | ---: |
| Default | /dataplatform/mcp/messages |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_SSE_MESSAGE_ENDPOINT |

***Property: spring.ai.mcp.server.sse-endpoint***

Endpoint for mcp sse protocol (prefix must be dataplatform)

| Category | Value |
|--- | ---: |
| Default | /dataplatform/mcp/sse |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MCP_SERVER_SSE_ENDPOINT |

#### Model provider selection

***Property: spring.ai.model.chat***

This configures the possible chat models for interacting with the companion.

`openrouter` is not a Spring AI provider but one this application adds. It is configured
under `spring.ai.openrouter` and speaks the OpenAI protocol, so everything below
`spring.ai.openai` applies to it as well.


| Category | Value |
|--- | ---: |
| Default | openai |
| Required | false |
| Valid values | openai, openrouter, anthropic, mistral, deepseek, ollama, vertexai, .. |
| Environment | SPRING_AI_MODEL_CHAT |

***Property: spring.ai.model.embedding***


| Category | Value |
|--- | ---: |
| Default | openai |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MODEL_EMBEDDING |

#### Anthropic

***Property: spring.ai.anthropic.api-key***


| Category | Value |
|--- | ---: |
| Default | <API_KEY> |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_ANTHROPIC_API_KEY |

***Property: spring.ai.anthropic.chat.model***

The model that answers when a named model of the companion names none.


| Category | Value |
|--- | ---: |
| Default | claude-sonnet-5-5 |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_ANTHROPIC_CHAT_MODEL |

***Property: spring.ai.anthropic.chat.max-tokens***

Upper bound of one answer in tokens. Thinking is on by default on Claude 5 and shares
this budget with the answer.


| Category | Value |
|--- | ---: |
| Default | 32000 |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_ANTHROPIC_CHAT_MAX_TOKENS |

***Property: spring.ai.anthropic.chat.cache-options.strategy***

Prompt caching. Anthropic caches a prompt only when the request marks what to cache, and
bills a cached token at a fraction of an uncached one. This names what Spring AI marks:
the tool definitions, the system message, or both and the conversation so far. A
conversation with the companion resends all three on every turn, so the default marks
all of them. NONE switches caching off.


| Category | Value |
|--- | ---: |
| Default | CONVERSATION_HISTORY |
| Required | false |
| Valid values | NONE, TOOLS_ONLY, SYSTEM_ONLY, SYSTEM_AND_TOOLS, CONVERSATION_HISTORY |
| Environment | SPRING_AI_ANTHROPIC_CHAT_CACHE_OPTIONS_STRATEGY |

#### OpenAI

***Property: spring.ai.openai.api-key***


| Category | Value |
|--- | ---: |
| Default | <API_KEY> |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENAI_API_KEY |

***Property: spring.ai.openai.chat.api***

Which endpoint of the provider the companion calls. `responses` is the Responses API, the
only one OpenAI serves tool calls together with a reasoning effort on: its newer models
answer such a request on chat completions with a 400. The settings of the Responses API
live under `spring.ai.openai.responses`, those of chat completions under
`spring.ai.openai.chat`.

Set this to `chat-completions` for an OpenAI compatible gateway or local server that
offers no Responses API, and configure `spring.ai.openai.chat` for it.


| Category | Value |
|--- | ---: |
| Default | responses |
| Required | false |
| Valid values | responses, chat-completions |
| Environment | SPRING_AI_OPENAI_CHAT_API |

***Property: spring.ai.openai.chat.response-format.type***


| Category | Value |
|--- | ---: |
| Default | json_schema |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENAI_CHAT_RESPONSE_FORMAT_TYPE |

***Property: spring.ai.openai.chat.response-format.schema***


| Category | Value |
|--- | ---: |
| Default | { \"name\": \"string\", \"schema\": \"string\" } |

 |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENAI_CHAT_RESPONSE_FORMAT_SCHEMA |

What to ask for over the Responses API, read while `spring.ai.openai.chat.api` is
`responses`. The same settings Spring AI documents for `spring.ai.openai.responses`, among
them `model`, `reasoning-effort` and `max-output-tokens`.
For instance:
  spring.ai.openai.responses.model=gpt-6.2-sol
  spring.ai.openai.responses.reasoning-effort=low


***Property: spring.ai.openai.responses.model***

The model that answers when a named model of the companion names none. Without it Spring
AI asks for its own default, `gpt-5-mini`.


| Category | Value |
|--- | ---: |
| Default | gpt-6.2-sol |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENAI_RESPONSES_MODEL |

#### OpenRouter

A gateway that offers the models of several providers behind one OpenAI compatible endpoint.

Set `spring.ai.model.chat` to `openrouter` to use it. The base url defaults to the one below
and only has to be set to reach a different deployment. The model is named the way OpenRouter
names it, for example `anthropic/claude-sonnet-5.5` or `openai/gpt-6.2-sol`.


***Property: spring.ai.openrouter.base-url***


| Category | Value |
|--- | ---: |
| Default | <https://openrouter.ai/api/v1> |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENROUTER_BASE_URL |

***Property: spring.ai.openrouter.api-key***


| Category | Value |
|--- | ---: |
| Default | <API_KEY> |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENROUTER_API_KEY |

***Property: spring.ai.openrouter.chat.api***

Which endpoint of OpenRouter the companion calls, as `spring.ai.openai.chat.api` says it
for OpenAI. The settings of the Responses API live under `spring.ai.openrouter.responses`,
those of chat completions under `spring.ai.openrouter.chat`. Set this to
`chat-completions` when a model behind OpenRouter misbehaves on the Responses API.


| Category | Value |
|--- | ---: |
| Default | responses |
| Required | false |
| Valid values | responses, chat-completions |
| Environment | SPRING_AI_OPENROUTER_CHAT_API |

Fields sent to OpenRouter at the top level of every chat completions request, on top of
what Spring AI sends. The default switches on prompt caching for the Anthropic models:
Claude caches only when a request asks for it, and with `cache_control` at the top level
OpenRouter moves the cache breakpoint along with the conversation. The other providers
behind OpenRouter cache on their own. A profile can add fields here; Spring merges maps,
so it cannot take this one away again.


***Property: spring.ai.openrouter.chat.extra-body.cache_control.type***


| Category | Value |
|--- | ---: |
| Default | ephemeral |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENROUTER_CHAT_EXTRA_BODY_CACHE_CONTROL_TYPE |

***Property: spring.ai.openrouter.responses.model***

The model that answers when a named model of the companion names none, named the way
OpenRouter names it. Without it Spring AI asks for its own default, `gpt-5-mini`.


| Category | Value |
|--- | ---: |
| Default | anthropic/claude-sonnet-5.5 |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENROUTER_RESPONSES_MODEL |

***Property: spring.ai.openrouter.responses.reasoning-effort***

How much the model thinks before it answers, unless a named model says otherwise.


| Category | Value |
|--- | ---: |
| Default | low |
| Required | false |
| Valid values | none, minimal, low, medium, high |
| Environment | SPRING_AI_OPENROUTER_RESPONSES_REASONING_EFFORT |

***Property: spring.ai.openrouter.responses.max-output-tokens***

Upper bound of one answer in tokens. A reasoning model shares this budget between
thinking and the answer.


| Category | Value |
|--- | ---: |
| Default | 32000 |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENROUTER_RESPONSES_MAX_OUTPUT_TOKENS |

The same for the Responses API, s. `spring.ai.openrouter.chat.extra-body`. Beside it,
`spring.ai.openrouter.responses` takes what `spring.ai.openai.responses` takes, among
them `model`, `reasoning-effort` and `max-output-tokens`.


***Property: spring.ai.openrouter.responses.extra-body.cache_control.type***


| Category | Value |
|--- | ---: |
| Default | ephemeral |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OPENROUTER_RESPONSES_EXTRA_BODY_CACHE_CONTROL_TYPE |

#### Azure OpenAI

***Property: spring.ai.azure.openai.endpoint***


| Category | Value |
|--- | ---: |
| Default | <ENDPOINT_URI> |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_AZURE_OPENAI_ENDPOINT |

#### Mistral AI

***Property: spring.ai.mistral-ai.api-key***


| Category | Value |
|--- | ---: |
| Default | <API_KEY> |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MISTRAL_AI_API_KEY |

***Property: spring.ai.mistral-ai.chat.model***

The model that answers when a named model of the companion names none.


| Category | Value |
|--- | ---: |
| Default | mistral-large-4-0 |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_MISTRAL_AI_CHAT_MODEL |

#### Ollama

***Property: spring.ai.ollama.chat.model***

The model that answers when a named model of the companion names none. It has to be
pulled on the Ollama server the companion talks to.


| Category | Value |
|--- | ---: |
| Default | qwen3.8:27b |
| Required | false |
| Valid values | string |
| Environment | SPRING_AI_OLLAMA_CHAT_MODEL |

## Companion (LLM) fine tuning

Settings for how Explore talks to the configured LLM provider, beyond what Spring AI itself
offers under spring.ai.*.


***Property: explore.llm.structured-output.native-schema***

Sends the schema of the companion response to the model as a provider option - response_format
for openai and mistral, output_config for anthropic - so that the model is held to it by the
provider.

Set this to false for a deployment whose LLM gateway rejects structured output; some proxies
forbid it for anthropic models. The schema is then spelled out in the system message instead,
which costs a few more tokens per call and is only as reliable as the model. Ollama is
unaffected either way, its native format is limited to "json" and never carries the schema.


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | boolean |
| Environment | EXPLORE_LLM_STRUCTURED_OUTPUT_NATIVE_SCHEMA |

## Companion

The cmem companion.

The previous companion, configured under `spring.ai`, still runs beside it; a workspace shows it
instead with the feature flag `companion1`. This one uses its own API below
`<API_PREFIX>/api/companion/interactive` for the chat and `<API_PREFIX>/api/companion/manage` for
the management, its own websocket destination and its own data model. It shares no configuration
with the previous companion but the switch.

Who may use it is decided by the
`https://vocab.eccenca.com/auth/Action/Explore-Companion-Use` action.


***Property: companion.enabled***

Whether the companion answers requests. Unset, it follows `spring.ai.chat.client.enabled`, the
switch of the current companion, so the `llm-disabled` profile turns both off. Switched off,
every companion endpoint answers 503 except the settings, which report it.


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | boolean |
| Environment | COMPANION_ENABLED |

### Companion catalog


***Property: companion.catalog.main-graph***

IRI of the main companion catalog graph. Additional catalogs are owl:imported into it.


| Category | Value |
|--- | ---: |
| Default | <https://ns.eccenca.com/data/companion/> |
| Required | false |
| Valid values | string |
| Environment | COMPANION_CATALOG_MAIN_GRAPH |

### Conversation storage

Where the conversations are kept: their messages, the files a user attached to them and what
each turn cost.


***Property: companion.storage.type***

Which backend keeps the conversations. JDBC writes them into the database configured under
`spring.datasource`, in tables of their own beside the ones of the chat memory. HSQLDB,
PostgreSQL, MySQL/MariaDB and Microsoft SQL Server are supported; the tables are created on
startup. Note that the default `spring.datasource.url` is an in-memory database, so the
conversations are lost on restart unless a persistent database is configured there.
FILE writes one directory per conversation, holding its conversation.json and one file per
message list, into `directory`.


| Category | Value |
|--- | ---: |
| Default | JDBC |
| Required | false |
| Valid values | JDBC, FILE |
| Environment | COMPANION_STORAGE_TYPE |

***Property: companion.storage.directory***

The directory the FILE backend writes into; JDBC does not use it. A relative path is
resolved against the working directory of the application, which is `/data` in the
container - so the default lands in `/data/companion`, beside the log directory.
Bind-mount it to keep the conversations across a container rebuild; without a mount they
are gone with the container.
The directory is created if it does not exist, and the path it resolved to is logged at
startup. A temp folder (java.io.tmpdir) is created and used instead, and removed again on
shutdown, if this is set to empty.


| Category | Value |
|--- | ---: |
| Default | companion |
| Required | false |
| Valid values | string (file path) |
| Environment | COMPANION_STORAGE_DIRECTORY |

What a restore of a companion backup accepts. The upload itself is limited by
`spring.servlet.multipart`, which bounds the compressed archive; these bound what it unpacks
to. A restore never unpacks to disk: it reads the archive twice, once to check it and once to
write it, and holds one conversation in memory at a time.


***Property: companion.storage.backup.max-conversation-size***

How large one conversation of a backup may unpack to, attachments included. This bounds
memory: reading one takes about three to four times its unpacked size.


| Category | Value |
|--- | ---: |
| Default | 256MB |
| Required | false |
| Valid values | data size, e.g. 256MB |
| Environment | COMPANION_STORAGE_BACKUP_MAX_CONVERSATION_SIZE |

***Property: companion.storage.backup.max-unpacked-size***

How large a whole backup may unpack to. This bounds the time a restore takes.


| Category | Value |
|--- | ---: |
| Default | 16GB |
| Required | false |
| Valid values | data size, e.g. 16GB |
| Environment | COMPANION_STORAGE_BACKUP_MAX_UNPACKED_SIZE |

***Property: companion.storage.migrate-on-startup***

Whether to bring all stored conversations to the storage version of this release during
startup, before requests are taken. Off by default: reading migrates old data on the fly,
and an operator checks and migrates explicitly with GET and POST
/api/admin/companion/migration. A migration that fails is logged and does not stop the
start; nothing is changed unless every conversation can be migrated.


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | true, false |
| Environment | COMPANION_STORAGE_MIGRATE_ON_STARTUP |

### Conversation workers

The threads that run the conversations. A conversation never uses more than one of them at a
time, and a worker spends most of its time waiting for a model or a tool, so the pool can be
well above the number of cores.


***Property: companion.workers.pool-size***

How many conversations may be worked on at the same time.

| Category | Value |
|--- | ---: |
| Default | 8 |
| Required | false |
| Valid values | string |
| Environment | COMPANION_WORKERS_POOL_SIZE |

***Property: companion.workers.shutdown-timeout-seconds***

How long to wait on shutdown for the steps that are still running. Steps still running
afterwards are interrupted, so that a model call that hangs cannot hold the shutdown open.


| Category | Value |
|--- | ---: |
| Default | 30 |
| Required | false |
| Valid values | string |
| Environment | COMPANION_WORKERS_SHUTDOWN_TIMEOUT_SECONDS |

### Chat model providers

Settings per chat model provider, keyed by the provider name, for example `openai` or
`openrouter`. How to reach a provider is configured under `spring.ai` and shared with the
previous companion; only what is specific to this one is configured here.


One entry per provider. The key is the same name `spring.ai.model.chat` uses.


***Property: companion.providers.openrouter.allowed-models***

Which models of this provider a named model may reference, as glob patterns, for example
`openai/gpt-5*`. A single `*` allows every model the provider offers.


| Category | Value |
|--- | ---: |
| Default | [*] |
| Required | false |
| Valid values | string |
| Environment | COMPANION_PROVIDERS_OPENROUTER_ALLOWED_MODELS |

How many tokens a model of this provider accepts, keyed by model name. Only needed because
the providers do not agree on whether they say: OpenRouter reports it, the others do not.
A named model in the catalog that states its own window wins over this; this exists so that
an installation can set it once for every model of a provider rather than on each of them.
For instance:
  companion.providers.anthropic.context-windows.claude-sonnet-5-5=1000000


***Property: companion.providers.openrouter.default-context-window***

The window to assume for a model of this provider that neither the catalog nor
`context-windows` names. Empty, and therefore off: a conversation whose window is unknown is
never summarized on its own, which is the safe default - compacting against a guessed window
throws away history for no reason.


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | positive integer - empty to never compact automatically |
| Environment | COMPANION_PROVIDERS_OPENROUTER_DEFAULT_CONTEXT_WINDOW |

The tools this provider runs itself, keyed by their plain name. The only one so far is
`websearch`, which OpenRouter and Anthropic can serve and the other providers cannot.
Absent by default: a search reaches outside this system and the provider bills every call.
The domain and max-uses settings are honoured by Anthropic; OpenRouter honours only
`enabled` for now. This is the one switch - a web-search-tool arriving over spring.ai is
overridden by it.
For instance:
  companion.providers.anthropic.tools.websearch.enabled=true
  companion.providers.anthropic.tools.websearch.max-uses=5
  companion.providers.anthropic.tools.websearch.allowed-domains[0]=docs.eccenca.com


### MCP server policies

What the companion may do with the MCP servers, keyed by the name their connection is
configured under spring.ai.mcp.client. Two decisions per server:

  .trusted       Whether the tool annotations of that server are believed. A trusted server
                 decides for itself which of its tools count as read-only, and a tool it calls
                 read-only runs without asking the user. An untrusted one is read by the MCP
                 defaults instead - every tool counts as changing data and as reaching outside
                 this system - so all of its tools stop for a confirmation. CMEM components
                 (companion.mcp.cmem) default to true, external servers
                 (companion.mcp.external) to false.
  .allowed-tools Which tools of that server exist here at all. A list of filters, each with
                 name patterns and annotation constraints that must agree; several filters are
                 alternatives. Patterns match the tool names as that server gives them, without
                 the connection prefix. Empty means all of them.

A policy naming a connection that does not exist is warned about at startup. For instance:
  companion.mcp.cmem.build.allowed-tools[0].pattern[0]=project_*
  companion.mcp.external.time.trusted=true
  companion.mcp.external.time.allowed-tools[0].annotations.read-only-hint=true


***Property: companion.mcp.cmem***


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | COMPANION_MCP_CMEM |

***Property: companion.mcp.external***


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | COMPANION_MCP_EXTERNAL |

***Property: management.info.env.enabled***


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_INFO_ENV_ENABLED |

***Property: management.endpoints.web.base-path***


| Category | Value |
|--- | ---: |
| Default | /dataplatform/actuator |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_ENDPOINTS_WEB_BASE_PATH |

***Property: management.endpoints.web.exposure.include***


| Category | Value |
|--- | ---: |
| Default | * |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_ENDPOINTS_WEB_EXPOSURE_INCLUDE |

***Property: management.endpoints.enabled-by-default***


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_ENDPOINTS_ENABLED_BY_DEFAULT |

***Property: management.endpoint.health.enabled***


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_ENDPOINT_HEALTH_ENABLED |

***Property: management.endpoint.health.show-details***


| Category | Value |
|--- | ---: |
| Default | when_authorized |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_ENDPOINT_HEALTH_SHOW_DETAILS |

***Property: management.endpoint.info.enabled***


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_ENDPOINT_INFO_ENABLED |

***Property: management.health.diskspace.enabled***


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_HEALTH_DISKSPACE_ENABLED |

***Property: management.health.livenessstate.enabled***


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_HEALTH_LIVENESSSTATE_ENABLED |

***Property: management.health.readinessstate.enabled***


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_HEALTH_READINESSSTATE_ENABLED |

***Property: management.health.sparql.enabled***


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_HEALTH_SPARQL_ENABLED |

***Property: management.health.sparql.fixedDelayInMilliseconds***


| Category | Value |
|--- | ---: |
| Default | 5000 |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_HEALTH_SPARQL_FIXEDDELAYINMILLISECONDS |

***Property: management.health.sparql.timeoutInMilliseconds***


| Category | Value |
|--- | ---: |
| Default | 5000 |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_HEALTH_SPARQL_TIMEOUTINMILLISECONDS |

***Property: management.influx.metrics.export.enabled***


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_INFLUX_METRICS_EXPORT_ENABLED |

Activate [Micrometer Tracing capability](https://docs.micrometer.io/micrometer/reference/) with [Brave](https://github.com/openzipkin/brave).

***Property: management.tracing.enabled***

Whether tracing is enabled. If not then IDs for i.e. queries are generated via UUID mechanism.

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | MANAGEMENT_TRACING_ENABLED |

## OpenAPI Specification and Swagger UI

You can activate endpoints to expose an OpenAPI compliant specification of the available DataPlatform APIs. Developers can make use of this information to understand the API and to bootstrap client integration code.

The servers URLs can be customized by setting the environment variable OPENAPI_SERVER_URLS on the machine or in the docker container that runs DataManager:

```bash
export OPENAPI_SERVER_URLS="https://my-custom.domain.com:443/dataplatform"
```

Configuration example:

```yaml
springdoc:
  swagger-ui:
   enabled: true
  api-docs:
   enabled: true
```


***Property: springdoc.api-docs.enabled***

Use this property to enable and expose endpoint that provide the OpenAPI compliant specification of the DataPlatform APIs. The following endpoints will become available when this option is set to true:

- <DATA_PLATFORM_URI>/v3/api-docs
- <DATA_PLATFORM_URI>/v3/api-docs.yaml
- <DATA_PLATFORM_URI>/v3/api-docs/swagger-config


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | boolean |
| Environment | SPRINGDOC_API_DOCS_ENABLED |

***Property: springdoc.swagger-ui.enabled***

Use this property to enable and expose a Swagger UI browser interface that can be used to explore and interact with the APIs. The following endpoints will become available when this option is set to true:

- <DATA_PLATFORM_URI>/swagger-ui.html


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | boolean |
| Environment | SPRINGDOC_SWAGGER_UI_ENABLED |

## Cross-origin resource sharing (CORS)

DataPlatform supports Cross-origin resource sharing (CORS).

Configuration example:

```yaml
http:
  cors:
    allowedOrigins:
    - http://example.org
    - https://example.com
```


***Property: http.cors.allowedOrigins***

Use this property to define the list of allowed origins. The values must be either specific origins, e.g. <http://example.org>, or * for all origins.

| Category | Value |
|--- | ---: |
| Default | [*] |
| Required | false |
| Valid values | list of strings |
| Environment | HTTP_CORS_ALLOWEDORIGINS |

***Property: http.cors.allowedMethods***

Use this property to define the list of allowed HTTP methods. The special value * allows all methods.

| Category | Value |
|--- | ---: |
| Default | [OPTIONS, HEAD, GET, POST, PUT, DELETE, PATCH] |
| Required | false |
| Valid values | list of strings (of OPTIONS, HEAD, GET, POST,  PUT, DELETE, PATCH) |
| Environment | HTTP_CORS_ALLOWEDMETHODS |

***Property: http.cors.allowedHeaders***

Use this property to define the list of allowed HTTP headers. The special value * may be used to allow all headers.

| Category | Value |
|--- | ---: |
| Default | [Authorization, X-Requested-With, Content-Type, Content-Length, ETag, mcp-protocol-version, mcp-session-id] |
| Required | false |
| Valid values | list of strings |
| Environment | HTTP_CORS_ALLOWEDHEADERS |

***Property: http.cors.exposedHeaders***

Use this property to define the list of headers that an actual response might have and can be exposed.

| Category | Value |
|--- | ---: |
| Default | [WWW-Authenticate, Link, ETag, mcp-session-id] |
| Required | false |
| Valid values | list of strings |
| Environment | HTTP_CORS_EXPOSEDHEADERS |

***Property: http.cors.allowCredentials***

Use this property to define whether the browser should send credentials, such as cookies along with cross domain requests.

| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | boolean |
| Environment | HTTP_CORS_ALLOWCREDENTIALS |

***Property: http.cors.maxAge***

Use this property to define how long in seconds the response from a pre-flight request can be cached by clients.

| Category | Value |
|--- | ---: |
| Default | 3600 |
| Required | false |
| Valid values | non-negative integer |
| Environment | HTTP_CORS_MAXAGE |

## HTTP client settings

Java 11 HTTP client settings for HTTP access to the backend store.


***Property: httpclient.connectionPoolSize***

The maximum number of connections to keep in the HTTP/1.1 keep alive cache. A value of 0 means that the cache is unbounded

| Category | Value |
|--- | ---: |
| Default | 200 |
| Required | false |
| Valid values | string |
| Environment | HTTPCLIENT_CONNECTIONPOOLSIZE |

***Property: httpclient.keepalive.timeout***

The number of seconds to keep idle HTTP/1.1 connections alive in the keep alive cache

| Category | Value |
|--- | ---: |
| Default | 1200 |
| Required | false |
| Valid values | string |
| Environment | HTTPCLIENT_KEEPALIVE_TIMEOUT |

## Authorization

DataPlatform supports authorization of RDF named graphs and actions. Authorization for clients and/or users is specified by the access conditions model which is described in section Access conditions. You can configure root access for a specific group of users who are given unrestricted access regardless of the defined access conditions. Refer to section Root Access for more information.

***Property: authorization.rootAccess***

Use this property to enable or disable root access.
DataPlatform allows root access for a specific administrator group (see property authorization.abox.adminGroup). You can toggle root access using the property authorization.rootAccess. Regardless of the access conditions declared in the access conditions model (see Access conditions), all members of the administrator group are permitted to read and write all graphs of all endpoints and are allowed to perform all actions.

For example, the following configuration grants root access to any user in the group admins:

```yaml
authorization:
  rootAccess: true
  abox:
    adminGroup: admins
```


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | boolean |
| Environment | AUTHORIZATION_ROOTACCESS |

Use the following configuration options to specify options for collecting user information

***Property: authorization.userInfoGraph.active***

Use this property to enable/disable collection of user information of logged-in users

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | AUTHORIZATION_USERINFOGRAPH_ACTIVE |

***Property: authorization.userInfoGraph.ignored-account-names***

Logins of the following account names are not collected

| Category | Value |
|--- | ---: |
| Default | [service-account-cmem-service-account] |
| Required | false |
| Valid values | string |
| Environment | AUTHORIZATION_USERINFOGRAPH_IGNORED_ACCOUNT_NAMES |

Use the following configuration options to specify values used by DataPlatform when working with RDF data, such as default URIs and prefixes.

***Property: authorization.abox.adminGroup***

Use this property to configure the group that gets root access if enabled (see section Root access).

| Category | Value |
|--- | ---: |
| Default | elds-admins |
| Required | false |
| Valid values | string |
| Environment | AUTHORIZATION_ABOX_ADMINGROUP |

***Property: authorization.abox.publicGroup***

Use this property to configure the URI of the public user group (see section Public access).
**Note:** If you change this property, you also need to change existing URI descriptions and existing access conditions.


| Category | Value |
|--- | ---: |
| Default | <https://vocab.eccenca.com/auth/PublicGroup> |
| Required | false |
| Valid values | string |
| Environment | AUTHORIZATION_ABOX_PUBLICGROUP |

***Property: authorization.abox.anonymousUser***

Use this property to configure the URI of the public user (see section Public access).
**Note:** If you change this property, you also need to change existing URI descriptions and existing access conditions.


| Category | Value |
|--- | ---: |
| Default | <https://vocab.eccenca.com/auth/AnonymousUser> |
| Required | false |
| Valid values | string |
| Environment | AUTHORIZATION_ABOX_ANONYMOUSUSER |

### Access conditions

**IMPORTANT:** The following properties are deprecated and have no function anymore!


***Property: authorization.abox.accessConditions.url***

**Deprecation:** Use this property to set the URL of the access conditions model file. This can be either a remote (<http://>...) or a local (file:...) .rdf file. Refer to section Access conditions for more information on the access conditions model.


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | AUTHORIZATION_ABOX_ACCESSCONDITIONS_URL |

***Property: authorization.abox.accessConditions.graph***

**Deprecation:** Use this property to set the graph containing the access conditions model.
**Note:** If you change this property, you also need to change the corresponding shape definitions for access conditions (more precisely, the UI SPARQL queries).


| Category | Value |
|--- | ---: |
| Default | <https://ns.eccenca.com/data/ac/> |
| Required | false |
| Valid values | string |
| Conflicts with | url |
| Environment | AUTHORIZATION_ABOX_ACCESSCONDITIONS_GRAPH |

## SPARQL endpoints

SPARQL endpoints declare how DataPlatform connects to a SPARQL-capable store or service. This includes stores that are capable of reading and writing RDF such as Virtuoso as well as read-only services like remote SPARQL HTTP endpoints (e.g. DBpedia).

With the default configuration, DataPlatform uses an in-memory database. This means, that no persistent storage is available, unless a store supporting data persistence is configured.

The following example showcases a setup in which for each Resource all rdfs:label, Literals with language es, then en and in the end those without a language are evaluated.
If nothing matches here, skos:prefLabel is examined in the same way

```yaml
proxy:
  endpointIds:
    - my_graphdb
  labelProperties:
    - "http://www.w3.org/2000/01/rdf-schema#label"
    - "http://www.w3.org/2004/02/skos/core#prefLabel"
  languagePreferences:
    - "es"
    - "en"
    - ""
```


***Property: proxy.defaultBaseIri***

Base IRI for this Corporate Memory instance. If not set falls back to environment variable DEPLOY_BASE_URL, further fallback to <https://fallback.eccenca.com/>

| Category | Value |
|--- | ---: |
| Default | <https://fallback.eccenca.com/> |
| Required | false |
| Valid values | URI |
| Environment | PROXY_DEFAULTBASEIRI |

***Property: proxy.labelProperties***

Use this property to specify which RDF properties should be used to provide label values when matching IRIs against a search term during rewriting SELECT-queries.
The list is also used to resolve the displayed title of a resource and to build the full text search index.
The order is the precedence order: a property earlier in the list wins over a later one, before language preferences are considered.
**Note:** This configuration property affects modification of SELECT-queries for search triggered by the search-string query parameter. Results of SELECT-queries when the resolveLabels property is set to LABELS


| Category | Value |
|--- | ---: |
| Default | [<http://www.w3.org/2004/02/skos/core#prefLabel>, <http://www.w3.org/2000/01/rdf-schema#label>, <http://purl.org/dc/terms/title>, <http://www.w3.org/ns/shacl#name>, <http://www.w3.org/2004/02/skos/core#notation>] |
| Required | false |
| Valid values | list of Properties |
| Environment | PROXY_LABELPROPERTIES |

***Property: proxy.descriptionProperties***

Use this property to specify which RDF properties should be used to provide description values when matching IRIs against a search term during rewriting SELECT-queries.
**Note:** This configuration property affects modification of SELECT-queries for search triggered by the search-string query parameter. Results of SELECT-queries when the resolveLabels property is set to LABELS


| Category | Value |
|--- | ---: |
| Default | [<http://www.w3.org/2004/02/skos/core#definition>, <http://purl.org/dc/terms/description>, <http://www.w3.org/2000/01/rdf-schema#comment>] |
| Required | false |
| Valid values | list of Properties |
| Environment | PROXY_DESCRIPTIONPROPERTIES |

***Property: proxy.languagePreferences***

Specifies base language preferences for this instance.

**Note:** This configuration property affects results of SELECT-queries when the resolveLabels property is set to LABELS.


| Category | Value |
|--- | ---: |
| Default | [en, , de, fr] |
| Required | false |
| Valid values | string |
| Environment | PROXY_LANGUAGEPREFERENCES |

***Property: proxy.languagePreferencesAnyLangFallback***

Allows the fallback to ignoring the languagePreferences, in case none of the configured match the data.

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | PROXY_LANGUAGEPREFERENCESANYLANGFALLBACK |

***Property: proxy.maxCBDDepth***

The Concise Boundary Description is used for viewing and editing resoures.
By default up to a max of 5 Blank nodes are traversed for calculation.
Increasing the max fetch will support deeper constructs, but will also add to loading time.


| Category | Value |
|--- | ---: |
| Default | 5 |
| Required | false |
| Valid values | string |
| Environment | PROXY_MAXCBDDEPTH |

***Property: proxy.maxCBDStatements***

The max amount of statements which the Concise Bound Description can contain.
(S)CBDs surpassing this will not load but return an error


| Category | Value |
|--- | ---: |
| Default | 1000000 |
| Required | false |
| Valid values | string |
| Environment | PROXY_MAXCBDSTATEMENTS |

***Property: proxy.cbdChangeVersioning***

Determines whether the changes on CBDs are added to the graph versioning which exists for
SHACL-based changes.


| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | PROXY_CBDCHANGEVERSIONING |

***Property: proxy.shapedMaxValueCount***

Maximum Values for shaped Resources
When a resource is shaped by shacl forms, *shapedMaxValueCount* limits the number of values
returned per `shacl:PropertyShape`. The default needs to be larger than the DataManager setting for
for 'propertyLimit', which is up to 25. Changing this value allows custom
endpoints to fetch more data. Increasing this value will increase response time


| Category | Value |
|--- | ---: |
| Default | 26 |
| Required | false |
| Valid values | string |
| Environment | PROXY_SHAPEDMAXVALUECOUNT |

***Property: proxy.staleCacheExpiration***

Stale Cache Expiration - Stale Caches in DataPlatform have a default expiration time which can be set

| Category | Value |
|--- | ---: |
| Default | P2D |
| Required | false |
| Valid values | ISO 8601 duration format string i.e. PT30M, P1D |
| Environment | PROXY_STALECACHEEXPIRATION |

***Property: proxy.cacheExpiration***

Cache Expiration - Caches in DataPlatform have a default expiration time which can be set

| Category | Value |
|--- | ---: |
| Default | PT30M |
| Required | false |
| Valid values | ISO 8601 duration format string i.e. PT30M, P1D |
| Environment | PROXY_CACHEEXPIRATION |

***Property: proxy.cacheSelectiveInvalidation***

Indicates whether the DataPlatform caches should selectively invalidate based upon the result of the done operations (insofar as determinable) or not

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | boolean |
| Environment | PROXY_CACHESELECTIVEINVALIDATION |

***Property: proxy.serviceClausesEnabled***

Allows SPARQL queries and updates to contain SERVICE clauses. A SERVICE clause is evaluated by the store outside the graph access conditions.

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | boolean |
| Environment | PROXY_SERVICECLAUSESENABLED |

***Property: proxy.queryMonitorMaxMemoryInMb***

Maximum amount of memory entries in the query monitor can take up.

| Category | Value |
|--- | ---: |
| Default | 30 |
| Required | false |
| Valid values | Value in MB |
| Environment | PROXY_QUERYMONITORMAXMEMORYINMB |

***Property: proxy.shaclBatchResultsMemoryBoundaryInMb***

Maximum amount of memory entries for shacl batch validation results can take up.

| Category | Value |
|--- | ---: |
| Default | 100 |
| Required | false |
| Valid values | Value in MB |
| Environment | PROXY_SHACLBATCHRESULTSMEMORYBOUNDARYINMB |

***Property: proxy.shaclBatchStateExpiration***

SHACL Batch Validation State Expiration - The state of a shacl batch validation run, which holds all validation results of that run, is removed this duration after the run has finished. Runs which have not finished are never removed.

| Category | Value |
|--- | ---: |
| Default | PT1H |
| Required | false |
| Valid values | ISO 8601 duration format string i.e. PT30M, P1D |
| Environment | PROXY_SHACLBATCHSTATEEXPIRATION |

***Property: proxy.fetchValuesStrategy***

Value Fetch Strategy
Determines how the Knowledge Graph is walked for values for specific resources.
Used for resolving titles & comments and loading shaped resources.

- RESOURCE_IN_VALUES uses a SPARQL `VALUES (?resource ) { (:resource1)(:resource2)}`
- FILTER_ONLY Uses SPARQL uses a SPARQL `FILTER (?resource in (:resource1, :resource2))`


| Category | Value |
|--- | ---: |
| Default | RESOURCE_IN_VALUES |
| Required | false |
| Valid values | RESOURCE_IN_VALUES, FILTER_ONLY |
| Environment | PROXY_FETCHVALUESSTRATEGY |

***Property: proxy.gspUploadGzipContentLimit***

The limit of data for the GSP zip-bomb check in bytes. If this limit is exceeded the upload is aborted

| Category | Value |
|--- | ---: |
| Default | 5368709120 |
| Required | false |
| Valid values | string |
| Environment | PROXY_GSPUPLOADGZIPCONTENTLIMIT |

***Property: proxy.gspPrettyTurtlePrintSizeLimit***

The limit of data in bytes for the turtle pretty print GSP option. That amount of data is loaded into memory. On exceeding it the graph download is aborted.

| Category | Value |
|--- | ---: |
| Default | 1073741824 |
| Required | false |
| Valid values | string |
| Environment | PROXY_GSPPRETTYTURTLEPRINTSIZELIMIT |

***Property: proxy.proxy-sparql-streaming-format***

The format in which internally SPARQL results are fetched from the store. For streaming either JSON or XML

| Category | Value |
|--- | ---: |
| Default | xml |
| Required | false |
| Valid values | JSON,XML |
| Environment | PROXY_PROXY_SPARQL_STREAMING_FORMAT |

***Property: semspect.enabled***

Activates / Deactivates semspect integration feature

| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | boolean |
| Environment | SEMSPECT_ENABLED |

## Application logging

By default, DataPlatform only logs to the console. You can change the log level or configure logging into a file.

There are multiple levels of logging you can choose from that are explained in the table below.

Available log levels are: TRACE, DEBUG, INFO, WARN, ERROR, FATAL and OFF.
The default root log level is WARN.
It is also possible to set the log level per package.
Per default only console output is activated. To enable file output,
specify a log file (auto-rotating, 10Mb file size).
Possible log settings for specific modules:
Query Logging: com.eccenca.elds.backend.sparql.query.logging: DEBUG

The levels can also be configured on runtime via the loggers HTTP endpoint as described in section Application loggers of the Developer Manual.

```yaml
logging:
  level:
    root: WARN
    com.eccenca.elds.backend: DEBUG
    org.springframework: INFO
  file: /var/logs/dataplatform.log
```


Use these properties to specify where you want to store your logging file. Specifying a file leads to both, logging to standard output and the file.
File output creates an auto-rotating file with 10 MB file size each.


***Property: logging.file.name***

Log file name (for instance, `myapp.log`). Names can be an exact location or relative to the current directory.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string (file name) - empty to disable file output |
| Environment | LOGGING_FILE_NAME |

***Property: logging.file.path***

Location of the log file. For instance, `/var/log`.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string (file path) - empty to disable file output |
| Environment | LOGGING_FILE_PATH |

***Property: logging.config***

Logging for DataPlatform can also be configured with Logback, which, for example, allows a more granular control on file rolling strategies. For further information on configuration options, refer to the Logback’s Configuration manual section and the Spring Boot’s Configure Logback for Logging manual section.

Use this property to specify where the Logback configuration is located.

```yaml
logging:
  configuration: ELDS_HOME/etc/dataplatform/logback.xml
```


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string (file path) |
| Environment | LOGGING_CONFIG |

***Property: logging.level.audit***


| Category | Value |
|--- | ---: |
| Default | INFO |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_AUDIT |

***Property: logging.level.com.eccenca.elds.backend***


| Category | Value |
|--- | ---: |
| Default | INFO |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_COM_ECCENCA_ELDS_BACKEND |

***Property: logging.level.org.springframework***


| Category | Value |
|--- | ---: |
| Default | WARN |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_ORG_SPRINGFRAMEWORK |

***Property: logging.level.com.eccenca.elds.backend.webapp.web.filter.SimpleCorsFilter***


| Category | Value |
|--- | ---: |
| Default | WARN |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_COM_ECCENCA_ELDS_BACKEND_WEBAPP_WEB_FILTER_SIMPLECORSFILTER |

***Property: logging.level.com.eccenca.elds.backend.webapp.web.GlobalControllerExceptionHandler***


| Category | Value |
|--- | ---: |
| Default | TRACE |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_COM_ECCENCA_ELDS_BACKEND_WEBAPP_WEB_GLOBALCONTROLLEREXCEPTIONHANDLER |

***Property: logging.level.com.eccenca.elds.backend.cache.logging***


| Category | Value |
|--- | ---: |
| Default | WARN |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_COM_ECCENCA_ELDS_BACKEND_CACHE_LOGGING |

***Property: logging.level.org.hibernate.search.backend.lucene.impl***


| Category | Value |
|--- | ---: |
| Default | ERROR |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_ORG_HIBERNATE_SEARCH_BACKEND_LUCENE_IMPL |

***Property: logging.level.org.apache.lucene.internal.vectorization***


| Category | Value |
|--- | ---: |
| Default | ERROR |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_ORG_APACHE_LUCENE_INTERNAL_VECTORIZATION |

***Property: logging.level.org.infinispan.commons.marshall.JavaSerializationMarshaller***


| Category | Value |
|--- | ---: |
| Default | ERROR |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_ORG_INFINISPAN_COMMONS_MARSHALL_JAVASERIALIZATIONMARSHALLER |

***Property: logging.level.org.springframework.ai.mcp.annotation.provider.sampling.SyncMcpSamplingProvider***


| Category | Value |
|--- | ---: |
| Default | ERROR |
| Required | false |
| Valid values | string |
| Environment | LOGGING_LEVEL_ORG_SPRINGFRAMEWORK_AI_MCP_ANNOTATION_PROVIDER_SAMPLING_SYNCMCPSAMPLINGPROVIDER |

## In-memory log buffer and log retrieval API

DataPlatform can keep the most recent log lines in a bounded in-memory ring buffer, so that an
administrator can retrieve them over the HTTP API without access to the container or cluster.
This is meant for answering "why did the action I just performed fail?".

The buffer is attached to the root logger programmatically and therefore also works when logging
is configured with an external Logback configuration via `logging.config`.

Retrieve the most recent lines from `<DATA_PLATFORM_URI>/api/admin/logs`, and poll for new ones by
passing the `lastSequence` of the previous response as the `since` parameter.

Every response carries an `X-Request-Id` header, and a failed request repeats that value as `requestId`
in its problem detail. Passing it to the `requestId` parameter returns the lines belonging to that one
request. The same value appears as `traceId` on the entries of the query monitor, so the queries a
request ran can be cross-referenced.

**Note:** the request id only reaches the thread handling the request. Work handed to a thread pool, such
as uploads, backup and restore or SHACL validation, logs without a request id and is not returned by that
filter. Use `since` and `contains` to find those lines.

**Note:** log lines can contain query bodies, exception details and other operational data of all
users of the system. The endpoints require the `eccauthaction:LogRetrieval` action, which is
covered by administrative access. Capturing is enabled by default, set `log-buffer.enabled` to
`false` to switch it off entirely. In a deployment with several instances, each instance keeps its
own buffer and answers only with its own lines.

```yaml
log-buffer:
  enabled: true
  capacity: 5000
  level: INFO
```


***Property: log-buffer.enabled***

Use this property to enable capturing of log lines into the in-memory buffer. While disabled, nothing is captured and the log retrieval API answers with HTTP 503.

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | boolean |
| Environment | LOG_BUFFER_ENABLED |

***Property: log-buffer.capacity***

Use this property to specify how many log lines are retained at most. The oldest line is dropped when a new one arrives and the buffer is full.

Together with `max-message-chars` this bounds the memory the buffer uses: at most this many lines, each of a known maximum size.


| Category | Value |
|--- | ---: |
| Default | 2000 |
| Required | false |
| Valid values | integer (number of lines) |
| Environment | LOG_BUFFER_CAPACITY |

***Property: log-buffer.level***

Use this property to specify the minimum level a log line needs to be captured with.

This threshold is applied in addition to the levels under `logging.level`, so raising a logger to DEBUG at runtime does not fill the buffer with debug output unless this property is lowered as well.


| Category | Value |
|--- | ---: |
| Default | INFO |
| Required | false |
| Valid values | TRACE, DEBUG, INFO, WARN, ERROR |
| Environment | LOG_BUFFER_LEVEL |

***Property: log-buffer.max-message-chars***

Use this property to limit the length of a single captured message. Longer messages are truncated. The same limit is applied to the rendered stack trace of a captured exception.

| Category | Value |
|--- | ---: |
| Default | 4096 |
| Required | false |
| Valid values | integer (characters) |
| Environment | LOG_BUFFER_MAX_MESSAGE_CHARS |

***Property: log-buffer.max-stack-frames***

Use this property to limit how many stack frames are retained per captured exception.

| Category | Value |
|--- | ---: |
| Default | 30 |
| Required | false |
| Valid values | integer (number of frames) |
| Environment | LOG_BUFFER_MAX_STACK_FRAMES |

***Property: log-buffer.excluded-loggers***

Use this property to specify loggers that are never captured.

Lines of these loggers are dropped before they enter the buffer and can therefore never be returned by the log retrieval API. The default value excludes the audit trail, which records the graph access of all users, and the LLM wire logging, whose headers contain the provider API key.

Note that SPARQL query logging is **not** excluded: it is switched on deliberately in order to read the queries, and this API is a convenient place to read them.


| Category | Value |
|--- | ---: |
| Default | [audit, com.eccenca.elds.backend.webapp.app.companion.wirelog] |
| Required | false |
| Valid values | List of logger names |
| Environment | LOG_BUFFER_EXCLUDED_LOGGERS |

***Property: log-buffer.request-id-mdc-key***

Use this property to specify the MDC key the correlation id of the current request is published under.

DataPlatform publishes it under `requestId` and returns the same value in the `X-Request-Id` response header, so this normally needs no changing. Only a deployment whose own Logback configuration uses a different key needs to point the log buffer at it here.

**Note:** the correlation id only reaches the thread handling the request. Work handed to a thread pool, such as uploads, backup and restore or SHACL validation, logs without a request id.


| Category | Value |
|--- | ---: |
| Default | requestId |
| Required | false |
| Valid values | string (MDC key) |
| Environment | LOG_BUFFER_REQUEST_ID_MDC_KEY |

***Property: log-buffer.api.default-limit***

Use this property to specify how many lines are returned when a request does not ask for a specific limit.

| Category | Value |
|--- | ---: |
| Default | 200 |
| Required | false |
| Valid values | integer (number of lines) |
| Environment | LOG_BUFFER_API_DEFAULT_LIMIT |

***Property: log-buffer.api.max-limit***

Use this property to specify the highest number of lines a single request may ask for.

| Category | Value |
|--- | ---: |
| Default | 2000 |
| Required | false |
| Valid values | integer (number of lines) |
| Environment | LOG_BUFFER_API_MAX_LIMIT |

## Audit trail logging

DataPlatform is able to log the access of each user to named graphs in form of an audit trail log under the logger name audit.

```yaml
auditTrail:
  enabled: true
  auditedGraphs:
  - "example.org/data"
  - "aksw.org"
```


***Property: audit-trail.enabled***

Use this property to enable logging of read and write access to every graph access. If auditTrail.auditedGraphs is specified, only those graphs are logged.
**Note:** If audit trail logging is enabled, RDF upload over the Graph Store Protocol interface is limited to triple formats. Any attempt to upload a quad format results in an HTTP 415 error.


| Category | Value |
|--- | ---: |
| Default | false |
| Required | false |
| Valid values | boolean |
| Environment | AUDIT_TRAIL_ENABLED |

***Property: audit-trail.auditedGraphs***

Use this property to specify graphs whose read and write access you want to be logged. Omit this value to log access to all graphs.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | List of graph IRIs |
| Environment | AUDIT_TRAIL_AUDITEDGRAPHS |

Limits the size of the query response

***Property: sparql.query.limit***


| Category | Value |
|--- | ---: |
| Default | 100000 |
| Required | false |
| Valid values | string |
| Environment | SPARQL_QUERY_LIMIT |

## Embedded Tomcat

The URL under which DataPlatform is accessible has the following form: PROTOCOL://HOST:PORT/CONTEXT_PATH
where:

    - PROTOCOL: http or https depending on SSL configuration (see section SSL support)
    - HOST: The hostname pointing to the server where DataPlatform is installed
    - PORT: The TCP port where the embedded server is available (see the property server.port)
    - CONTEXT_PATH: The context path under which DataPlatform is available (see the property server.servlet.contextPath)

```yaml
server:
  port: 9090
  servlet:
    contextPath: /dataplatform
```


***Property: server.port***

Use this property to set the TCP port where the embedded server is available.

| Category | Value |
|--- | ---: |
| Default | 9090 |
| Required | false |
| Valid values | integer |
| Environment | SERVER_PORT |

***Property: server.error.include-stacktrace***


| Category | Value |
|--- | ---: |
| Default | NEVER |
| Required | false |
| Valid values | string |
| Environment | SERVER_ERROR_INCLUDE_STACKTRACE |

***Property: server.servlet.contextPath***

Use this property to define the context path under which DataPlatform is available. If this property is provided, use a leading slash.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | SERVER_SERVLET_CONTEXTPATH |

Tomcat servlet settings

***Property: server.servlet.session.cookie.same-site***


| Category | Value |
|--- | ---: |
| Default | Lax |
| Required | false |
| Valid values | string |
| Environment | SERVER_SERVLET_SESSION_COOKIE_SAME_SITE |

### HTTPS support for standalone mode

If DataPlatform is executed in standalone mode (see Standalone), the embedded servlet container can be configured to support one-way (server certification) or two-way (server and client certification) SSL. A KeyStore is required for one-way SSL and both a KeyStore as well as a TrustStore are required for two-way SSL.

Refer to the Oracle documentation to see how to create KeyStore and TrustStore files.

Configuration example:

```yaml
server:
  ssl:
    key-store: ./key-store.jks
    key-store-password: jks-password
    client-auth: NEED
```


***Property: server.ssl.key-store***

Use this property to define the path to the KeyStore used for one-way or two-way SSL authentication.

In case of two-way authentication, a TrustStore must also be configured. This configuration must be provided as Java system properties either directly in the execution command or as part of the JAVA_TOOL_OPTIONS environment variable, e.g.:

```bash
JAVA_TOOL_OPTIONS=-Djavax.net.ssl.trustStore=path_to_trust_store.jks -Djavax.net.ssl.trustStorePassword=trust_store_password (ADD TO EXISTING JAVA_TOOL_OPTIONS)
```


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | SERVER_SSL_KEY_STORE |

***Property: server.ssl.key-store-password***

Use this property to set the password to unlock the KeyStore used for one-way or two-way SSL authentication.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | SERVER_SSL_KEY_STORE_PASSWORD |

***Property: server.ssl.client-auth***

Use this property to define the client identification policy.

If WANT is set, client identification is optional. If NEED is set, client identification is mandatory, so unauthenticated clients are refused.


| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | none, NEED, WANT |
| Environment | SERVER_SSL_CLIENT_AUTH |

### HTTPS support for proxy deployment

If DataPlatform is running behind a proxy server (e.g. Apache) then you must use all of the following properties to enforce HTTPS.

Configuration recommendation:

```yaml
  server:
    tomcat:
     remoteIpHeader: x-forwarded-for
     protocolHeader: x-forwarded-proto

    security:
      requireSsl: true
```

**Note:** This configuration recommendation provides settings for headers most commonly used by proxies. Make sure to add all three properties in order to enforce HTTPS.


***Property: server.tomcat.remoteIpHeader***

Use this property to set the request header which is required to identify the originating IP address of the client connecting to DataPlatform through an HTTP proxy.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | SERVER_TOMCAT_REMOTEIPHEADER |

***Property: server.tomcat.protocolHeader***

Use this property to set the request header which is required to identify the originating protocol of an HTTP request through an HTTP proxy.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | SERVER_TOMCAT_PROTOCOLHEADER |

***Property: server.tomcat.max-swallow-size***


| Category | Value |
|--- | ---: |
| Default | -1 |
| Required | false |
| Valid values | string |
| Environment | SERVER_TOMCAT_MAX_SWALLOW_SIZE |

## Scheduler for asynchronous operations

Schedulers Configuration (Thread Pools) for asynchronous operations like background file uploads

***Property: scheduler.bulkLoadPoolSize***

Bulk upload Pool Size - Limits how many (bulk/large) uploads via GSP / bulk load can be run in parallel in file upload.

| Category | Value |
|--- | ---: |
| Default | 1 |
| Required | false |
| Valid values | integer |
| Environment | SCHEDULER_BULKLOADPOOLSIZE |

***Property: scheduler.analyticalPoolSize***

Limits how many analytical requests can be run in parallel. Analytical requests can have longer runtimes than retrieval requests.

| Category | Value |
|--- | ---: |
| Default | 10 |
| Required | false |
| Valid values | integer |
| Environment | SCHEDULER_ANALYTICALPOOLSIZE |

***Property: scheduler.backgroundQueryPoolSize***

Limits how many background query requests can be run in parallel. This applies to scheduled processes which query the triple store

| Category | Value |
|--- | ---: |
| Default | 4 |
| Required | false |
| Valid values | integer |
| Environment | SCHEDULER_BACKGROUNDQUERYPOOLSIZE |

## Asynchronous file uploads

Files can be asynchronously uploaded to the backend store in multiple steps which include an analysis of the uploaded file.
Please s. API documentation under /api/upload/ for further information.


***Property: files.maxStorageSingleFileSizeMb***

Maximum size of one stored file (as uploaded i.e. can also be compressed size)
Value in Mb


| Category | Value |
|--- | ---: |
| Default | 3000 |
| Required | false |
| Valid values | string |
| Environment | FILES_MAXSTORAGESINGLEFILESIZEMB |

***Property: files.minStorageTempSpaceLeftMb***

Minimum storage space left on temp device of DataPlatform for file uploads
Value in Mb


| Category | Value |
|--- | ---: |
| Default | 3000 |
| Required | false |
| Valid values | string |
| Environment | FILES_MINSTORAGETEMPSPACELEFTMB |

***Property: files.maintenanceExpirationDuration***

Cron setting for housekeeping / maintenance job
Stored files and saved analysis will be deleted if older than maintenanceExpirationDuration


| Category | Value |
|--- | ---: |
| Default | P1D |
| Required | false |
| Valid values | string |
| Environment | FILES_MAINTENANCEEXPIRATIONDURATION |

***Property: files.storageDirectory***

A folder where the storage service places the files for later analysis and upload to the store. The folder is cleansed regularly. A temp folder (java.io.tmpdir) is created and used if not set.

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | false |
| Valid values | string |
| Environment | FILES_STORAGEDIRECTORY |

## Store configuration

Store properties for connecting to a triple store backend. Please see specific sections in documentation for each backend.

***Property: store.type***

One of the supported types of backends DataPlatform can connect to

| Category | Value |
|--- | ---: |
| Default | *none* |
| Required | true |
| Valid values | MEMORY, HTTP, GRAPHDB, VIRTUOSO, TENTRIS |
| Environment | STORE_TYPE |

***Property: store.owlImportsResolution***

Use this property to enable OWL imports resolution

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | STORE_OWLIMPORTSRESOLUTION |

***Property: store.searchRanking***

Use this property to enable ranking of results in sparql searches - mileage depends on store and quantity of data

| Category | Value |
|--- | ---: |
| Default | true |
| Required | false |
| Valid values | string |
| Environment | STORE_SEARCHRANKING |

***Property: store.authorization***

Strategies to realize authorization for an RDF endpoint

| Category | Value |
|--- | ---: |
| Default | none |
| Required | false |
| Valid values | NONE, REWRITE_FROM |
| Environment | STORE_AUTHORIZATION |

***Property: store.queryTimeoutGeneral***

Query timeout as duration which is active if no timeout in request has been set

| Category | Value |
|--- | ---: |
| Default | PT1H |
| Required | false |
| Valid values | ISO 8601 duration format |
| Environment | STORE_QUERYTIMEOUTGENERAL |
