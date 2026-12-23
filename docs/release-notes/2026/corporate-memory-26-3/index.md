---
status: new
tags:
    - ReleaseNote
---

# eccenca Corporate Memory 26.3.0

eccenca Corporate Memory 26.3 is the third major release in 2026.
It adds a management module for the agents of Companion and brings Companion to Build, introduces a change journal that records, reviews and reverts every change to a Build project, resolves version constraints between Marketplace packages and reports their update status, and opens the in-memory logs of the backends to administrators in Explore and cmemc.

The highlights of this release are:

- Explore: **Companion Management**
    ![26.3: Explore - Companion Management](26-3-explore-companion-management.png "26.3: Explore - Companion Management"){ class="bordered" width="20%" align=right }
    - The new **Companion management** module configures [Companion](../../../explore-and-author/companion/index.md) in the user interface.
        In the **Catalog** tab, administrators edit the agents, skills and named models of Companion, which are kept in a catalog graph.
        The **Agent network** tab shows how a request travels from an application view through routing, interactive and task agents back to the user.
        **Tools** lists the tools an agent can call, and **History** searches, exports, backs up and restores the conversations of all users.
    - Agents, skills and named models have identifiers in lower case letters, digits and single hyphens, such as `domain-expert`, and the MCP tools are named after their server, such as `cmem-explore--resource-read`.

- Build: **Companion in Build**
    ![26.3: Build - Companion](26-3-build-companion.png "26.3: Build - Companion"){ class="bordered" width="20%" align=right }
    - [Companion](../../../explore-and-author/companion/index.md) opens in Build and receives the context of the current project and view.
        Changes that an agent makes to Build artifacts take effect only after a user approves them.
        Companion shows the unreviewed changes of the conversation in the open project and links them to the change journal of the project.

- Build: **Change Journal**
    ![26.3: Build - Change Journal](26-3-build-change-journal.png "26.3: Build - Change Journal"){ class="bordered" width="20%" align=right }
    - Every Build project keeps a history of its changes, made through the user interface, the REST API or the MCP server.
        The new **Changes** view lists, searches and filters them, and reverts a change while the project state still allows it.
        Changes made by an agent count as unreviewed until a user reviews them.

- Marketplace: **Dependency Versions and Installed Packages**
    ![26.3: Marketplace - Installed Packages](26-3-marketplace-installed.png "26.3: Marketplace - Installed Packages"){ class="bordered" width="20%" align=right }
    - [Marketplace](../../../distribution/marketplace/index.md) packages declare version constraints on their dependencies, which every installation path honors.
        The new **Installed** tab of **Packages** reports where each installed package came from, whether it was installed directly or as a dependency, and whether an update is available, and **Upgrade all** installs the available updates.
        Project packages can ship Explore application views.

- Explore and cmemc: **Log Retrieval**
    ![26.3: Explore - Logs](26-3-explore-logs.png "26.3: Explore - Logs"){ class="bordered" width="20%" align=right }
    - Administrators read and filter the most recent log lines of Build and Explore in the **Logs** tab of [Platform management](../../../explore-and-author/platform-management/index.md), with `cmemc admin logs` or through a REST API.
        The lines are kept in an in-memory buffer, so no log file is needed.

    <div style="clear: right"></div>

This release delivers the following component versions:

- [eccenca Corporate Memory 26.3.0](#eccenca-corporate-memory-2630)
    - [eccenca DataIntegration v26.3.0](#eccenca-dataintegration-v2630)
    - [eccenca Explore v26.3.0](#eccenca-explore-v2630)
    - [eccenca Marketplace v26.3.3](#eccenca-marketplace-v2633)
    - [eccenca Corporate Memory Control (cmemc) v26.3.1](#eccenca-corporate-memory-control-cmemc-v2631)
    - eccenca Graph Insights v20.1.0-1
    - eccenca n8n Community Node v0.4.2
    - [Docker Orchestration v26.3.0](#docker-orchestration-v2630)
    - [Helm Chart v6.3.0](#helm-chart-v630)
    - [Migration Notes](#migration-notes)
        - [eccenca DataIntegration](#eccenca-dataintegration)
        - [eccenca Explore](#eccenca-explore)
        - [eccenca Marketplace](#eccenca-marketplace)
        - [cmemc](#cmemc)
        - [Docker Orchestration](#docker-orchestration)
        - [Helm Chart](#helm-chart)

We tested this release with the following dependency components:

- Ontotext GraphDB v11.5.3
- Keycloak v26.8.2

More detailed information for this release is provided in the next sections.

## eccenca DataIntegration v26.3.0

We are excited to announce the release of DataIntegration v26.3, which introduces a change journal for projects, sensitive variables, a log retrieval API for administrators, new operator options and a wide range of MCP server improvements.

**v26.3.0 of DataIntegration adds the following new features:**

- **Change journal:**
    - Every write a request makes to a project is recorded as a change that knows how to undo itself: task additions, updates and deletions, single mapping rules, project variables, tags and file resources, made through the user interface, the REST API or the MCP server.
        A workflow run is represented by its execution entry.
        The runs of other activities are not recorded yet.
    - Added a **Changes** view per project, reachable from the project view and the project menus.
        It lists the changes newest first, reverts a change while the project state still allows it, and explains the journal in a help dialog.
    - Each change describes what it did: the kind of task, renames, what a mapping rule maps, the values of non-sensitive variables, file sizes and nested rules.
        A new task lists its non-default settings, task and mapping rule updates list the changed parameters or fields with both values, and a workflow or transformation saved as a whole lists its added, removed and changed nodes, connections or rules.
        A workflow run entry links its execution report.
    - The changes can be searched, filtered by kind, state, origin, user and task, and sorted.
        The list is paged on the server.
    - Changes made by an agent through the MCP server count as unreviewed until a user reviews them.
        The **Changes** card on the project view shows how many changes await review.
        The **Changes** view marks them and offers **Revert unreviewed**, **Mark all as reviewed** and marking as reviewed up to a selected change.
    - The `workflow_execute` tool of the MCP server no longer runs a workflow directly: the request is staged as a proposed change and answered with a review link.
        Setting `com.eccenca.di.assistant.McpConfig.reviewGate = false` restores direct runs, for automation without a reviewer.
    - The journal is kept on the file system, so it survives a restart and is included in exports that include user data.
        The export endpoints take an `exportChangeJournal` flag to leave it out.
    - Added a REST API under `/api/workspace/projects/:project/changes`, see the OpenAPI documentation for details.
    - Added the WebSocket endpoint `/api/workspace/projects/:projectId/changes/updatesWebSocket`, which streams journal updates.
        The HTTP and the WebSocket lists both support the `unreviewedOnly` filter.
    - MCP requests can be attributed to a Companion conversation with the `X-CMEM-conversationId` header.
    - Companion integration:
        - Companion shows live counts of the unreviewed changes from the current conversation and from other sources in the open project, together with a review link.
        - A Companion conversation can be opened from its journal entries without reloading the page.
        - Companion links show the unreviewed changes, highlight the related conversation and filter the journal to its changes.
- **Variables:**
    - **Sensitive variables:**
        - Project and execution variables can be marked as sensitive in the variables widget.
            Their values and templates are not displayed or returned by the variables endpoints, and are stored encrypted.
        - A sensitive global variable can be configured encrypted as `PASSWORD_PARAMETER:<encrypted value>`.
        - The content and the HTTP headers of the **Execute REST requests** operator can use sensitive variables.
    - The **Execution variables** widget is now also shown on custom task and dataset views, so parameter templates that reference `{{execution.<name>}}` can be defined there without the API.
        Before, it was only available for workflows, transformations and linking tasks.
    - Added variables API endpoints:
        - `GET /api/core/variableTemplate/allVariables` returns the global variables and the variables of all projects and their tasks in one request.
        - `GET /api/workflow/executionVariables/{project}/{workflow}` lists the execution variables a workflow run needs and marks those which have to be provided when the run is started.
- **Operators and datasets:**
    - Transform task: the new advanced parameter **Input limit** restricts every execution of the task, including workflow executions, to the first N input entities.
    - **Send email** operator: the new advanced parameter **Verify server host name** is enabled by default, see the [Migration Notes](#eccenca-dataintegration).
    - **Combined input hash** transformer: the new optional glue parameter inserts a configurable separator between the combined values.
    - **Filter by regex** transformer: can match a part of the value in addition to the full value, which can be combined with the existing negate option.
    - **Get value by index** transformer: the index may be negative and then counts backward from the end of the sequence.
    - Neo4j dataset: every `rdf:type` value of a written entity is added as a label of its node, in addition to the target entity type of the mapping.
    - RDF file dataset: JSON-LD is offered as a format for reading.
    - Both REST operators: the new parameter `fallbackEncoding` sets the charset for successful responses with a missing or empty charset, including JSON.
        Left blank, ISO-8859-1 is used for `text/*` and UTF-8 for other media types.
        HTTP error responses use their declared charset, with UTF-8 as the fallback.
- **User interface:**
    - Project import dialog: a custom project ID can be entered.
    - Mapping Creator:
        - Target elements can be selected with ++ctrl++ + click.
        - **Deselect all** is always offered in addition to **Select all**, and both are shown as icons instead of text buttons.
    - Dialogs carry ARIA attributes and roles.
    - Companion: the AI companion of Explore can be opened in DataIntegration and receives the context of the current project and view.
        See the Companion integration changes below.
- **MCP server:**
    - Rule blocks: `task_type_describe("RuleBlock")` documents them, `task_list` filters by them, `transform_list_mappings` shows which rule blocks a rule calls, and `transform_preview(expandRuleBlocks=true)` shows their evaluated operator tree.
        The new `rule_block_evaluate` tool evaluates a rule block on its own.
    - Tags: the tags of a task can be set with `task_put` and the new `task_update_metadata` tool, and `task_list` shows them.
        The new `tag_list`, `tag_create` and `tag_delete` tools manage the tags of a project.
    - The new `workflow_report_list` tool finds past workflow runs.
    - `transform_preview` can return a single operator (`operatorId`).
    - `transform_add_mapping` adds several rules and `resource_upload_url` handles several files in one call.
- **Administration:**
    - Added a log retrieval API for administrators:
        - `GET /api/core/system/logs` returns the most recent log lines of the answering instance, filterable by `level`, `logger` and `contains`.
            Poll for new lines by passing the `lastSequence` of the previous response as `since`.
            A `dropped` value above zero reports lines that were evicted before the client fetched them.
        - `GET /api/core/system/logs/status` reports whether lines are captured and why they might be missing.
        - The lines are kept in a bounded in-memory ring buffer, so no log file is needed and an external Logback configuration keeps working.
            The buffer is enabled by default and requires the `https://vocab.eccenca.com/auth/Action/LogRetrieval` action.
            Each instance answers with its own lines only.

**v26.3.0 of DataIntegration introduces the following changes:**

- **Operators and datasets:**
    - **Evaluate template** operator: a template that uses no input variables and does not forward input attributes has no input port and outputs exactly one entity.
        A previously connected input is no longer read.
    - JSON and XML datasets: the error for a referenced entity that is missing from the output now names the referencing entity and the property, instead of only the missing URI.
- **Task API, also when used through the MCP server:**
    - Only the documented task JSON is accepted.
        Legacy payloads that put the task specification at the top level, or its parameters directly below `data` instead of below `data.parameters`, are rejected with a `400`.
    - Unknown keys are rejected with a `400` instead of being dropped silently: unknown attributes in `data` and `metadata`, and undeclared parameters in `data.parameters`.
        The rejection of an unknown `data` attribute lists the valid ones.
    - An empty description is stored as no description.
    - Clearer error messages for missing tasks, wrong parameter kinds, malformed mapping rules and rule blocks.
    - A duplicate rule ID names the parent rule the existing rule sits under.
        Rule IDs are unique per transformation, not per parent rule.
- **MCP server:**
    - Execution reports: `detail` (`full`, `compact`, `minimal`) replaces `fullReport`, and repeated rule errors are counted instead of listed.
    - `transform_autocomplete` replaces the incomplete value type list of the transform documentation.
        Its completions carry example values, `propertyType` and `range`, and a note when `maxResults` cut off the result.
    - Derivable mapping rule fields such as `sourcePaths` may be omitted, and `transform_preview` documents that it is stricter than an execution.
    - `plugin_list` falls back to matching any search term when none matches all, ranks ID and title matches first and no longer embeds icons.
    - `task_put` keeps the label and description of a task when the payload omits them, and its description documents the dataset-level fields `readOnly` and `uriProperty`.
    - `task_list` rejects unknown task types, and `task_delete` reports cascaded deletions.
    - A tool that fails unexpectedly reports the failure and its causes as a tool error, so the agent can pass it on.
        Before, a protocol error stated only "Internal error while executing tool".
    - More helpful error messages:
        - Invalid identifiers name each offending character by position and Unicode name, so homoglyphs can be spotted.
        - Source path parse errors name the offending character and what was expected there, instead of printing the grammar of the parser.
        - The transform report warning that aggregates the entity validation errors names the worst offending rules with their error counts and points to `ruleResults` for the sample values.
    - The server instructions state that direct RDF graph access (SPARQL, Graph Store) is not part of this server, so an agent asks for the Explore MCP server instead.
- **Companion integration** (configuration under `com.eccenca.di.assistant.CompanionConfig`), see the [Migration Notes](#eccenca-dataintegration):
    - `enabled` defaults to `true`.
        Companion also has to be enabled in Explore, and the user needs the `Explore-Companion-Use` action.
        Set `enabled = false` to disable the integration in DataIntegration separately.
    - `apiBasePath` defaults to `/dataplatform/api/companion/interactive`.
        Journal conversation lookups append `/conversations` to this base path.
- **Workflow execution:**
    - When a workflow is cancelled in local execution, the execution report lists the tasks that were still running and how long the workflow took to stop, for example because a plugin does not react to the cancellation.
    - Activity status messages show runtimes of a minute or more in minutes and hours, for example "Finished in 29min 20s" instead of "Finished in 1760.329s".
- **Platform and dependencies:**
    - Upgraded Apache Spark to 4.3.0.
    - Fixed known vulnerabilities in libraries bundled with the Hadoop client of the Spark modules.
    - Upgraded the Play Framework to 2.9.12 and Logback to 1.6.6.
    - Upgraded Apache POI to 6.0.0.
        Some transform operators of the **Excel** category return results closer to Excel.
    - The **Send email** operator uses Jakarta Mail instead of JavaMail 1.6, see the [Migration Notes](#eccenca-dataintegration).
    - Upgraded the AWS S3 SDK, the JDBC drivers for PostgreSQL, MariaDB, SQL Server and Snowflake, Saxon-HE and further libraries to their latest versions.
        This fixes known vulnerabilities in Jackson 3, the OpenTelemetry API and lz4.
    - Frontend: upgraded webpack to 5, babel-loader to 10 and react-i18next to 16, and removed the unmaintained `store` library.

**v26.3.0 of DataIntegration deprecates the following functionality:**

- The `Simple` and `Velocity` template engines of the SPARQL tasks, deprecated since v26.2.0, will be removed in release 28.1.
    Migrate affected tasks to the `Jinja` template engine.

**v26.3.0 of DataIntegration removes the following functionality:**

- Removed the deprecated Scala script task (**Script (deprecated)**), including its editor and its REST endpoints.
    Script tasks in a project fail to load, see the [Migration Notes](#eccenca-dataintegration).
- Removed the deprecated `GET /workspace/activities/log` endpoint.
    Use `GET /api/core/system/logs?logger=org.silkframework.runtime.activity` instead.
- Removed the `limit` parameter of the **Execute transform** activity.
    Set **Input limit** on the transform task instead, which counts input entities rather than output entities.
- Removed jQuery, jsTree and other legacy Workbench assets.
    The configuration and error pages use native HTML controls.

**v26.3.0 of DataIntegration ships the following fixes:**

- **Security and authentication:**
    - **OAuth:**
        - Startup now fails if OAuth is enabled but `user.manager.web.plugin` is not set to `oauthUserManager`, instead of leaving WebSocket endpoints reachable without a token, see the [Migration Notes](#eccenca-dataintegration).
        - WebSocket endpoints require authentication when OAuth is enabled.
            Before, they were accessible without a token.
        - A login session whose refresh token has become invalid triggers a new login instead of failing with a server error on every request.
            This also applies to WebSocket connections and to requests that were already running.
        - Requests that send a bearer token use exactly this token for identity, permissions and the access to Explore, instead of mixing it with cached session credentials.
        - A bearer token sent by a logged-in browser no longer switches that login session over to the user of the token.
        - The browser login uses PKCE (Proof Key for Code Exchange) with the `S256` method, see [PKCE for the browser login](../../../deploy-and-configure/configuration/dataintegration/index.md#pkce-for-the-browser-login).
            Authorization servers that reject the PKCE parameters need `oauth.pkce.enabled = false`.
        - The well-known default client secret `secret` was removed, see the [Migration Notes](#eccenca-dataintegration).
    - **Project access control:**
        - If setting up the access control groups of a newly created, cloned or imported project fails, the project is removed again instead of remaining accessible to everyone.
        - Projects created or cloned through older APIs receive initial access control groups instead of being accessible to everyone.
            A clone keeps the groups of its source project.
    - **Sensitive variables:**
        - A variable that is not marked as sensitive can no longer be derived from a sensitive variable of the same scope.
        - Updating a variable no longer writes its value to the server log.
        - The **Evaluate template** transformer no longer resolves sensitive global variables when it is used as a filter in a template.
    - Updated the JVM to Temurin 25.0.5.1+2 to mitigate several vulnerabilities.
- **Variables:**
    - Editing a sensitive variable in the variables widget keeps its sensitive flag.
    - Variables used in SPARQL Select and SPARQL Update queries are protected from deletion and are copied along with the task.
    - Invalid variable requests are rejected with a clear error instead of failing with a server error.
    - The help in the dialog of the **Execution variables** widget describes execution variables instead of project variables.
    - A sensitive variable used in a parameter that does not accept sensitive variables is reported as such instead of as not defined.
- **Workflow execution:**
    - XML, JSON, Excel, text and binary file datasets: a workflow that is cancelled or fails before writing to the dataset no longer wipes the existing file.
    - Activities no longer fail sporadically with `QueryCancelledException` when an unrelated activity is cancelled at the same time, for example when a task is updated while its caches are refreshing.
    - Requests that wait for an activity, for example blocking workflow executions through the API, no longer sporadically leave a concurrent request unanswered.
    - In local execution, a nested workflow no longer continues with its remaining nodes after the enclosing workflow has been cancelled.
    - Cancelling a workflow in local execution while its output datasets are being cleared no longer clears the remaining ones.
    - Workflow reports of runs started through the API, for example with cmemc, show the token scope and expiry in the authentication diagnostics.
    - The OpenAPI documentation declares the `instanceId` of the asynchronous workflow result endpoint as a query parameter, so the endpoint can be called from there.
        An unknown `instanceId` is answered with a `404`.
    - **Execute REST requests** operator: responses written to a ZIP-based dataset with **Output result as file** enabled are stored directly in the dataset file instead of a nested ZIP file, and entries written for a Multi CSV ZIP dataset carry the `.csv` suffix.
    - Variable workflow execution:
        - Tasks that are re-configured through a config port resolve their parameter templates against their own execution variables, like every other task.
        - The control parameters `output:type` and `config-*` are no longer treated as input, so a request without any input is rejected.
        - An unknown output type is rejected, dataset sink configuration parameters are applied and the response has the content type matching the output type.
        - The result of an asynchronous execution is empty if there is no replaceable output dataset, and an error if the execution was cancelled.
        - A binary file dataset on a ZIP file that is used as replaceable output returns a ZIP file with the written files, for example with `cmemc workflow io`.
            Before, several files failed and a single file was returned as is.
    - Spark execution:
        - Written link tables (linking results) name the target and confidence columns by the `linkTargetUri` and `linkConfidence` property URIs, consistent with local execution.
            The source column is still written as `sourceURI`.
        - Links written to local or in-memory datasets use the configured link type of the linking rule, for example `owl:sameAs`, as property, consistent with local execution.
- **Datasets and queries:**
    - SPARQL Select query: projected variables are no longer missing from the output when they are named like a keyword (for example `?from`), contain non-ASCII letters, or follow a comment or string literal in the query.
    - JSON dataset: a file with an empty key (`"": ...`) no longer breaks the dataset; empty keys are ignored.
    - Knowledge Graph dataset: uploading a file no longer fails if the project files are not stored on the local file system, for example on S3.
    - S3 resource repositories: writing files no longer fails with an upload timeout until the next restart after workflow executions have been cancelled.
    - RDF datasets: triples written by operators such as **Request RDF triples** or **SPARQL Construct query** keep a blank node subject instead of turning it into a URI.
- **Tasks and mapping rules:**
    - Deleting a task that another task writes to or calls as a rule block is refused with a `409`, and the rejection lists the affected tasks.
    - Adding a second URI rule to a mapping rule is refused instead of being silently discarded.
    - A `complex` mapping rule with a URI-typed target and a `concat` pattern is no longer rewritten into an object mapping.
    - The mapping rule preview shows the entity URI as a source value for rules reading the empty path.
    - The object rule preview no longer shows an unrelated child value next to the generated URI.
    - Class, property and type suggestions no longer stay empty until a manual cache reload after a task has been saved while other caches were busy.
    - The rule editor and the task dialogs reliably underline invalid template references during editing and after a dialog is reopened.
    - The input autocompletion of a transform task no longer suggests the task itself.
    - Opening the formula editor for a new value mapping no longer asks once per mapping rule to confirm unsaved changes.
    - Mapping Creator:
        - Class suggestions are shown reliably, and the tooltip of the class search only appears on hover.
        - AI suggestions are also offered for a mapping that already has rules.
            The fixed target schema is only enabled automatically while it has unmapped targets, and an empty result offers to switch to the flexible schema.
        - Source paths that navigate backwards are shown as nested backward properties, and mappings that contain them can be saved.
        - For RDF sources, a source path that steps back out of its object mapping, for example `\director/budget`, is shown below a nested backward property instead of at the parent.
        - Sibling rules with the same target property are all shown, and saving no longer deletes all but one of them.
        - A mapping with a value rule that targets `rdf:type` can be opened, and saving it keeps the rule.
        - A newly added backward property gets the domain of the property as its class instead of its range.
- **Workflow editor and user interface:**
    - Dragging several selected nodes in the workflow editor moves all of them instead of only one.
    - Sticky notes in the workflow editor keep their saved height after a reload.
    - The dialogs to create and update a task respond faster.
    - The project change widget fits narrow views.
    - The search snippets of the rule editor and the plugin description tooltips show plain text.
    - Hovering over a truncated description in the **Create new item** dialog shows the full text.
    - Texts that include a count, for example "5 properties", use the plural form.
- **Workflow search:**
    - The workflow search no longer fails with a `500` when a workflow references a missing node, which also broke all `cmemc workflow` commands.
    - The **Output** facet value counts variable output datasets instead of input datasets.
- **Accessibility:**
    - Dialogs that lacked an accessible name now have one.
    - The workflow report selection has an accessible label.
    - The project task tabs are accessible.
    - The workflow report navigation can be used with the keyboard.
    - Menus no longer use menu roles where they do not apply.
    - Multi-select popups have correct semantics and keyboard behavior.
    - The raw preview, the suggestion context and the metadata editors have accessible names.
    - In code editors, ++esc++ releases ++tab++ or dismisses suggestions without closing the dialog.
    - Icon buttons in the Mapping Creator have accessible names.
    - Select fields have accessible labels and descriptions, and Select fields without a filter can be operated with the keyboard.
    - Input fields without a visible label, for example in the mapping suggestions and the path inputs of the rule editor, have a label for screen readers.
- **File system:**
    - DataIntegration no longer fails to start if its temporary file directory contains broken symbolic links, for example after a Python package has been installed.
    - Deleting a project or a folder of project files no longer deletes the content of directories that symbolic links inside it point to.

## eccenca Explore v26.3.0

We are pleased to announce the release of Explore v26.3, which reworks Companion into an agentic assistant with its own management module, adds log reading for administrators to Platform management, chart cloning and badge descriptions, ranks search results, and reworks how SHACL forms save resources and trigger workflows.

**v26.3.0 of Explore adds the following new features:**

- **Companion:**
    - Companion is reworked into an agentic assistant and is available in Explore and in Build.
    - Extended MCP tools create and explore graphs, and interactive tools plan and edit graph resources.
    - The chat works in three modes: read, ask before write, and execute.
    - Changes that an agent makes to Build artifacts take effect only after a user approves them.
    - The new **Companion management** module manages models, agents and the agent network, skills, catalogs, tools and settings.
        Several agents with different models and purposes can be bound to application views, take different roles and focus on a graph.
    - The conversations of all users can be backed up and restored.
    - Limitations:
        - The Companion catalog cannot be restricted by access rights.
            Every action of an agent runs with the access rights of its user.
        - Companion does not work in cluster mode: running conversations, stop requests and approvals are coordinated within one instance only.
            Explore logs a warning at startup when it runs in a cluster.
- **Charts:**
    - An existing chart can be cloned as a new chart from the chart editor.
- **SHACL:**
    - The resource and query editors show a warning if the graph variable is missing.
- **Workflows:**
    - Saving is blocked in SHACL forms and in the save dialog of the Business Knowledge Editor (BKE) when the user has no access to the workflows that are triggered on save.
- **Badges:**
    - Added a description field to badges.
    - The badge configuration of application views validates its queries.
- **Other:**
    - Added a log retrieval API for administrators, together with a **Logs** tab in **Platform management** that reads and filters the log lines, and the action `:LogRetrieval` that grants access to them.
        The log buffer is configured in [In-memory log buffer and log retrieval API](../../../deploy-and-configure/configuration/explore/dataplatform/application-full.md#in-memory-log-buffer-and-log-retrieval-api).
    - Added a graph endpoint that returns the triple count of a graph.
    - Search results triggered by the Explore user interface are ranked.
        The ranking can be turned off with `store.searchRanking: false`, see [Store configuration](../../../deploy-and-configure/configuration/explore/dataplatform/application-full.md#store-configuration).
    - Added `proxy.serviceClausesEnabled` (default `true`), which turns off the execution of `SERVICE` clauses when set to `false`, see [SPARQL endpoints](../../../deploy-and-configure/configuration/explore/dataplatform/application-full.md#sparql-endpoints).

**v26.3.0 of Explore introduces the following changes:**

- **Companion:**
    - Prompt caching is on by default for Claude, both directly against Anthropic and through OpenRouter.
        `spring.ai.anthropic.chat.cache-options.strategy` defaults to `CONVERSATION_HISTORY`, and `spring.ai.openrouter.chat.extra-body.cache_control` defaults to `type: ephemeral`.
    - OpenAI and OpenRouter are called through the Responses API, with Spring AI 2.1.0, see the [Migration Notes](#eccenca-explore).
        Only there does OpenAI serve tool calls together with a reasoning effort; on chat completions, its newer models answered every Companion request with a `400`.
    - A reasoning effort of a named model that the provider does not know is left out instead of failing the call.
        Mistral knows only `none` and `high`.
    - Every chat provider has a default model, so an installation that sets only an API key no longer answers with the Spring AI default `gpt-5-mini`.
        Explore logs the default provider and model once at startup.
        The defaults are:
        - OpenAI: `spring.ai.openai.responses.model` defaults to `gpt-6.2-sol`.
        - OpenRouter: `spring.ai.openrouter.responses.model` defaults to `anthropic/claude-sonnet-5.5`, with the reasoning effort `low`.
        - Anthropic: `spring.ai.anthropic.chat.model` defaults to `claude-sonnet-5-5`.
        - Mistral AI: `spring.ai.mistralai.chat.model` defaults to `mistral-large-4-0`.
        - Ollama: `spring.ai.ollama.chat.model` defaults to `qwen3.8:27b`.
    - The MCP tool `resource_search` reads the symmetric concise bounded description (CBD) of a resource.
- **Query Catalog:**
    - The query editor shows the full query label as its title, with breadcrumbs that include the catalog label.
- **SHACL:**
    - Long Markdown literals are truncated in resource views, preserving their Markdown formatting.
    - The property shapes **ScopeNote**, **HistoryNote** and **EditorialNote** use the paths `skos:scopeNote`, `skos:historyNote` and `skos:editorialNote` instead of `skos:note`, see the [Migration Notes](#eccenca-explore).
    - The validation report lists violations as cards instead of a paginated table.
    - Deprecated the SHACL placeholder `shuiMainResource`, see the [Migration Notes](#eccenca-explore):
        - The SHACL save endpoint (`PUT /dataplatform/api/explore/resource`) no longer has a main resource.
        - `{{shuiMainResource}}` in SHUI query templates resolves to the same value as `{{shuiResource}}`, also in value queries and charts of SHACL forms.
        - Versioning writes one change set per top-most resource of a save.
            Sub-resources (`sh:node`) are grouped with their parent.
        - Workflows that are triggered on save with the resource as payload now start for every saved resource, for example for all changed resources in the BKE or for changed sub-resources in SHACL forms.
        - Workflow trigger widgets in sub-shapes still send the resource the form is opened on, not the sub-resource.
        - Only resources with actual changes trigger workflows on save.
            Saving without edits no longer starts them.
- **Business Knowledge Editor:**
    - Removed redundant query invalidations when a visualization is saved.
- **Other:**
    - Added support for GraphDB 11.5.3 and Tentris 1.7.
    - Upgraded to Spring Boot 4.2.0, Spring AI 2.1.0 and Jena 6.3.0.
    - Improved the checks of the IRI when a new graph is created.
    - Several accessibility improvements.
    - Marketplace pages inside Explore are reflected in the URL and can be bookmarked or shared.
    - The **Manage graph** dialog uses the common file upload component.
    - `skos:notation` is part of the default `proxy.labelProperties`, see the [Migration Notes](#eccenca-explore).
        It is used as the title of a resource only when no `skos:prefLabel`, `rdfs:label`, `dct:title` or `sh:name` exists, is matched by search and is part of the full text search index.

**v26.3.0 of Explore ships the following fixes:**

- Access condition details and entered values stay visible when saving fails.
- Pagination labels are translated into the selected user interface language.
- Fixed the rewriting of SPARQL queries, which removed group braces under certain conditions.
- The stable export of the graph store failed on graphs that contain a malformed RDF collection.
    The export falls back to a version that tolerates such lists but is not byte-stable.
- The dialog for a new graph no longer closes when the graph IRI options are opened.
- Access control: the **Dynamic access condition** field was editable in view mode.
    **Cancel** now discards unsaved changes in the field.
- Access control: the **Dynamic access condition** editor is shown as disabled in view mode.
- Mermaid diagrams in Markdown renderings are accessible to screen reader users.
- Business Knowledge Editor:
    - Removing a node from the visualization kept pending links to it, which were saved although they were not shown.
    - Deleting a visualization stored in a catalog graph other than the default query catalog had no effect.
    - Existing connections were shown in the wrong direction for reverse property shapes.
    - Relations from value queries without a graph were not shown.
    - A visualization with nodes that have no shape could not be saved.
- SHACL forms respect the write permissions on graphs better.
- The **Add column** menu showed no facets while stale facets were refreshing.
    It now shows the cached facets with a warning.
- Selecting a value in the column filter closed the whole filter overlay.
    The overlay now stays open.
- Fixed issues with the MCP re-authentication in the OAuth discovery.
- Group write assignments of dynamic access conditions did not apply.
- The search and the list of access conditions returned at most 100 access conditions.
- Titles of system resources could not be resolved when `resolveTitlesFallbackToOverallContext` was set to `false` in the configuration of an application view.

## eccenca Marketplace v26.3.3

We are excited to announce the release of eccenca Marketplace v26.3, which resolves version constraints between packages on publishing and installation, adds a view of the packages installed in Corporate Memory together with their update status, and lets project packages ship Explore application views.
The settings of the service are described in [Marketplace configuration](../../../deploy-and-configure/configuration/marketplace/index.md), and the manifest fields in [Development and Publication of Marketplace Packages](../../../develop/marketplace-packages/development/index.md#manifest).

**v26.3.3 of Marketplace adds the following new features:**

- The `version_constraint` of a dependency accepts `==`.
    On a marketplace package dependency, `==x.y.z` is satisfied by that release and its packaging revisions, of which the newest is installed, and `==x.y.z-N` by that packaging revision alone.
    On a Python package dependency, `==x.y` requires exactly that version.

**v26.3.2 of Marketplace ships the following security updates:**

- The docker image no longer contains the `pip` bundled with its Python build (pip 25.3).
    Its vendored `certifi` CA bundle still trusted the eMudhra root `emSign ECC Root CA - G3`, whose intermediate CA keys were compromised (CVE-2026-133949).
    Nothing in the image used that `pip`: packages are installed with `uv`, and the `certifi` of the application (2026.11.20) is not affected.

**v26.3.1 of Marketplace introduces the following changes:**

- `ECC_MARKETPLACE_KEYCLOAK_ADMIN_GROUP` accepts a comma-separated list of Keycloak groups, for example `local-admins,package-publishers`.
    A member of any one of them may publish and delete packages and versions, and a single group name keeps working as before.
- `ECC_MARKETPLACE_MARKETPLACE_URLS` takes the same comma-separated list format as the other list settings, for example `https://eccenca.market,https://marketplace.eccenca.dev`.
    An empty value configures no remote marketplace.
    The JSON list format (`["https://eccenca.market"]`) is deprecated: it is still accepted, with a startup warning, and will be removed in a future release, see the [Migration Notes](#eccenca-marketplace).
- Building an archive no longer stamps a `build_timestamp` into its manifest.
    The archive carries the field only when the source manifest sets it, and then with that value, so an archive stays readable for clients which do not know the field.
    `package_build_guide` describes this.

**v26.3.1 of Marketplace ships the following fixes:**

- Installing a package from a remote marketplace through `POST /api/cmem/packages/install/from-marketplace` or the MCP tool `package_install` no longer keeps the downloaded archives in a cache directory on the server (`eccenca-marketplace` in `XDG_CACHE_HOME`).
    The cache knew a package only by its ID and version, so the archive of one marketplace was installed for the same package version of another, a version published again was never fetched again, and the directory was never cleaned up.
    The archive is now downloaded for every installation and removed afterwards.
- MCP clients written in JavaScript refused the tools `package_list`, `package_info`, `package_list_installed`, `package_list_updates` and `package_info_installed` with `invalid outputSchema: Invalid regular expression`, before the call reached the marketplace.
    The pattern for package tags in their output schema escaped a space, which only Python accepts.
    It is a valid JavaScript regular expression now, also in the published JSON Schema (`GET /api/manifest`) and the OpenAPI document, and the tags it accepts are unchanged.
- An installation refused because of a version constraint no longer ends its message with the advice to force the dependency installation.
    `POST /api/cmem/packages/install/from-marketplace` and `…/from-file`, and with them the web application, which cannot force an installation, answer `409 Conflict` with the facts only: the package, its version and the constraint it violates.
    The `force_dependencies` parameter of both routes is unchanged, and the MCP tool `package_install` keeps the advice.
- Package manifests accept any absolute IRI as `graph_iri` and in `import_into`, for example `urn:mpeg:mpeg21:mco:core:2012#`, not only `http` and `https` IRIs.
    This applies to `POST /api/manifest`, `manifest_check`, the published JSON Schema (`GET /api/manifest`), the package upload and the installation.
    IRIs are kept exactly as written instead of being normalized like URLs, without an added trailing slash, lower-casing or percent-encoding, and IRIs with spaces or characters forbidden in RDF are rejected.
- Installing a package with an account whose Corporate Memory access conditions do not allow everything the package needs answered `500` with `Error on importing path 'None'.` and left the graphs, projects and files written before behind.
    `POST /api/cmem/packages/install/from-marketplace` and `…/from-file` now roll the installation back and answer `403` with "You are not allowed to install package '…' in Corporate Memory. Ask an administrator for the access rights this package needs.", and `POST /api/cmem/packages/uninstall` answers likewise.
    They never answer `401`, which would log the user out of the marketplace.
    Any other failure Corporate Memory reports answers `409 Conflict` with its reason instead of `500`, and the MCP tool `package_install` reports that the account is not allowed instead of passing the technical text on.

**v26.3.0 of Marketplace adds the following new features:**

- **Installed packages:**
    - `GET /api/cmem/packages/installed` lists what Corporate Memory has installed, as opposed to what a marketplace offers.
        It answers with the envelope of `GET /api/packages/paginated`: one page of items, `pagination`, the echoed `filters` and `sorting`, and `facets`.
    - Each item carries the catalog fields of the installed manifest, with `package_version` the installed version, plus the installation facts:
        - `build_timestamp`, `installed_at`, `installed_by` and `package_size`
        - `dependency_level` and `is_direct`
        - `origin_type`, `origin_url` and the derived `origin`: the URL of the marketplace the package came from, `local` for the own registry of the instance, or `file` for an uploaded archive
        - `required_by`, the installed packages that depend on it
        - `available_from`, `available_version` and `update_status`, checked against the marketplace the package came from
    - `update_status` is one of `update_available`, `up_to_date`, `newer_installed`, `update_blocked` (the newer version breaks the version constraint of an installed dependant, listed in `update_blocked_by`), `not_offered`, `unreachable` (the marketplace did not answer within 5 seconds) or `unchecked`.
    - The catalog filters, facets and sorting apply.
        `origin` and `update_status` are additional facets and filters, `is_direct` is a filter and a facet, and `installed_at`, `origin`, `update_status`, `is_direct`, `installed_by` and `package_size` are additional sort fields.
    - `GET /api/cmem/packages/installed/updates` lists every installed package with an available update, in the order to install them: dependencies before their dependants.
        Upgrade them one after another with `POST /api/cmem/packages/install/from-marketplace`, with `marketplace_url` set to `available_from` and `replace=true`.
    - `GET /api/cmem/packages/installed/{package_id}` returns one installed package with its installed manifest, read from Corporate Memory, so a package installed from a file or from a marketplace that no longer offers it has details too.
        The images and texts its manifest declares are served from Corporate Memory below `…/installed/{package_id}/files/`.
    - `GET /api/cmem/packages/installed/{package_id}/dependencies` returns the part of the installed dependency tree that one installed package pulls in.
- **Dependency trees:**
    - `GET /api/cmem/packages/dependencies` reports the dependency tree of the packages installed in Corporate Memory, for marketplace packages and Python packages alike.
        Each dependency carries the declared constraint, the installed version and whether it is `satisfied`, `violated` or `missing`, together with the installed packages that depend on it (`required_by`).
        The top-level `violations` list every violated and missing dependency, so an empty list means the installed tree is consistent.
    - The tree comes flat and nested: `roots` names the installed packages nothing else requires, and `tree` expands them, with a dependency cycle pruned as `cycle` and a package expanded earlier marked as `repeated`.
    - `GET /api/packages/{package}/versions/{version}/dependencies/tree` resolves the whole dependency tree of a published package version against the registry.
        Each package gets the version an installation into an empty Corporate Memory would select.
        Every dependency the registry cannot resolve is listed under `problems` as `conflict`, `unsatisfiable`, `unknown` or `depth`, and a Python package is an `external` leaf.
- **Version constraints:**
    - Dependencies in a package manifest can declare a `version_constraint`:
        - A marketplace package dependency accepts `>=x.y.z` (at least), `<=x.y.z` (at most), `^x.y.z` (compatible range, the leftmost non-zero component stays the same) and `*` (no restriction).
        - A Python package dependency accepts `>=`, `<=` and `*` only.
        - Uploading a version whose manifest has a malformed constraint answers `422`, naming the dependency and the constraint, and publishes nothing.
    - Installing a package into Corporate Memory from the web application, the API (`POST /api/cmem/packages/install/from-marketplace`, `…/from-file`) or the MCP tool `package_install` honors the version constraints, like `cmemc package install`:
        - A dependency is installed at the newest version that satisfies all constraints on it, and an installed dependency at a satisfying version is left untouched.
        - An installed dependency at a violating version refuses the installation before anything is changed.
            The new `force_dependencies` flag upgrades or downgrades it instead.
        - Two dependencies that require incompatible versions of the same package always refuse the installation.
        - A package hosted by the instance itself and the dependencies it hosts are read straight from the local storage, with the same dependency resolution as an installation from a marketplace server.
    - Vocabulary packages may declare dependencies on other vocabulary packages, for example a vocabulary that imports and extends another one.
        Python package dependencies are still not allowed for vocabulary packages.
    - `manifest_check`, `POST /api/manifest` and `POST /api/packages/{package}/versions` check a marketplace package dependency against the local registry, if the instance hosts one: the target package must exist, and it must be a vocabulary package if the depending package is one.
        A dependency cycle is allowed to publish if the published version satisfies the constraints of the cycle.
- **Explore application views in packages:**
    - Project packages can ship Explore application views with the manifest file type `view` (`file_type: view`, `view_id` and the `file_path` of a JSON file written by `cmemc admin view export`).
    - The views are accepted by `POST /api/manifest`, `manifest_check`, the published JSON Schema and the package upload, and are listed by `GET /api/packages/{package}/versions/{version}/files`.
    - Installing a package creates the views after the graphs and the projects.
        `replace` overwrites an existing view with the same ID, a plain installation refuses it, and uninstalling removes the views before the projects and the graphs.
    - A package carries at most 20 views of at most 1 MiB each, and the `default` view is reserved.
    - Installing a package that declares a view needs Corporate Memory 26.2 or later and cmemc v26.3.0 or later.
- **Catalog and manifests:**
    - `GET /api/packages/paginated` and the MCP tool `package_list` take `package_license`, `language` and `dependency` filters.
        Their facets cover `package_license`, `package_tags`, `package_languages` and `package_dependencies` next to `package_type`.
    - Listings carry `package_dependencies`, the marketplace packages the latest version depends on.
    - Package manifests may carry a `build_timestamp`, which `cmemc package build` stamps into the archive manifest in UTC when the source manifest has none.
        A manifest without the field is stored and served as before.
- **MCP tools:**
    - The read-only tools `package_list_installed`, `package_info_installed`, `package_list_updates` and `package_dependencies` answer the same as the corresponding API routes and name the deployment in `corporate_memory`.
        With `include_texts`, `package_info_installed` also returns the readme, changelog and license the package was installed with.
    - `package_info` takes `include_dependency_tree` and then returns the resolved dependency tree of the selected version.
- **Web application:**
    - The package details show the `build_timestamp` of a version when its manifest carries one.

**v26.3.0 of Marketplace introduces the following changes:**

- `POST /api/packages/{package}/versions` refuses a version whose dependency tree cannot be resolved against the registry and answers `422` with every problem.
    `manifest_check` and `POST /api/manifest` report the same problems with these codes:
    - `dependency_unsatisfiable`: no published version satisfies the constraint.
    - `dependency_conflict`: the constraints on a package have no version in common.
    - `dependency_not_found`: the registry does not host a package that a dependency further down needs.
    - `dependency_depth`: the chain exceeds the maximum depth of 20.
- A manifest that lists its own `package_id` as a dependency fails the manifest validation, see the [Migration Notes](#eccenca-marketplace).
- Deleting a package or a version stays possible and is not checked against the packages that depend on it.
- Installing or replacing a package at a version that violates the version constraint of an already installed package is refused with `409 Conflict` before anything changes, naming each affected package, its constraint and the version that would break it.
    This also applies with `ignore_dependencies`.
    With `force_dependencies`, the installation proceeds and the response lists every broken package in `broken_dependants`.
    Both install routes therefore answer with an object (`package_id`, `broken_dependants`) instead of the bare package ID, see the [Migration Notes](#eccenca-marketplace).
    Uninstalling is unchanged: a package that others depend on can still be removed, and the gap shows up in the dependency tree as `missing`.
- Bootstrapping from `ECC_MARKETPLACE_BOOTSTRAP_DIR` retries a failed archive after the others until a pass installs nothing more, so the order of the file names no longer matters.
- Every filter of `GET /api/packages/paginated` and of the MCP tool `package_list` narrows the result, within a facet as well as across facets.
    Selecting several `language` values lists only the packages available in all of them, instead of any of them.
    A facet count is the number of packages a client gets by selecting that value.
- The `language` filter of `GET /api/cmem/packages/installed` and of the MCP tool `package_list_installed` takes several languages, like `GET /api/packages/paginated`.
- `GET /api/packages/paginated` sorts text fields case-insensitively and shares its implementation with the MCP tool `package_list`, so it reports tag facets as well.
- Web application: improved the accessibility of the filters, package cards and details, dialogs and the uninstall flow.

**v26.3.0 of Marketplace ships the following fixes:**

- The `language` filter of `GET /api/cmem/packages/installed` and of the MCP tool `package_list_installed` returned no package at all.
- `GET /api/cmem/packages/installed` matched no package when two or more tags were selected.
- A version constraint matched a packaging revision as a prerelease, so `2.0.0-1` was ranked below `2.0.0`.
    A version `X.Y.Z-N` is now a packaging revision of the release `X.Y.Z`, so a constraint applies to the release: with `1.9.0` and `2.0.0-1` published, `^1.0.0` resolves to `1.9.0`, and `2.0.0-1` satisfies `>=2.0.0`.
- A packaging revision now ranks above its release, and revisions rank by their number (`13.0.0 < 13.0.0-1 < 13.0.0-4 < 13.0.1`), wherever the newest version is picked: in version lists, on package cards and badges, for an installation without a version, for dependency constraints and for the update status.
- The upload check accepted any integer suffix as a packaging revision, so `1.0.0-0` and `1.0.0--1` could be published.
    These uploads are refused now, and a version already stored stays readable.
- The latest version of a package was the version uploaded last instead of the newest one, until the next restart.
    The metadata now follows the newest stored version on upload and on delete.
- Replacing a package reinstalled a dependency that only this package held at the latest published version, instead of a version satisfying its constraint.
    The install lock now stays in place for the whole duration of a replacement.
- Installing or uninstalling a package through the own registry of the instance resolves its marketplace package dependencies, including cycles, from the local storage.
    Before, this needed `ECC_MARKETPLACE_PUBLIC_URL`, left an installed dependency behind when its parent was uninstalled, and could fail with "Another process locked the package project" when more than one dependency was involved.
- Uninstalling a package left marketplace package dependencies two or more levels below it behind.
- `GET /api/info` reports the version with its `v` prefix, for example `v26.2.8`, as the home view and the badges show it.
- Web application:
    - The package card and details list all publishers, authors and maintainers, each role under a singular or plural heading.
    - The changelog dialog of a package no longer shows a duplicated **Changelog** title.

## eccenca Corporate Memory Control (cmemc) v26.3.1

We are excited to announce the release of cmemc v26.3, which manages execution variables and passes them to workflow runs, adds command groups for rule blocks and backend logs, backs up the Companion conversation history, and installs packages with version constraints and Explore application views.

**v26.3.1 of cmemc adds the following new features:**

- `auth` command group
    - The command group covers the credentials cmemc uses to talk to a Corporate Memory deployment, see the [command reference](../../../automate/cmemc-command-line-interface/command-reference/auth/index.md).
    - `auth login` logs in through the browser of the machine and stores the session, so that the next command needs no browser.
        `--device` logs in on another device instead, for example over a remote shell.
        `--no-browser` outputs the address to open, and `--timeout` sets how long the command waits for the login.
    - `auth logout` revokes the session at the deployment and removes it from the machine.
        It selects sessions by ID, with `--filter` or with `--all`, as the other delete commands do, and warns when the deployment did not confirm the end of a session.
    - `auth status` shows how the current connection authenticates and, for an interactive connection, the stored session.
        It also answers for a connection whose credentials are wrong, and names when a session stops working if it is not used.
    - `auth list` lists the sessions stored on the machine, with `--filter` on `host`, `user`, `offline` and `expired`.
    - `auth token` is the former `admin token` command.
    - A session is kept in `$XDG_STATE_HOME/cmemc/sessions`, one file per account with owner-only permissions, and holds no access token.
- Interactive grant types
    - The `OAUTH_GRANT_TYPE` values `authorization_code` and `device_code` configure a connection that a user logs in to, instead of a connection with a configured credential.
    - `OAUTH_CLIENT_ID` defaults to `cmemc`, the public client of cmemc.
    - `OAUTH_USER` is required: it selects the stored session and is compared with the account that logs in.
        A login as a different account is refused, in the terminal and in the browser, instead of being stored under the configured account.
    - Only `auth login` opens a browser.
        Any other command that needs a login ends with exit code `4`, so that a wrapper script can tell a missing login apart from an unreachable deployment.

**v26.3.1 of cmemc introduces the following changes:**

- `OAUTH_CLIENT_ID` defaults to `cmemc` for `OAUTH_GRANT_TYPE=password` as well, instead of `cmem-service-account`, see the [Migration Notes](#cmemc).
    `cmem-service-account` is a confidential client with direct access grants disabled, which answered a password grant with `unauthorized_client` whichever secret was sent.
- `auth token --raw` and `admin token --raw` redact the refresh token, see the [Migration Notes](#cmemc).
    `--include-refresh-token` shows it.
    This applies to all grant types.
- The output of `auth token --raw`, `--decode --raw` and `--ttl --raw` is machine-readable and is not suppressed by `--quiet`.
- `config eval` exports no credential for an interactive connection and points to `auth token` for tools that need one.
    The hint is printed on stderr, since the shell evaluates everything on stdout.
    `config eval` and `config get` do not report the secret of the default machine client for an interactive connection that names none, so `config eval` prints `unset OAUTH_CLIENT_SECRET` there.
- The help text of the `config` command group is structured by who runs the command and names the interactive grants first.

**v26.3.1 of cmemc deprecates the following functionality:**

- `admin token` is deprecated in favor of `auth token`.
    The command still works and runs `auth token`.
- `OAUTH_GRANT_TYPE=password` is deprecated in favor of `authorization_code` and is scheduled for removal in 27.2.0.
    A connection that uses it warns once per run, and `-q` silences the warning.

**v26.3.1 of cmemc ships the following fixes:**

- `graph validation inspect` and `graph validation execute --inspect` fetch the titles in the violation table with a single request, instead of one more request per distinct constraint source.
    A blank node or empty constraint source, for example of an anonymous property shape, is shown as it is, instead of failing the whole table with a client error.

**v26.3.0 of cmemc adds the following new features:**

- `admin companion` commands
    - `admin companion export` and `admin companion import` back up and restore the Companion conversation history as a ZIP archive.
- `project variable` command group
    - The command group manages the execution variables of tasks next to project variables.
    - `create --task PROJECT:TASK` creates an execution variable on a task, with tab completion of the tasks of all projects.
    - `get`, `update` and `delete` accept execution variable IDs in the form `PROJECT:TASK:VARIABLE`.
    - `list` shows execution variables with their task and states the scope of every variable.
        It also shows the read-only global variables, with the scope `global` and their name as ID.
    - `list` and `delete` filter variables by `scope` (`project` or `execution`), by `task` (`PROJECT:TASK`) and by `type` (`value` or `template`).
    - `create --sensitive` and `update --sensitive/--no-sensitive` set the sensitive flag of a variable.
        `list` marks sensitive variables, lists them without their value and filters by `sensitive`.
        `get` refuses to read the value or template of a sensitive variable, and `update --no-sensitive` needs a new `--value` or `--template`.
    - When a variable cannot be deleted because it is still used, `delete` names all variables and tasks that use it.
    - `delete` warns when it deletes an execution variable of a workflow that tasks of the workflow still use, since a run then needs the variable as `--parameter`.
    - `delete` skips global variables that `--all` or `--filter` select and reports each as skipped.
    - `list` shows the errors the server reports for single variables, for example a template that cannot be resolved.
    - The commands ask for an upgrade of Corporate Memory, instead of failing with `404 Not Found`, if Build is too old to read all variables.
- `workflow` commands
    - `workflow execute` and `workflow io` run workflows with execution variables:
        - `-p/--parameter NAME VALUE` overrides the default value of an execution variable for this run only, with tab completion of the variables the given workflows need.
        - `--parameter-file` reads the overrides from a JSON file, and a name given with `--parameter` wins.
        - A warning names overrides that a workflow does not use or define.
        - Workflows started by a scheduler cannot take overrides and always use the default values.
    - `workflow variables` lists the execution variables a workflow run needs: whether each is required, its default, and the tasks that use or set it.
- `project rule-block` command group
    - The command group manages reusable transformation rule blocks and needs Corporate Memory 26.2 or later.
    - `list` lists rule blocks with ID, port count and label, and `--filter` supports `project`, `regex`, `tag`, `usage` (used or unused) and `deprecated`.
    - `inspect` shows the complete rule block as a key/value table, and `--key` supports the `a.b[i].c` notation and is shell-completed.
    - `open` opens rule blocks in the rule block editor.
    - `create` creates an empty rule block with ID, label and description.
    - `update` updates any key shown by `inspect`, including port labels and the deprecation state.
    - `export` and `import` round-trip rule blocks as relocatable JSON files, so they can be version controlled and copied between projects.
        `--without-userdata` on `export` excludes creation and modification timestamps and account names.
        `import` skips existing rule blocks unless `--replace` is given, and `--id` imports under a different ID.
    - `usage` lists the tasks that reference a rule block, directly and indirectly.
    - `delete` refuses to delete a rule block that other tasks reference and lists them.
        `--with-dependent-tasks` deletes the rule block together with everything that depends on it.
        A bulk delete checks every selected rule block first and deletes nothing if one of them is used.
    - `eval` evaluates a rule block against the input examples stored with it.
- `admin logs` command group
    - The command group reads the in-memory log buffers of the backends.
    - `admin logs list` outputs the most recent log lines of the `explore` and `build` jobs, merged by time, as a table, as plain log lines (`--plain`) or as JSON (`--raw`).
        - Filters for `level` (the given level and above), `logger` (prefix), `contains` (substring), `job`, `newer-than` and `older-than`.
        - `newer-than` and `older-than` accept a duration (`5m`), a clock time meaning that time today (`09:03:50`) or an ISO 8601 timestamp.
            A value without a time zone is read as local time.
        - A result that is shorter than what the buffers hold says so and names `--limit`.
        - A job that cannot answer is reported with the reason and does not hide the lines of the others.
    - `admin logs list --follow` outputs new log lines as they arrive.
        The table is updated in place on a terminal, and lines are appended when the output is piped or redirected.
        It warns when the answering instance changed or when lines were dropped before they could be read.
    - `admin logs status` shows whether lines are captured, at which level, which time span the buffer covers and which loggers are excluded, for all jobs as one structure keyed by job (`--key build.capacity`).
- `package` commands
    - Solution packages can ship Explore application views:
        - A project package declares a view with a file spec of `file_type` `view`, a `view_id` and the `file_path` of the JSON file that `admin view export --id ID --output-file views/ID.json` writes.
        - `package build` refuses a view file that holds several views or another view than the manifest declares, a package that declares the `default` view, a vocabulary package that declares a view, more than 20 views per package and a view file above 1 MiB.
        - `package install` creates the views after the graphs and the projects of the package, refuses a view that already exists unless `--replace` is given, and leaves no view behind when the installation fails.
        - `package uninstall` removes the views before the projects and the graphs, and `package export` writes each view as it currently stands in Corporate Memory.
        - Installing a package that declares a view needs Corporate Memory 26.2 or later and this cmemc release.
            An older cmemc reports such a package as using an unsupported file type.
    - `package install --skip-installed` skips the installation if the package is already installed in the requested version.
        Combine it with `--replace` to upgrade or downgrade a package that is installed in another version.
    - `package install` enforces the version constraints a package declares on its dependencies:
        - A dependency can declare a `version_constraint`: `>=x.y.z`, `<=x.y.z`, `^x.y.z` (compatible range) or `*` for marketplace packages, and `>=`, `<=` or `*` for Python packages.
        - A dependency that is not installed yet is installed at the newest version that satisfies its constraint, and one that is installed at a satisfying version is left untouched.
        - If an installed dependency violates its constraint, the installation fails before anything is installed and names the dependency, the constraint, the installed version and the `--force-dependencies` option.
        - `--force-dependencies` upgrades or downgrades such a dependency to a satisfying version instead, and warns about installed packages whose own constraint the new version violates.
        - Two dependencies that require incompatible versions of the same package fail the installation, even with `--force-dependencies`.
    - `package dependencies` shows the dependency tree of the installed packages:
        - One tree per installed package that nothing else requires, for marketplace packages and Python packages alike.
        - Each package shows its type (`project`, `vocabulary` or `python`), and each dependency the declared constraint, the installed version and whether it is `satisfied`, `violated` or `missing`.
        - A package shown before is marked `[see above]`, and a dependency cycle ends in `[cycle]`.
        - A `PACKAGE_ID` limits the output to the tree of that package.
        - `--raw` outputs the whole tree as JSON, flat and nested, with a `violations` list of every violated and missing dependency.
- `dataset download` command
    - The new `--filename-template` option builds the output file name from the placeholders `{{file}}`, `{{project}}`, `{{dataset}}`, `{{connection}}` and `{{date}}`, as an alternative to an output path.

**v26.3.0 of cmemc introduces the following changes:**

- `package install` refuses an installation or replacement that would violate the version constraint of an already installed package.
    - The refusal happens before anything is changed and names each affected package, its constraint and the version that would break it.
    - `--force-dependencies` installs anyway and warns about every installed package it broke.
    - Replacing a package reinstalls a dependency that only this package held at a version satisfying its constraint, never at the latest published one.
    - `package uninstall` is unchanged: a package that others depend on can still be removed, and the gap shows up in `package dependencies` as `missing`.
- `package build` stamps a `build_timestamp` (UTC, ISO 8601, second precision) into the archive manifest when the manifest in the package directory carries none.
    An existing value is kept and the source manifest file is never modified.
    `package inspect` lists the field of a stamped archive.
- `project variable delete --all` and `--filter project` also delete the execution variables of the tasks, see the [Migration Notes](#cmemc).
- `workflow execute` and `workflow io` do not start a workflow as long as an execution variable it requires has no value, and name the missing variables instead.

**v26.3.0 of cmemc ships the following fixes:**

- `package install`
    - Tasks that cannot be loaded in the installed projects are reported as warnings, as `project import` does, instead of being installed silently.
        This covers the projects of the package and of every dependency installed or reinstalled along with it.
    - A package directory given as a relative path like `.` with an extracted project directory is installed, instead of failing with `File exists`.
- `workflow io` accepts a workflow of workflows whose variable input or output sits in a nested workflow again, and `workflow list --filter io` lists it.
- `--all` combined with `--filter` or IDs is rejected as a usage error, instead of silently ignoring the filter or IDs and acting on all objects, see the [Migration Notes](#cmemc).
- `dataset download` accepts an omitted output path again, as the command help always stated.
    The file is then saved to the current directory with the name of the remote file resource.
- `project variable get`, `update` and `delete` reject a variable ID with a wrong number of parts and name the accepted forms, instead of ignoring the surplus part.
- `graph import` enumerates all files including the skipped ones, and `--replace` reports `added` instead of `replaced` for graphs that did not exist before.
    Files are imported in alphabetical order, and skipped files are reported as `skipped (graph exists)`.
- A command whose output is piped into a reader that stops reading, such as `head`, no longer reports a broken pipe as an error.
- Shell completion no longer prints a Python traceback when the value of an earlier option is refused.

## Docker Orchestration v26.3.0

The Docker Orchestration is released with the overall version of Corporate Memory.
See [Docker Orchestration](../../../deploy-and-configure/configuration/docker-orchestration/index.md) for its configuration.

**v26.3.0 of the orchestration adds the following new features:**

- **DataIntegration:**
    - `DATAINTEGRATION_AI_MCP_REVIEWGATE` (default `true`) holds irreversible actions of the MCP tools back for review by a user.
    - `DATAINTEGRATION_CHANGE_JOURNAL` selects the change journal behind the **Changes** view: `fileChangeJournal` (default), `inMemoryChangeJournal`, or `emptyChangeJournal`, which switches off the journal and the review.
    - `DATAINTEGRATION_COMPANION_ENABLED` (default `true`) switches the Companion integration of DataIntegration on or off.
- **Companion:**
    - `conf/explore/application-llm.yml` configures the OpenRouter, Anthropic, OpenAI and Mistral providers at once, so Companion can switch between them at runtime.
    - Added the language model profiles `llm-openai-gpt62sol`, `llm-anthropic-sonnet55`, `llm-openrouter-ergo10`, `llm-openrouter-gemini4neon` and `llm-mistral-large4`.
    - `EXPLORE_COMPANION2_STORAGE` selects where the conversations are kept: `JDBC` (default) or `FILE`.
    - `EXPLORE_AI_WEBSEARCH` (default `false`) lets the provider search the web while it answers, with the OpenRouter, Anthropic and OpenAI profiles.
        The provider bills every search, and on OpenAI the search is not restricted per agent, see the [Migration Notes](#docker-orchestration).
- **Marketplace:**
    - `MARKETPLACE_KEYCLOAK_ADMIN_GROUP` names the Keycloak group of the Marketplace administrators and defaults to `AUTHORIZATION_ABOX_ADMINGROUP`.
- **Make targets:**
    - `make -s cmemc CMEMC_ARGS="graph list"` runs any cmemc command, and the cmemc targets are part of the distribution now.
    - `make backup-companion` and `make restore-companion` export and import the Companion conversations.
        Both are part of `make backup` and `make restore`.
- **Memory:**
    - Added `README.memory.md`, which describes how the memory profiles are sized and which one to select, and that only the `16g` and `32g` profiles are shipped.

**v26.3.0 of the orchestration introduces the following changes:**

- Updated the component images to Explore v26.3.0, DataIntegration v26.3.0, cmemc v26.3.0, Marketplace v26.3.3, GraphDB 11.5.3 and Tentris v1.7.0, together with the eccenca DataIntegration plugins v4.1.0 and the eccenca Marketplace packages v1.2.0.
    The Tentris image is pulled from a mirrored location.
- **Keycloak:**
    - Keycloak runs from the eccenca image `eccenca-keycloak:v26.8.2-1`, which contains the login theme v2.5.2, instead of the mirrored upstream image with bind mounts.
        The theme submodule and `conf/keycloak/healthCheck.java` are removed, and the healthcheck and `start --optimized` come from the image.
        The truststore is mounted read-only, and the container runs with a read-only root file system and `no-new-privileges`.
    - A `KEYCLOAK_IMAGE` that points to an upstream Keycloak image no longer starts, because the start command, the healthcheck and the login theme come from the eccenca image, see the [Migration Notes](#docker-orchestration).
    - The `cmemc` client of the shipped Keycloak realm allows the interactive login with `cmemc auth login`: the authorization code flow with PKCE (`S256`) on the loopback callbacks `http://127.0.0.1:26362/callback` to `http://127.0.0.1:26366/callback`, and the device authorization grant.
        Existing installations need to update the client, see the [Migration Notes](#docker-orchestration).
    - The clients `cmem` and `graph-insights` of the shipped Keycloak realm require PKCE (`S256`) for the authorization code flow.
    - `make restore-keycloak` removes the named volume before it recreates the container, then waits for PostgreSQL and restarts Keycloak.
        Before, the first request of Keycloak failed with a closed connection.
- **Backup and restore:**
    - `make restore` and `make restore-keycloak` ask for consent, so unattended runs have to set `CO_I_KNOW_WHAT_I_DO=true`.
        `make restore` of a backup without Companion data fails in its last step, see the [Migration Notes](#docker-orchestration).
- **Apache httpd and HTTPS:**
    - Apache httpd runs from the distroless image `eccenca-apache2` v2.4.72-1, which contains httpd and its modules including `mod_auth_openidc`, but no shell, see the [Migration Notes](#docker-orchestration).
        `docker compose exec apache2` no longer works, use `docker debug` or `docker cp` instead.
        `mod_proxy_html` and `mod_xml2enc` are removed, the healthcheck runs `httpd -t`, and the SSL make targets run openssl from `OPENSSL_IMAGE`.
    - `make start-with-selfsigned-ssl` runs `make bootstrap` as well.
- **DataIntegration and Explore:**
    - `DATAINTEGRATION_AI_MCP_READONLY` defaults to `false`, so the MCP write tools of `/dataintegration/mcp` are offered behind the review gate, see the [Migration Notes](#docker-orchestration).
    - CORS no longer allows every website (`*`), see the [Migration Notes](#docker-orchestration).
        DataIntegration sends no CORS headers (`cors.enabled = false`), and Explore allows `DEPLOY_BASE_URL` only (`http.cors.allowedOrigins`).
    - Explore and the Graph Insights extension configure the OAuth2 client provider with `issuer-uri` (OIDC discovery).
        The container variable `OAUTH_ISSUER_URI` of the Graph Insights extension replaces `OAUTH_ISSUER_URL`.
    - `conf/explore` is mounted read-only.
- **Companion:**
    - `EXPLORE_AI_APIKEY` is replaced by one key per provider: `EXPLORE_AI_APIKEY_OPENROUTER`, `EXPLORE_AI_APIKEY_ANTHROPIC`, `EXPLORE_AI_APIKEY_OPENAI`, `EXPLORE_AI_APIKEY_MISTRAL` and `EXPLORE_AI_APIKEY_BEDROCK`.
        An `EXPLORE_AI_APIKEY` left in place is ignored, and the provider answers with `401`, see the [Migration Notes](#docker-orchestration).
    - The `llm-*` profiles name only the provider and the model, and all other settings are in `application-llm.yml`.
        A `config.env` that sets `EXPLORE_SPRING_PROFILES` has to add `llm` before the selected profile, see the [Migration Notes](#docker-orchestration).
    - The configuration of Companion moved from `companion2.*` to `companion.*`, see the [Migration Notes](#docker-orchestration).
    - OpenAI and OpenRouter are called through the Responses API.
        Custom profiles have to move their keys to `spring.ai.<provider>.responses`, see the [Migration Notes](#docker-orchestration).
    - The templates `config.env` and `config.ssl.env` use `llm-openai-gpt62sol`, which is also the fallback of `application-llm.yml`.
        `default.env` still ships `llm-disabled`, which now also switches off Companion in DataIntegration.
        `llm-ollama` names `qwen3.8:27b`.
    - The README documents two pitfalls: OpenRouter answers with `402` when the credit left on the key does not cover `max-output-tokens`, and an empty `EXPLORE_AI_APIKEY_*` stops Explore at startup, even with `llm-disabled`.
        Keep `changeme` for unused providers.
- **Marketplace:**
    - `MARKETPLACE_URLS` is a comma-separated list instead of a JSON array, see the [Migration Notes](#docker-orchestration).
- **Memory:**
    - The Java options of DataIntegration, Explore, Graph Insights and GraphDB are composed of `*_DEFAULT`, `*_MEM` and `*_APPEND`.
        `*_JAVA_TOOL_OPTIONS` and `GRAPHDB_JAVA_OPTS` are no longer read, see the [Migration Notes](#docker-orchestration).
    - The Java memory settings of all `config.mem.*.env` profiles are revised: fixed caps for the memory outside the heap, a container request equal to the limit, and limits rebalanced to stay below the size of the host.
        GraphDB uses `-Xmx31g` in the `128g` profile.
    - `/tmp` of DataIntegration, Explore, Marketplace and cmemc is a named volume instead of a tmpfs.
        A tmpfs counts against the memory limit of the container, so a full one got the container killed for running out of memory.
        The DataIntegration cache moves to the new volume `build_home_volume`.

**v26.3.0 of the orchestration removes the following functionality:**

- Removed `make installoidc`, since the Apache httpd image contains `mod_auth_openidc`.
- Removed the language model profiles of superseded and dropped models.
    A deployment that still names one starts and, with the `llm` profile active, falls back to `application-llm.yml`, which needs `EXPLORE_AI_APIKEY_OPENAI`.
    The [Migration Notes](#docker-orchestration) list the replacements.
- Removed `llm-bedrock-sonnet` without replacement, see the [Migration Notes](#docker-orchestration).
- Removed the deprecated `authorization.access-conditions.graph` properties of Explore.
- Removed the unused variables `PROXY_ADDRESS_FORWARDING`, `DATAINTEGRATION_BASE_FILE`, `BOOTSTRAP`, `KC_ADMIN` and `KC_ADMIN_PASSWORD`.
    `KC_ADMIN` and `KC_ADMIN_PASSWORD` never set the password of the Keycloak admin user.
- Removed `MARKETPLACE_CMEM_INSTALLATION_GROUP`, which Marketplace no longer reads.
- Removed the `cadvisor` container of the `metrics` extension, so the container metrics of the Docker dashboard stay empty.

**v26.3.0 of the orchestration ships the following fixes:**

- The distribution archive contains `MIGRATION.md`, and the README and the changelog refer to it.
- `config.ssl.env` and `config.ssl-letsencrypt.env` list `MARKETPLACE_SESSION_SECRET` with the other mandatory passwords, so HTTPS setups no longer keep the default `changeme`.
- `make dhparam` referenced the undefined `APACHE2_VERSION`.
- `make ssl-genkey` creates `key/`, `csr/` and `certs/`, so it also works for a `DEPLOYHOST` other than `docker.localhost`.
- `make disable-extension` failed on newer `docker compose` versions with `has neither an image nor a build context specified`.
    It now passes the base `docker-compose.yml` as well and honors `DEST`.
- The `metrics` extension mounts the Grafana dashboards under `/etc/grafana/dashboards`, since current runc refused the nested mount and Grafana did not start.
- The `jupyter` extension protects only `/jupyter` with `mod_auth_openidc` instead of using an exclude list, and its OIDC URLs follow `DEPLOY_BASE_URL`.

## Helm Chart v6.3.0

The Helm chart `cmem` deploys Corporate Memory on Kubernetes and has a version of its own.
Version 6.3.0 of the chart ships the component images of Corporate Memory 26.3.
See [Scenario: Kubernetes Deployment](../../../deploy-and-configure/installation/scenario-k8s-deployment/index.md) for the installation, and the `README.md` and `values.yaml` of the chart for all values.

**v6.3.0 of the Helm chart adds the following new features:**

- **DataIntegration:**
    - `dataintegration.config.mcp.reviewGate` (default `true`) holds irreversible actions of the MCP tools back for review by a user.
    - `dataintegration.config.changeJournal` selects the change journal behind the **Changes** view: `fileChangeJournal` (default), `inMemoryChangeJournal` or `emptyChangeJournal`.
    - `dataintegration.config.companion.enabled` switches the Companion integration of DataIntegration on or off and follows `explore.companion.enabled` by default.
    - `dataintegration.config.maxUriLength` (default `200k`) sets `akka.http.parsing.max-uri-length`.
    - `dataintegration.config.exploreHealthWaitingTime` (default `480`) replaces the hard coded `240`.
    - `dataintegration.config.cors.*` configures CORS for DataIntegration.
    - `dataintegration.config.javaLoggingOptions` (default empty) takes JVM diagnostic options, such as a heap dump on `OutOfMemoryError`, see the example in `values.yaml`.
- **Explore:**
    - `explore.config.corsAllowedOrigins` (default `[]`) lists further origins that may send cross-origin browser requests to Explore, in addition to `DEPLOY_BASE_URL`.
    - `explore.config.proxy.*` (`cacheSelectiveInvalidation`, `cacheInvalidationCron`, `maxCBDDepth`, `languagePreferences`) sets the label resolution of Explore, with unchanged defaults.
    - `explore.config.logLevels` sets the log levels of Explore by logger name, with unchanged defaults.
    - `explore.store.graphdb.useDirectTransfer` (default `true`) and `explore.store.graphdb.importDirectory` (default `/data/import`) make two settings configurable that were hard coded before.
    - `explore.store.http.*` connects a generic SPARQL 1.1 store over HTTP as backend, for example Oxigraph or QLever, with an optional bearer token in the Explore Secret.
    - `explore.store.tentris.*` connects Tentris as backend.
    - `explore.config.secureCookie` (default `true`) and `explore.config.sameSite` (default `Lax`) set the session cookie of Explore.
        Both have no effect yet, since Explore ignores the session cookie settings.
- **Companion:**
    - The OpenAI, Anthropic, OpenRouter and Mistral providers are configured at once from `explore.companion.providers.*`, with API key, model, timeouts and token limits, as in `application-llm.yml` of the Docker Orchestration.
        `explore.companion.provider` names the default provider, `openai` with `gpt-6.2-sol` by default, and the API keys are stored in the Explore Secret as `EXPLORE_AI_APIKEY_*`.
    - `explore.companion.storage` selects where the conversations are kept: `JDBC` (default) or `FILE`.
    - `explore.companion.websearch` (default `false`) lets OpenAI, Anthropic and OpenRouter search the web while they answer.
        The provider bills every search, and on OpenAI the search is not restricted per agent.
    - `explore.companion.audioTranscription` switches the audio transcription, which only OpenAI serves, and `explore.companion.mcp` sets the allowed tools per MCP connection.
- **Marketplace:**
    - `marketplace.config.mcpReadOnly` (`ECC_MARKETPLACE_MCP_READ_ONLY`, default `true`) restricts the Marketplace MCP server to read-only tools.
- **Ingress:**
    - `ingress.dataintegrationMcpMetadata` (default `true`) adds a second Ingress with `ingress.className: nginx`, which routes `/.well-known/oauth-protected-resource/dataintegration/mcp` to DataIntegration instead of Explore.
        MCP clients look up the OAuth metadata of the DataIntegration MCP endpoint there.
- **Bootstrap, backup and restore:**
    - `bootstrap.persistence.tempDirSize` (default `500Mi`) sizes the cache directory of the bootstrap, with `XDG_CACHE_HOME` set to `/tmp/cache`.
    - `bootstrap.packages.*` installs Marketplace packages with `cmemc package install` during the bootstrap, disabled by default, see the `README.md` of the chart.
    - The optional CronJob `cmemc-backup` (`backup.*`, disabled by default) exports the graphs, the DataIntegration workspace, the Companion data and the list of Graph Insights snapshots with cmemc to a separate backup PVC, and keeps the newest `backup.keep` backups.
    - The suspended CronJob `cmemc-restore` (`restore.*`) restores the newest or a named backup, see the `README.md` of the chart.
- **Metrics:**
    - `dataintegration.config.metrics.serviceLabels` and `explore.config.metrics.serviceLabels` (default `{}`) set additional labels on the metrics Services, for example for monitoring stacks that discover Services by label.

**v6.3.0 of the Helm chart introduces the following changes:**

- Updated the component images to DataIntegration v26.3.0, Explore v26.3.0, Marketplace v26.3.3, cmemc v26.3.0 and Graph Insights v20.1.0-1, together with the eccenca DataIntegration plugins v4.1.0 and the eccenca Marketplace packages v1.2.0.
- CORS no longer allows every website (`*`): DataIntegration (`cors.config.allowOrigins`) and Explore (`http.cors.allowedOrigins`) allow `DEPLOY_BASE_URL` only, see the [Migration Notes](#helm-chart).
- **DataIntegration:**
    - `dataintegration.config.mcp.readonly` defaults to `false`, so the MCP write tools of `/dataintegration/mcp` are offered behind the review gate, as in the Docker Orchestration, see the [Migration Notes](#helm-chart).
    - CORS is disabled by default (`dataintegration.config.cors.enabled: false`), as in the Docker Orchestration, since DataIntegration is called only from its own origin behind the ingress.
    - `dataintegration.config.maxUploadFileSize` defaults to `4096MB` instead of `1024MB`, like Explore.
    - The MCP and Companion settings are rendered even if the Mapping Creator is disabled.
        Before, they were dropped together with it.
- **Explore:**
    - The OAuth2 client provider is configured with `issuer-uri` (OIDC discovery), as in the Docker Orchestration.
        Explore needs to reach `global.keycloakIssuerUrl` on startup, see the [Migration Notes](#helm-chart).
    - `explore.config.marketplaceMcp` defaults to `true`: Explore registers the Marketplace MCP endpoint as soon as Marketplace is enabled and `marketplace.config.mcp` is not `false`, see the [Migration Notes](#helm-chart).
    - The OAuth2 redirect URI and the Graph Insights data platform URL of Explore use `explore.config.backendContextPath` instead of a hard coded `/dataplatform`.
- **Marketplace:**
    - `marketplace.config.keycloakAdminGroup` accepts a comma-separated list of Keycloak groups, for example `elds-admins,package-publishers`.
        A member of any one of them may publish and delete packages.
    - `marketplace.config.keycloakAdminGroup` defaults to empty and then uses `explore.config.authorizationAboxAdminGroup`, as in the Docker Orchestration, see the [Migration Notes](#helm-chart).
    - `marketplace.config.marketplaceUrls` is a comma-separated list instead of a JSON array.
        An empty value configures no remote marketplace.
    - The defaults follow the Docker Orchestration: `marketplace.config.marketplaceUrls` is `https://eccenca.market,https://marketplace.eccenca.dev`, `marketplace.config.localMarketplace` is `"true"` and `marketplace.config.mcp` is `true`, see the [Migration Notes](#helm-chart).
    - The liveness and readiness probes of Marketplace are enabled by default, see the [Migration Notes](#helm-chart).
    - The defaults for the persistence and the temporary files of Marketplace are raised to `1Gi`: `marketplace.persistence.resources.requests.storage`, `marketplace.persistence.emptyDirSize` and `marketplace.persistence.tempDirSize`.
    - `marketplace.initContainer.bootstrapPackages.tempDirSize` defaults to `512Mi`, for the new Marketplace packages.
- **Graph Insights:**
    - Graph Insights logs at `WARN` by default, instead of `DEBUG` for the root logger, `org.springframework` and `org.springframework.security`.
        Set log levels per logger in `graphinsights.config.logLevels`.
    - The `emptyDir` of the CA certificates of Graph Insights uses `graphinsights.config.CACertDirectoryEmptyDirSizeLimit` like the other components.
        Before, it was unlimited.

**v6.3.0 of the Helm chart deprecates the following functionality:**

- The JSON array format of `marketplace.config.marketplaceUrls` (`'["https://eccenca.market"]'`) is still accepted by Marketplace, with a startup warning, and will be removed in a future release.
- `explore.companion.model` is replaced by `explore.companion.provider`.
    It is still used if `provider` is left at `openai`.
- `explore.config.applicationProxy` is replaced by `explore.config.proxy.*`.
    Keys still set in it are merged over `explore.config.proxy` instead of replacing the whole `proxy` block, see the [Migration Notes](#helm-chart).

**v6.3.0 of the Helm chart removes the following functionality:**

- Removed `marketplace.config.cmemInstallationGroup`, since Marketplace no longer reads `ECC_MARKETPLACE_CMEM_INSTALLATION_GROUP`.
- Removed the deprecated `AUTHORIZATION_ABOX_ACCESSCONDITIONS_GRAPH` of Explore, as in the Docker Orchestration.
- Removed the `SPRING_SECURITY_OAUTH2_CLIENT_REGISTRATION_KEYCLOAK_*` environment variables of Explore, which repeated the `application.yml`.

**v6.3.0 of the Helm chart ships the following fixes:**

- **DataIntegration:**
    - `metrics.enabled` in `dataintegration.conf` followed `explore.config.metrics.enabled` instead of `dataintegration.config.metrics.enabled`, and `port`, `prefix` and `appName` of `dataintegration.config.metrics` were ignored, see the [Migration Notes](#helm-chart).
    - `-XX:MaxMetaspaceSize=512M` was added to `JAVA_TOOL_OPTIONS` a second time, which overrode a different value in `dataintegration.config.javaToolOptions`.
    - The `provisioning-data` init container never created the reports folder, since it checked for the plugin name `file` instead of `fileExecutionReportManager`.
    - The `provisioning-data` init container creates the JVM temp folder (`dataintegration.temp.jvmTempFolder`).
        Before, every Java process warned `java.io.tmpdir directory does not exist`.
    - The `provisioning-data` init container mounts the data volume like the main container: with `dataintegration.persistence.subPath`, and not at all if `dataintegration.persistence.enabled` is `false`.
        Before, it referenced a volume that does not exist in that case.
    - `dataintegration.config.executionReportManager.plugin: inMemoryExecutionReportManager` renders its `retentionTime`.
        Before, the section was written to `workspace.reportManager.inMemory` instead of `workspace.reportManager.inMemoryExecutionReportManager`, so the default retention time was used.
    - The DataIntegration ServiceMonitor uses `dataintegration.config.metrics.ServiceMonitorLabels` like Explore, instead of the hard coded `release: kubestack`.
    - Removed the `dir` of `workspace.provider.backend`, which the backend workspace provider does not read, and the deprecated `plugin.blacklist = "GeoLocationTypeDiscoverer"`, since the image disables this plugin by default.
- The default Companion provider is written to `spring.ai.model.chat`.
    `explore.companion.model` was written to `spring.ai.chat.client.model.chat`, which Spring AI does not read.
- `timeoutSeconds` of the liveness and readiness probes of DataIntegration and Explore is rendered.
    It was documented in `values.yaml` with the default `10` but ignored, so Kubernetes used its default of 1 second.
- The Marketplace probe paths were prefixed with `marketplace.service.contextPath` twice (`/marketplace/marketplace/api/info`).
    `marketplace.probes.*.path` is `/api/info` now.

## Migration Notes

!!! info "Backward and Forward Compatibility"

    We do not guarantee forward compatibility for configuration, data or projects.
    I.e. importing a project created with DataIntegration v26.3.0 into DataIntegration v26.2.0 (or older) might not work.

    Backward compatibility will be ensured or migration paths explained.
    I.e. projects created with DataIntegration v26.2.0 can be imported into DataIntegration v26.3.0.

### eccenca DataIntegration

- **OAuth configuration:** Startup fails if OAuth is enabled but `user.manager.web.plugin` is not set to `oauthUserManager`.
    Installations that enable OAuth without that setting have to add it.
- **OAuth client secret:** DataIntegration no longer ships the default client secret `secret`.
    Installations whose authorization server expects this secret have to set `oauth.clientSecret` explicitly.
    A public client, such as the client `cmem` of the shipped Keycloak realm, needs no secret.
    DataIntegration warns at startup if `oauth.clientSecret` is still set to the former default.
- **Super user client secret:** A super user configured with `workbench.superuser.client` no longer inherits the default client secret.
    Set `workbench.superuser.clientSecret` explicitly, otherwise the schedulers do not start.
- **Send email operator:** For SSL/TLS connections, the certificate of the SMTP server has to match the configured host name.
    Sending to a server whose certificate does not match fails with a certificate error after the upgrade.
    Either configure the host name the certificate was issued for, or disable the new advanced parameter **Verify server host name** of the operator.
- **Neo4j dataset:** Writing typed entities requires Neo4j 5.24 or newer.
- **Scala script task:** The deprecated **Script (deprecated)** task was removed.
    Projects that contain script tasks fail to load these tasks.
    Use native Python plugins instead.
- **Execute transform activity:** The `limit` parameter was removed.
    Set **Input limit** on the transform task instead, which counts input entities rather than output entities.
- **Task API:** Legacy task payloads and unknown keys are rejected with a `400`.
    Clients that send the task specification at the top level, parameters directly below `data`, or undeclared attributes and parameters need to send the documented task JSON.
- **MCP server:** The `workflow_execute` tool no longer runs a workflow directly, but stages the request as a proposed change to be reviewed in the **Changes** view.
    Set `com.eccenca.di.assistant.McpConfig.reviewGate = false` in the Build configuration to keep running workflows without review.
- **Companion integration:** `apiBasePath` of `com.eccenca.di.assistant.CompanionConfig` defaults to `/dataplatform/api/companion/interactive`.
    Set the same-origin base path of the deployment, and update Companion V1 overrides that end in `/api/companion`.
    Journal conversation lookups append `/conversations` to this base path.
- **Templating:** The `Simple` and `Velocity` template engines of the SPARQL tasks will be removed in release 28.1.
    Migrate affected tasks to the `Jinja` template engine.

### eccenca Explore

- **Backup:** Create a backup before the upgrade, for example with cmemc:

    ```bash
    cmemc admin store export backup.zip
    ```

- **New actions and bootstrap data:** 26.3 adds the actions `:LogRetrieval` and `:Explore-Companion-Admin` and updates the shipped vocabularies.
    Update the bootstrap data after the upgrade, for example with cmemc:

    ```bash
    cmemc admin store bootstrap --import
    ```

    Reading, exporting and deleting the conversations of all users in the **History** tab of **Companion management**, and backing them up and restoring them, now needs `:Explore-Companion-Admin`.
    Users who did this with `:Explore-Companion-Manage` alone need the new action, see [Access Conditions](../../../deploy-and-configure/configuration/access-conditions/index.md).

- **SHACL placeholder `shuiMainResource`:** The placeholder is deprecated and resolves to the same value as `{{shuiResource}}`, to allow a soft migration.
    Queries that still use it will fail in a future release.
    SHUI query templates, value queries and charts that rely on `{{shuiMainResource}}` pointing to the resource the form is opened on need to be checked.
    The following query lists where the placeholder is used; it scans all graphs, so limit it to the shape graphs on large deployments:

    ```sparql
    SELECT ?g ?s ?p
    WHERE {
      GRAPH ?g { ?s ?p ?q }
      FILTER(isLiteral(?q) && CONTAINS(STR(?q), "shuiMainResource"))
    }
    ```

    Use `{{shuiResource}}` instead.
    In sub-shapes, determine the parent resource inside the query.

- **Workflows triggered on save:** Workflows that are triggered on save with the resource as payload start once for every saved resource, including changed sub-resources, and no longer start when a resource is saved without edits.
- **SKOS note property shapes:** The property shapes **ScopeNote**, **HistoryNote** and **EditorialNote** wrote their values to the generic `skos:note`.
    They now use `skos:scopeNote`, `skos:historyNote` and `skos:editorialNote`, so notes created with them earlier are shown as generic notes.
    The following query lists resources with generic notes; it scans all graphs, so limit it to the graphs edited with the SKOS or OWL shapes on large deployments:

    ```sparql
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
    SELECT ?g ?s (COUNT(?note) AS ?notes)
    WHERE { GRAPH ?g { ?s skos:note ?note } }
    GROUP BY ?g ?s
    ```

    Consider moving these notes to the more specific property.

- **Label properties:** `skos:notation` was added to the default `proxy.labelProperties`, which Explore also uses to build its search indexes.
    Installations that customize `proxy.labelProperties`, usually in `application.yml`, should consider adding `skos:notation` and refreshing custom indexes, see [SPARQL endpoints](../../../deploy-and-configure/configuration/explore/dataplatform/application-full.md#sparql-endpoints).
    Installations with the default need no change.
- **Companion with OpenAI or OpenRouter:** `spring.ai.openai.chat.api` and `spring.ai.openrouter.chat.api` default to `responses`.
    The settings move from `spring.ai.<provider>.chat` to `spring.ai.<provider>.responses`, and `max-tokens` becomes `max-output-tokens`.
    Set the value `chat-completions` to keep the previous endpoint and keys, for example for Ollama, LiteLLM or another OpenAI compatible gateway without a Responses API.
    Anthropic and `chat-completions` keep `max-tokens`.
- **Companion with OpenRouter:** OpenRouter has a configuration of its own and is no longer configured through `spring.ai.openai` with the OpenRouter base URL.
    Set `spring.ai.model.chat: openrouter`, move the API key to `spring.ai.openrouter.api-key`, and move the settings to `spring.ai.openrouter.responses`, see [OpenRouter](../../../deploy-and-configure/configuration/explore/dataplatform/application-full.md#openrouter).

### eccenca Marketplace

- **Self-referencing manifests:** A version stored earlier whose manifest lists its own `package_id` as a dependency no longer loads after the upgrade.
    Check the registry before upgrading and remove or republish the versions the following command lists, run in the data directory:

    ```shell-session
    jq -r 'select(.package_id as $p | any(.dependencies[]?; .package_id == $p)) | input_filename' */*-v*.json
    ```

- **Install routes:** `POST /api/cmem/packages/install/from-marketplace` and `…/from-file` answer with an object (`package_id`, `broken_dependants`) instead of the bare package ID.
    Clients that read the package ID from the response need to read `package_id` now.
- **Language filter:** Selecting several `language` values in `GET /api/packages/paginated` lists only the packages available in all of them, instead of any of them.
- **Marketplace URLs:** The JSON list format of `ECC_MARKETPLACE_MARKETPLACE_URLS` (`["https://eccenca.market"]`) is deprecated as of v26.3.1.
    Change the value to a comma-separated list, for example `https://eccenca.market,https://marketplace.eccenca.dev`.

### cmemc

- `project variable delete --all` and `--filter project` also delete the execution variables of the tasks.
    Use `--filter scope project` to delete project variables only.
- `--all` combined with `--filter` or IDs is rejected as a usage error.
    This affects all `delete` commands as well as `package uninstall`, `package export`, `admin acl export`, `admin view export`, `graph insights update` and `admin migration execute`.
    Scripts that combine these options need to be adjusted.
- `workflow execute` and `workflow io` do not start a workflow as long as an execution variable it requires has no value.
    Scripts that run such workflows need to pass the variables with `--parameter` or `--parameter-file`.
- As of v26.3.1, `OAUTH_CLIENT_ID` defaults to `cmemc` for `OAUTH_GRANT_TYPE=password`, instead of `cmem-service-account`.
    Connections that use the password grant with another client need to set `OAUTH_CLIENT_ID`.
- As of v26.3.1, `admin token --raw` redacts the refresh token.
    Scripts that read the refresh token from this output need to add `--include-refresh-token`.
- As of v26.3.1, `admin token` and `OAUTH_GRANT_TYPE=password` are deprecated.
    Use `auth token` in scripts.
    Change the connection of a personal account to `OAUTH_GRANT_TYPE=authorization_code` with `OAUTH_USER`, and log in with `cmemc auth login`.

### Docker Orchestration

- **Java options:** The single Java options variable of DataIntegration, Explore, Graph Insights and GraphDB is split into three variables, which are joined in this order:
    - `*_DEFAULT`, the fixed options, set in `default.env`
    - `*_MEM`, the memory options, set in `config.mem.*.env`
    - `*_APPEND`, the additions of the deployment

    For example, `EXPLORE_JAVA_TOOL_OPTIONS` becomes `EXPLORE_JAVA_TOOL_OPTIONS_DEFAULT`, `EXPLORE_JAVA_TOOL_OPTIONS_MEM` and `EXPLORE_JAVA_TOOL_OPTIONS_APPEND`, and `GRAPHDB_JAVA_OPTS` becomes `GRAPHDB_JAVA_OPTS_DEFAULT`, `GRAPHDB_JAVA_OPTS_MEM` and `GRAPHDB_JAVA_OPTS_APPEND`.
    The JVM applies the last occurrence of an option.
    The old variables are no longer read, so a leftover override is ignored silently.
    Search `config.env`, copies of `config.mem.*.env` and every other environment file of the deployment for them:

    ```bash
    grep -rnE "(DATAINTEGRATION|EXPLORE|GRAPHINSIGHTS)_JAVA_TOOL_OPTIONS=|GRAPHDB_JAVA_OPTS=" .
    ```

    Move each override found this way:

    - Memory sizing, such as `-Xmx`, `-XX:MaxRAMPercentage`, `-XX:MaxMetaspaceSize` or `-XX:MaxDirectMemorySize`, to `*_MEM`
    - Any other option to `*_APPEND`

    `*_APPEND` defaults to `-XX:-UseBASE64Intrinsics`, the mitigation of CVE-2026-114938.
    Setting `*_APPEND` replaces this default, so repeat the option in the value, for example `EXPLORE_JAVA_TOOL_OPTIONS_APPEND=-XX:-UseBASE64Intrinsics -Dmy.flag=true`.
    Options such as `-XX:+UseContainerSupport` are part of `*_DEFAULT` and need not be repeated.
    After a make target has written the `.env` file, check the result with `docker compose config | grep -E "JAVA_TOOL_OPTIONS|GDB_JAVA_OPTS"`.

- **Memory profiles:** The container limits of the memory profiles changed.
    Graph Insights and GraphDB get less memory, so check them if the data barely fitted before, and override `*_CONTAINER_LIMIT` in the `config.mem.*.env` of the deployment if needed:

    | Profile | Graph Insights | GraphDB |
    | --- | --- | --- |
    | `32g` | `4000M` to `2000M` | `18G` to `16G` |
    | `48g` | `5000M` to `3000M` | `30G` to `26G` |
    | `64g` | `5000M` to `3000M` | `43G` to `36G` |
    | `128g` | `5000M` to `4000M` | `100G` to `93G` |

- **Companion API keys:** `EXPLORE_AI_APIKEY` is no longer read.
    Rename it to the variable of the provider the key belongs to:

    - OpenRouter: `EXPLORE_AI_APIKEY_OPENROUTER`
    - Anthropic: `EXPLORE_AI_APIKEY_ANTHROPIC`
    - OpenAI: `EXPLORE_AI_APIKEY_OPENAI`
    - Mistral: `EXPLORE_AI_APIKEY_MISTRAL`
    - A gateway of the deployment, for example for Bedrock: `EXPLORE_AI_APIKEY_BEDROCK`

    Do not set one of them to an empty value, since an empty key stops Explore at startup.
    Leave out the unused ones, which default to `changeme`.
    A custom profile that contains `${EXPLORE_AI_APIKEY}` needs the new name as well.

- **Spring profiles of Companion:** The `llm-*` profiles name only the provider and the model.
    The keys and all other settings are in `conf/explore/application-llm.yml`, the Spring profile `llm`.
    The templates of earlier releases set `EXPLORE_SPRING_PROFILES` without it, so either remove the line from `config.env` to get the default, or add `llm`:

    ```bash
    # before
    EXPLORE_SPRING_PROFILES=${EXPLORE_STORE},${EXPLORE_LLM_PROFILE}
    # after
    EXPLORE_SPRING_PROFILES=${EXPLORE_STORE},llm,${EXPLORE_LLM_PROFILE}
    ```

    - `llm` has to come before `${EXPLORE_LLM_PROFILE}`.
        The last profile wins, so in the other order the defaults of `application-llm.yml` replace the selected model.
    - Keep further custom profiles, for example `graphinsights`, at the end of the list.
    - A deployment with a `conf/explore/application-llm.yml` of its own has to rename the file and its profile, since the file would replace the shipped one.

    The following command lists the affected files:

    ```bash
    grep -rnE "EXPLORE_AI_APIKEY\b|EXPLORE_SPRING_PROFILES=" environments conf/explore
    ```

- **Companion configuration keys:** Companion is configured under `companion.*` instead of `companion2.*`.
    The shipped configuration of earlier releases had no such keys, so this concerns only a custom `application*.yml` in `conf/explore`.
    Rename the top-level key there; the keys below it stay as they are.
    `EXPLORE_COMPANION2_STORAGE` keeps its name.

- **Language model profiles:** Almost all `llm-*` profiles of 26.2 are removed, including the previously recommended `llm-openrouter-sonnet5`, and only `llm-ollama` and `llm-disabled` remain.
    If `EXPLORE_LLM_PROFILE` names a removed profile, set it to the replacement in the table below.
    The shipped value stays `llm-disabled`, and the recommended profile is `llm-openai-gpt62sol` (GPT 6.2 Sol, directly against the OpenAI API), which needs `EXPLORE_AI_APIKEY_OPENAI`.

    A removed profile does not stop Explore: with the `llm` profile active, it starts and answers with the default of `application-llm.yml`, GPT 6.2 Sol through OpenAI.
    If `EXPLORE_AI_APIKEY_OPENAI` is still `changeme`, Explore starts healthy and every Companion request fails with an authentication error of the provider.

    | Removed profile | Replacement |
    | --- | --- |
    | `llm-openrouter-sonnet5`, `llm-openrouter-sonnet45` | `llm-anthropic-sonnet55` |
    | `llm-anthropic-sonnet5`, `llm-anthropic-sonnet45` | `llm-anthropic-sonnet55` |
    | `llm-openrouter-opus5`, `llm-openrouter-opus48` | `llm-anthropic-sonnet55` |
    | `llm-anthropic-opus5`, `llm-anthropic-opus48` | `llm-anthropic-sonnet55` |
    | `llm-openrouter-haiku45` | `llm-anthropic-sonnet55` |
    | `llm-openrouter-gpt56sol`, `llm-openrouter-gpt56terra`, `llm-openrouter-gpt5` | `llm-openai-gpt62sol` |
    | `llm-openrouter-gpt56luna`, `llm-openrouter-gpt5mini` | `llm-openai-gpt62sol` |
    | `llm-openai-gpt56luna`, `llm-openai-gpt5mini` | `llm-openai-gpt62sol` |
    | `llm-openrouter-qwen38-27b`, `llm-openrouter-gptoss120b` | `llm-ollama` |
    | `llm-mistral-large2512` | `llm-mistral-large4` |

    A replacement on another provider reads another key: `llm-anthropic-sonnet55` needs `EXPLORE_AI_APIKEY_ANTHROPIC`, `llm-openai-gpt62sol` needs `EXPLORE_AI_APIKEY_OPENAI`, and `llm-ollama` needs a host that runs the model.
    Opus and Haiku no longer have a profile.

    `llm-bedrock-sonnet` is removed without replacement, since it was never used with the current model generation.
    `EXPLORE_AI_APIKEY_BEDROCK` is still passed to Explore, and `conf/explore/application-llm-ollama.yml` is a worked example of an OpenAI compatible endpoint on chat completions, so a deployment that needs Bedrock can add a profile of its own.

- **Web search:** `EXPLORE_AI_WEBSEARCH` is `false` by default, but the templates `config.env` and `config.ssl.env` set it to `true`.
    The provider bills every search.
    On OpenAI, the search runs through `spring.ai.openai.responses.hosted-tools.web-search` instead of the Companion tool `companion.providers.*.tools.websearch`, so Companion neither lists it among the tools of OpenAI nor withholds it from an agent whose tool filter leaves it out.
    Keep `EXPLORE_AI_WEBSEARCH` at `false` if the restriction per agent matters more than the search.

- **Settings of OpenAI and OpenRouter:** A custom profile that configures `spring.ai.openai.chat` or `spring.ai.openrouter.chat` is no longer read, and the provider is then called without a model.
    Move its keys to `spring.ai.<provider>.responses`, as the shipped profiles do, or stay on chat completions, as described in the [Explore migration notes](#eccenca-explore).
    Remove `reasoning-effort: "none"` and `temperature: 1` from a profile that calls OpenAI directly, since they were only needed on chat completions.

- **Marketplace settings:** `MARKETPLACE_URLS` is a comma-separated list instead of a JSON array.
    Convert the value in `config.env`:

    ```bash
    # before
    MARKETPLACE_URLS=["https://eccenca.market","https://marketplace.eccenca.dev"]
    # after
    MARKETPLACE_URLS=https://eccenca.market,https://marketplace.eccenca.dev
    ```

    An empty list is `MARKETPLACE_URLS=` instead of `MARKETPLACE_URLS=[]`.
    `MARKETPLACE_CMEM_INSTALLATION_GROUP` is no longer read and can be removed.
    The administrators of Marketplace are the members of `AUTHORIZATION_ABOX_ADMINGROUP`, as before.
    Set `MARKETPLACE_KEYCLOAK_ADMIN_GROUP` only for another group, or for several groups separated by commas.

- **Keycloak image:** Keycloak runs from `docker-registry.eccenca.com/eccenca-keycloak`, which contains the start command, the healthcheck and the login theme.
    If `config.env` sets `KEYCLOAK_IMAGE` to an upstream Keycloak image or to a mirror of it, remove the line.
    Otherwise, the container only prints the help of `kc.sh` and exits, and the services that wait for a healthy Keycloak do not start.
    The mounts of `conf/keycloak/eccenca-keycloak-theme` and `conf/keycloak/healthCheck.java` are removed, and the directory of the former theme may be left over after the update and can be deleted.
    The root file system of the container is read-only.

- **Interactive cmemc login:** The [interactive login](../../../automate/cmemc-command-line-interface/configuration/file-based-configuration/index.md#log-in-through-the-browser) of cmemc v26.3.1 (`cmemc auth login`) needs the authorization code flow with PKCE or the device authorization grant on the client `cmemc`.
    The shipped Keycloak realm carries these settings, but it is imported only into an empty PostgreSQL volume, so a new installation has them and an existing one does not.
    The service account login and connections that do not use the interactive grant types are not affected.
    To enable the interactive login in an existing installation, set the following on the client `cmemc` of the realm `cmem` in the Keycloak admin console:

    - **Standard flow:** on
    - **Valid redirect URIs:** `http://127.0.0.1:26362/callback` to `http://127.0.0.1:26366/callback`, five exact entries
    - **Proof Key for Code Exchange Code Challenge Method**, under **Advanced:** `S256`
    - **OAuth 2.0 Device Authorization Grant:** on

    Alternatively, set them with `kcadm.sh` and the password of the Keycloak user `admin`:

    ```bash
    docker compose exec keycloak /opt/keycloak/bin/kcadm.sh config credentials --config /tmp/kcadm.config \
      --server http://localhost:8080/auth --realm master --user admin
    ID=$(docker compose exec keycloak /opt/keycloak/bin/kcadm.sh get clients --config /tmp/kcadm.config \
      -r cmem -q clientId=cmemc --fields id --format csv --noquotes | tr -d '\r')
    docker compose exec keycloak /opt/keycloak/bin/kcadm.sh update "clients/${ID}" --config /tmp/kcadm.config \
      -r cmem -s standardFlowEnabled=true \
      -s 'redirectUris=["http://127.0.0.1:26362/callback","http://127.0.0.1:26363/callback","http://127.0.0.1:26364/callback","http://127.0.0.1:26365/callback","http://127.0.0.1:26366/callback"]' \
      -s 'attributes."pkce.code.challenge.method"=S256' \
      -s 'attributes."oauth2.device.authorization.grant.enabled"=true'
    docker compose exec keycloak rm /tmp/kcadm.config
    ```

- **Backup and restore:** `make restore` and `make restore-keycloak` ask for consent before they remove the PostgreSQL volume.

    !!! warning

        Without a terminal, the question fails and stops `make restore` after it has deleted all graphs and projects.
        Set `CO_I_KNOW_WHAT_I_DO=true` for every unattended restore, for example in cron jobs or playbooks.

    `make restore` imports the Companion conversations as its last step.
    A backup taken before 26.3.0 has none, so this step ends with `File '/data/backups/companion/....zip' does not exist` and make reports an error.
    Keycloak, the Python packages, the workspace and the graphs are restored at that point, and nothing has to be repeated.

- **MCP write tools:** `DATAINTEGRATION_AI_MCP_READONLY` defaults to `false`, so `/dataintegration/mcp` also offers the tools that create, change and delete.
    With `DATAINTEGRATION_AI_MCP_REVIEWGATE=true`, workflow runs wait for review by a user, and other changes are applied right away and can be reverted in the change journal.
    Set `DATAINTEGRATION_AI_MCP_READONLY=true` in `config.env` to keep the previous behavior.

- **CORS:** Browser based clients on an origin other than `DEPLOY_BASE_URL` are refused.
    To allow such an origin:

    - Explore: add the origin to `http.cors.allowedOrigins` in `conf/explore/application.yml`.
    - DataIntegration: set `cors.enabled = true` and `cors.config.allowOrigins` to the origin in `conf/dataintegration/dataintegration.conf`.
        It takes exactly one origin, not a list.

- **Apache httpd:** The image has no shell, so scripts that call `docker compose exec apache2` fail.
    Use `docker cp` or `docker debug` instead.
    `mod_proxy_html` and `mod_xml2enc` are not available for a custom Apache httpd configuration.
    `make installoidc` is removed, since `mod_auth_openidc` is part of the image.

### Helm Chart

- **Keycloak on startup of Explore:** The OAuth2 client provider of Explore is configured with `issuer-uri` (OIDC discovery).
    Explore fetches `<global.keycloakIssuerUrl>/.well-known/openid-configuration` on startup and does not start if it cannot reach this URL.
    Ensure that the Explore pod can resolve and reach the external Keycloak URL.

- **Companion configured from values:** With `explore.companion.enabled`, the chart generates the whole `spring.ai` configuration from `explore.companion.provider` and `explore.companion.providers.*`, and takes the API keys from the Explore Secret (`EXPLORE_AI_APIKEY_*`).
    `explore.companion.config` is still applied, but merged over the generated configuration.
    Move the settings to the new values:

    - Move the provider to `explore.companion.provider`, the API key to `explore.companion.providers.<provider>.apiKey` and the model to `explore.companion.providers.<provider>.model`.
    - OpenAI and OpenRouter are called through the Responses API (`spring.ai.<provider>.responses`).
        Settings under `spring.ai.openai.chat.options` apply only with `spring.ai.openai.chat.api: chat-completions`.
    - OpenRouter is a provider of its own (`provider: openrouter`), no longer `openai` with an OpenRouter `base-url`.
    - Remove `explore.companion.config` afterwards, unless a setting is needed that is not a value, for example for Ollama.

    Never leave an API key empty, since an empty key stops Explore at startup, and keep `changeme` for unused providers.

- **Marketplace MCP connection:** `explore.config.marketplaceMcp` defaults to `true`.
    With Marketplace enabled, Explore registers `<marketplace.service.contextPath>/mcp` as an MCP client connection.
    Set `explore.config.marketplaceMcp: false` or `marketplace.config.mcp: false` to keep the previous behavior.

- **DataIntegration MCP write tools:** `dataintegration.config.mcp.readonly` defaults to `false`.
    Agents, for example those of Companion, can create, change and run DataIntegration tasks through `/dataintegration/mcp`.
    The review gate (`dataintegration.config.mcp.reviewGate`, default `true`) holds workflow runs back until a user has reviewed the changes.
    Set `dataintegration.config.mcp.readonly: true` to keep the previous behavior.

- **CORS:** DataIntegration and Explore accept cross-origin browser requests from `DEPLOY_BASE_URL` only, and `dataintegration.config.cors.enabled` defaults to `false`.
    To allow another origin for Explore, add it to `explore.config.corsAllowedOrigins`.
    If a browser client on another origin calls DataIntegration directly, set `dataintegration.config.cors.enabled` to `true` and name that origin in `dataintegration.config.cors.allowOrigin`, which takes a single origin.

- **Marketplace serves local packages:** `marketplace.config.localMarketplace` defaults to `"true"`, and `marketplace.config.marketplaceUrls` adds `https://marketplace.eccenca.dev`, as in the Docker Orchestration.
    Set `localMarketplace: "false"` and `marketplaceUrls: "https://eccenca.market"` to keep the previous behavior.

- **Marketplace admin group:** `marketplace.config.keycloakAdminGroup` defaults to empty, which uses `explore.config.authorizationAboxAdminGroup` (default `elds-admins`).
    A deployment that changed the Explore admin group but relied on `elds-admins` for Marketplace needs `marketplace.config.keycloakAdminGroup: elds-admins`.

- **Marketplace probes:** The liveness and readiness probes on `<marketplace.service.contextPath>/api/info` are enabled by default.
    Remove the context path from a custom `marketplace.probes.*.path`, since the template prepends `marketplace.service.contextPath`.

- **DataIntegration metrics:** `metrics.enabled` in `dataintegration.conf` follows `dataintegration.config.metrics.enabled` (default `false`) instead of `explore.config.metrics.enabled`.
    Set it to scrape the metrics of DataIntegration.

- **Companion model value:** `explore.companion.model` is deprecated in favor of `explore.companion.provider` and is still used if `provider` is left at `openai`.
    It was written to a key that Spring AI does not read, so it most likely had no effect.

- **Proxy settings of Explore:** `explore.config.applicationProxy` is deprecated in favor of `explore.config.proxy`, whose settings are single values: `cacheSelectiveInvalidation`, `cacheInvalidationCron`, `maxCBDDepth` and `languagePreferences`.
    An `applicationProxy` map still works, but it is merged over `explore.config.proxy` instead of replacing the whole `proxy` block, so keys not set there get the chart defaults.
    Move the keys to `explore.config.proxy`.
