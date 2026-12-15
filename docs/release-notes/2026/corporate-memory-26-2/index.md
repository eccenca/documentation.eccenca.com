---
tags:
    - ReleaseNote
---

# eccenca Corporate Memory 26.2.8

eccenca Corporate Memory 26.2 is the second major release in 2026. It introduces reusable rule blocks and execution variables in Build, a new Manage module and SHACL based resource authoring in Explore, ships eccenca Marketplace as a generally available component, and adds workspace status reporting and Explore view administration to cmemc.

The highlights of this release are:

- Marketplace: **General Availability**
    ![26.2: Packages Marketplace](26-2-marketplace.png "26.2: Packages Marketplace"){ class="bordered" width="20%" align=right }
    - [eccenca Marketplace](../../../distribution/marketplace/index.md) ships as a generally available component for the first time: a package registry with a web application, a REST API for publishing and retrieving versioned packages, and direct installation of packages into a connected Corporate Memory.

- Build: **Reusable Rule Blocks, Execution Variables and Jinja for SPARQL**
    ![26.2: Build - Rule Blocks](26-2-build-rule-blocks.png "26.2: Build - Rule Blocks"){ class="bordered" width="20%" align=right }
    - Build introduces [reusable transform rule blocks](../../../build/rule-blocks/index.md) with a dedicated editor, execution variables that parameterize a single task or workflow run, [Jinja as the default template engine for SPARQL tasks](../../../build/reference/customtask/sparqlSelectOperator.md), and an embedded MCP server that opens the workspace to LLM agents.

- Explore: **Companion Authoring**
    ![26.2: Explore - Companion Authoring](26-2-companion-shaped-edit.png "26.2: Explore - Companion Authoring"){ class="bordered" width="20%" align=right }
    - Explore extends [Companion with external MCP server integration](../../../deploy-and-configure/configuration/explore/dataplatform/application-full.md#configuration-of-mcp-server) and SHACL based resource creation, editing and validation, and refreshes SHACL authoring together with the underlying platform.

- Graph Insights: **Resource Images and Icons**
    ![26.2: Graph Insights - Resource Images](26-2-graph-insights-depictions.png "26.2: Graph Insights - Resource Images"){ class="bordered" width="20%" align=right }
    - Graph Insights shows [resources with images and icons throughout the exploration](../../../deploy-and-configure/configuration/graphinsights/index.md#graph-insights-configuration), and adds a content language selection that switches the language of captions and descriptions of the explored data at any time.

- Automate: **n8n Corporate Memory Community Node**
    ![26.2: Automate - n8n Community Node](26-2-automate-n8n-cn.png "26.2: Automate - n8n Community Node"){ class="bordered" width="20%" align=right }
    - Initial release of the [n8n Corporate Memory community node](../../../automate/n8n-node/index.md) v0.4.2, available through the n8n community node installer.

This release delivers the following component versions:

- [eccenca Corporate Memory 26.2.8](#eccenca-corporate-memory-2628)
    - [eccenca DataIntegration v26.2.1](#eccenca-dataintegration-v2621)
    - [eccenca Explore v26.2.4](#eccenca-explore-v2624)
    - [eccenca Marketplace v26.2.9](#eccenca-marketplace-v2629)
    - [eccenca Corporate Memory Control (cmemc) v26.2.3](#eccenca-corporate-memory-control-cmemc-v2623)
    - [eccenca Graph Insights v20.1.0-1](#eccenca-graph-insights-v2010-1)
    - [eccenca n8n Community Node v0.4.2](#eccenca-n8n-community-node-v042)
    - [Docker Orchestration](#docker-orchestration)
    - [Migration Notes](#migration-notes)
        - [eccenca DataIntegration](#eccenca-dataintegration)
        - [eccenca Explore](#eccenca-explore)
        - [eccenca Marketplace](#eccenca-marketplace)
        - [eccenca Graph Insights](#eccenca-graph-insights)
        - [cmemc](#cmemc)

We tested this release with the following dependency components:

- Ontotext GraphDB v11.5.0
- Keycloak v26.8.2

More detailed information for this release is provided in the next sections.

## eccenca DataIntegration v26.2.1

We are excited to announce the release of DataIntegration v26.2, which brings reusable rule blocks, execution variables, Jinja templating for SPARQL tasks, an embedded MCP server for LLM agents, and a broad refresh of the platform, its operators and its execution reports.

**v26.2.1 of DataIntegration ships the following security updates:**

- Upgraded the Docker base and build images to fix known vulnerabilities.

**v26.2.0 of DataIntegration adds the following new features:**

- **Reusable rule blocks:**
    - Added project-level reusable transform rule block tasks together with a dedicated rule block editor.
    - Added logical input port management, persisted example values, and dedicated rule block evaluation.
    - Added the usage of reusable rule blocks in the transform and linking editors, evaluated as a black box by the outer rule.
    - Added a read-only modal that evaluates the internals of a rule block directly from a transform or linking usage node.
    - Added rule block support to the transform and linking evaluation views, including label lookup via the summary endpoint.
    - Added new API endpoints:
        - `GET /api/workspace/projects/:projectId/ruleBlocks` to fetch lightweight reusable rule block summaries for editor sidebars and labels.
        - `POST /api/workspace/projects/:projectId/tasks/:taskId/evaluateRuleBlock` to evaluate a posted rule block model against explicit example values.
- **Embedded MCP server:**
    - Added an embedded MCP (Model Context Protocol) server at `/mcp`, which exposes workspace inspection, authoring, and execution tools to LLM agents.
    - The server is enabled by default and can be disabled by setting `com.eccenca.di.assistant.McpConfig.enabled = false`; requests then return 404.
    - Only read-only tools are offered unless `com.eccenca.di.assistant.McpConfig.readOnly = false` is set, which also exposes the authoring, deletion, and execution tools.
- **Jinja templating for SPARQL tasks:**
    - Jinja is now the default template engine for SPARQL Update and SPARQL Select tasks and supports filters, conditionals, and iteration over entity value lists.
    - All transformer plugins are automatically available as Jinja filters, for example `{{ value | lowerCase }}`.
    - Global and project variables can be used in templates.
    - Added three new transformer plugins for SPARQL templating, which can also be used as Jinja filters:
        - `validate_uri` validates that the value is a valid absolute IRI and returns it unchanged or raises a validation error.
        - `escape_literal` escapes a value for use inside a SPARQL short-form string literal (backslashes, quotes, `\n`, `\r`, `\t`) without adding the enclosing quotes.
        - `escape_multiline_literal` escapes backslashes and breaks any run of three or more consecutive single or double quotes, so that the value is safe inside a triple-quoted SPARQL literal.
    - The SPARQL Select task supports reading input entities: the query template can reference `input.entity.<property>` and one query is generated per input entity.
    - Added the project-wide default RDF dataset setting `dataset.defaultRdf`. The SPARQL Select task can run against this default dataset without requiring a SPARQL endpoint connected to its input port.
    - The **Simple** and **Velocity Engine** template modes are deprecated in favour of Jinja; existing projects continue to work.
- **Execution variables:**
    - Added execution variables, which are defined on a task or workflow as defaults and are only available while its execution is running. They are referenced with the `execution.` prefix, e.g. `{{execution.myVariable}}`.
    - Added an **Execution variables** widget to the configuration view of a task or workflow. Their templates may reference global and project variables as well as execution variables defined earlier on the same task. Templates are resolved whenever the variables are saved (through the widget or with the task) and are re-resolved when a referenced project variable changes. The template editor of the widget validates, auto-completes, and previews `execution.` references.
    - Defaults can be overridden when triggering a workflow via the REST API under the `executionVariables` key, given as a name/value map with string values. Requests with any other value shape are rejected.
    - Overrides can alternatively be passed as query parameters with the reserved prefix `variable-`, e.g. `?variable-myVar=value`, which works for every request content type including GET requests.
    - Execution variables are included in the task JSON/XML/RDF serialization (`executionVariables` key / `ExecutionVariables` element). Full task updates (PUT) change them only when the entry is present in the payload: if it is absent, the stored variables stay untouched; if it is present, they are replaced, and an explicit empty list clears them.
    - Added a **Set execution variable** workflow operator and a **Set execution variable** transform operator (in the *Variables* category) that create or update execution variables while a workflow is running.
    - `GET /api/core/variableTemplate/variables` accepts a new `transitive` flag. If the requested task is a workflow, the response lists all variables that have to be set when running the workflow: its own execution variables plus those defined on every task that may take part in the execution, i.e. its operators and datasets, the tasks those tasks reference, and sub-workflows, recursively. If the same variable is defined on multiple levels, the variable of the enclosing workflow is returned, matching the value that applies when the workflow is executed.
- **Workflow operators and execution:**
    - Added a **JSON to File** operator that writes the JSON value held in a field on each entity to a file.
        - Supported output modes are one file per entity, a single ZIP archive, or all values merged into a single JSON array.
        - An optional output property wraps each written value under a key.
        - Invalid or empty input values are skipped and recorded as warnings on the execution report.
    - Extended the **Distinct by** operator:
        - Added strategies to keep the duplicate with the minimum or maximum value of a configurable compare path.
        - Multiple distinct paths can be provided (one per line); entities are deduplicated on the combination of their values.
    - Added a workflow scope option to the in-memory dataset.
        - It holds all data in memory, scoped to a single workflow execution, and stores the data separately for each workflow execution.
        - It can be used to store intermediate results of a workflow, isolated from other concurrent workflow executions.
    - Added a warning when a **Clear dataset** operator has no defined execution order relative to nodes writing to the same dataset, because such a clear may silently run after the writes.
- **Transform and linking rule operators:**
    - Added a **Per-value hash** transformer and renamed **Input hash** to **Combined input hash**.
    - Parameters that only accept a fixed set of values now offer a selection, others suggest known values:
        - **Aggregate numbers** and **Numeric operation** transformers: the operator parameter.
        - **Token-wise distance** and **Geographical distance** measures: the metric and unit parameters.
        - **Format number**, **Extract physical quantity**, and **Normalize physical quantity** transformers: the locale parameter suggests known language tags.
        - **Convert charset** and **Encode URL** transformers: the charset parameters suggest the charsets supported by the system.
        - RDF in-memory dataset: the format parameter offers the supported RDF formats.
- **Datasets:**
    - Neo4j: added a `batchSize` parameter to configure the number of entities that are written in a single Neo4j transaction. Clearing is now done in batches as well.
    - Added support for finding Knowledge Graph datasets in the workspace via absolute graph URI, even when the graph URI has a prefix.
    - S3 resource repositories: added authentication with an assumed IAM role via STS, configured with `targetRoleArn` and an optional `stsEndpointOverride`. If neither access key nor role is configured, the default AWS credentials provider chain is used, so a deployment can rely on a service account instead of access key and secret.
    - S3 resource repositories: added a `skipMetadata` option that skips loading file size and modification time when listing project files, which speeds up opening projects with many files.
- **Execution reports:**
    - Added authentication diagnostics to the workflow execution report.
    - The execution report JSON now carries an `operationType` field (`read`, `write`, or `process`) per report, complementing the free-text `operation` label.
- **User interface:**
    - Extended the task port schema in the workflow editor with a type description and path metadata (i18n label, value type). For paths from a vocabulary graph, a link to Explore is added.
    - Project files widget: added sortable columns for name, last modified, and size.
    - Added copy-to-clipboard support for entity and graph URIs.
    - Related plugins are now shown in the plugin description.
    - Added an AI disclaimer to the Mapping Creator UI.
- **API:**
    - Added a `/api/workspace/status` endpoint that reports the failed task reports of all projects, grouped by project, together with workspace-wide summary counts.
    - Added a `POST /api/workspace/vocabularies/lookup` endpoint for batch lookup of (potential) URIs from the global vocabulary cache.
    - Added a `workspace/projects/:projectId/prefixes/detailed` endpoint that returns project, workspace, and default prefixes separately.
- **Python plugin API:**
    - Python plugins can now be marked as deprecated.
    - Python plugins can now reference related plugins via `relatedPlugins`.

**v26.2.0 of DataIntegration introduces the following changes:**

- **Tasks and datasets:**
    - The input source of transform and linking tasks is now optional: tasks can be created without an input and receive their inputs by connecting them in a workflow. Executing such a task outside of a workflow fails with a clear error message.
    - Knowledge Graph dataset: the graph parameter may now be left empty; in that case, SPARQL queries run against the default graph.
    - JSON dataset: default entity URIs now use source positions in the form `L<line>C<column>`.
    - Excel function operators are now labeled with an **Excel** prefix, e.g. **Excel Int** instead of **Int**.
- **Templating and execution reports:**
    - Jinja templates no longer re-interpret template syntax contained in variable values: a value containing `{{...}}` or `{%...%}` is now rendered literally instead of being evaluated again. Use variable *templates* to compose variables from other variables.
    - Transform execution reports now give better explanations when no URI was generated.
- **Vocabularies and prefixes:**
    - The `updateGlobalVocabularyCache` endpoint now performs a general update of the global vocabulary cache.
        - The `iri` request parameter is now optional; without it, the cache only reconciles newly installed and uninstalled vocabularies.
        - The `iri` parameter accepts either a single IRI or an array of IRIs to additionally force-reload specific vocabularies.
        - Force-reload requests are checked against the list of installed vocabularies first, so requests for non-installed vocabularies no longer create empty cache entries.
    - `userPrefixes` are no longer imported from eccenca DataPlatform, as it does not return them anymore; only `installedPrefixes` are imported now.
    - Prefix management UI: editable project prefixes are now separated from read-only Explore and default prefixes.
- **Reusable rule blocks API:**
    - The transform and linking rule evaluation endpoints support an optional `includeRuleBlockInspection=true` parameter for reusable rule block snapshot metadata. This affects `POST /api/workspace/tasks/:project/:task/rule/:rule/evaluateRule`, `GET /api/workspace/tasks/:project/:task/referenceLinksEvaluated`, `POST /api/workspace/tasks/:project/:linkingTaskId/referenceLinksEvaluated`, and `POST /api/workspace/tasks/:project/:linkingTaskName/evaluateLinkageRule`.
    - When `includeRuleBlockInspection=true` is set, those evaluation responses are extended with reusable rule block snapshot metadata, and the two bare-array endpoints return an object wrapper instead of the legacy top-level array.
    - The default outer transform and linking evaluation of rule block usages stays a black box and no longer returns the internal rule block operator tree inline.
- **User interface:**
    - Dependent parameters in the create/update dialog are no longer cleared automatically, but highlighted instead.
    - The workflow and rule editors still allow undo/redo after saving: the last saved state can be loaded while keeping the undo/redo queues intact where possible.
    - Workflow editor: items in the sidebar are searchable by user-defined tags.
    - Mapping Creator now displays profiling data for RDF data inputs for the root type.
    - Mapping Creator: mapping suggestions are no longer limited to three target vocabularies. Instead, the vocabulary description sent to the model is limited by size, which is configurable via `maxVocabularyChars` (400000 characters by default).
    - The brand color is no longer used for GUI elements in Build and Explore.
- **Platform and dependencies:**
    - Java 25 is now the default Java version.
    - The Docker base image is now built on Red Hat Universal Base Image 10.
    - Upgraded Apache Spark to 4.2.0.
    - Upgraded the AWS S3 SDK to version 2.x and removed the unmaintained awsscala library in favour of the official SDK. See the *Migration Notes*.
        - The `connectionTTL` parameter in the S3 configuration section cannot be `-1` anymore but needs a value in seconds, e.g. `1800`.
        - `tcpKeepAlive` is obsolete for sync transfers; these connections end after the throughput is lower than 1 KB/s for too long.
        - Some S3 settings that are not explicitly overwritten may have new defaults, see the AWS documentation.
    - Files are now organized into separate directories by type (config, data, cache, logs). See the *Migration Notes*.
    - Upgraded React and Redux and removed deprecated dependencies.
    - **Python:**
        - Workflow plugins can now be executed in parallel.
        - The Python version is now 3.13.14.
        - The uv version is now 0.12.1.
        - The cmem-plugin-base version is now 4.20.0.
        - Workflows that are started from within a Python plugin refresh their access token reliably, so long-running workflows no longer fail with an expired token. A failed start reports the response body in addition to the HTTP status code.

**v26.2.0 of DataIntegration removes the following functionality:**

- Removed all legacy UIs that have been replaced.
- Removed the `outputPriority` property of workflow nodes.
    - Use dependency connections between workflow nodes to define an explicit execution order instead.
    - The property could not be set in the workflow editor and was already discarded whenever a workflow was saved there, so saved workflows are not affected.

**v26.2.0 of DataIntegration ships the following fixes:**

- **Transform and linking rule operators:**
    - The **DateTime** comparison metric now computes exact second distances; previously it assumed 30-day months and 365-day years, so different dates around month boundaries could be treated as equal.
    - The **Concatenate multiple values** transformer now removes duplicates when **Remove duplicates** is enabled; previously the option had no effect.
    - The **Substring** transformer no longer fails with an internal error on values shorter than the configured indices. It now reports a clear validation error or, if the indices are not required to be in range, returns an empty string.
    - The **Format number**, **Extract physical quantity**, and **Timestamp to date** plugins are now thread-safe; previously concurrent evaluation could return corrupted values or fail sporadically.
    - The **Token-wise distance** metric now computes stable incremental IDF token weights when executed in parallel; previously the weights could differ between runs.
    - The **Timestamp to date** transformer now renders custom date formats in UTC with a fixed locale; previously the output depended on the server timezone and locale.
    - The **Numeric operation** transformer now returns no value if any input is empty, instead of silently ignoring the empty input.
    - The **Remove stop words** transformers are now considerably faster on large inputs.
    - The **Remove remote stop words** transformer now downloads the stop word list on first use and with a timeout; previously every loading of the transform rule triggered a download that could hang indefinitely.
    - The normalized Levenshtein distance metric now treats two empty strings as equal; previously they were scored as a complete mismatch.
    - The **Geometric mean** aggregator now returns the lowest input score if any score is negative, so a definite mismatch no longer generates a link.
    - The **Euclidian distance** aggregator now treats negative input scores as 0, instead of squaring mismatches into match contributions.
    - The **Cosine** distance metric now treats malformed vector values as not matching, instead of aborting the linking execution.
    - The **Parse integer** transformer:
        - now parses large integers exactly; previously values with more than 16 digits lost precision, e.g. `1234567890123456789` became `1234567890123456768`.
        - now rejects values outside the 64-bit integer range instead of silently corrupting them; type discovery classifies such columns as decimal.
        - now parses independently of the server locale and rejects values with unparsed characters like `12abc`.
        - now rejects misplaced thousands separators like `1,00` instead of mis-parsing them as 100, and accepts an explicit plus sign.
        - now rounds negative half values away from zero, e.g. `-1.5` to -2.
    - Excel function operators no longer output whole number results with a trailing `.0`, e.g. `INT` now returns `2` instead of `2.0`.
- **Workflow execution and reports:**
    - Workflow execution report: when a dataset received multiple inputs (e.g. a clear instruction from the **Clear dataset** operator plus queries from the **SPARQL Update query** operator), all inputs were counted in a single report labeled after the last input (e.g. "2 update queries executed" instead of "1 update query executed"). Each write into a dataset now gets its own report entry, and the node in the workflow editor shows the total over all executions of the same kind (e.g. "20 entities written" for two writes of 10 entities each).
    - Workflow execution report: when a hierarchical entity schema (e.g. from a mapping with nested object rules) was read from a dataset, all types were mixed into a single inconsistent report. Each requested type now gets its own report entry that states the type and the requesting task.
    - The execution report of a failed nested workflow no longer loses its detail.
    - Transform execution reports now list a separate error entry for each object mapping's URI rule instead of merging or dropping them.
    - If the configured execution report directory is not accessible, a meaningful error is raised instead of a `NullPointerException`.
    - Stopping a scheduler while other activities were running left it stuck in the "Stopping..." state until all other activities finished.
- **Templating and variables:**
    - **Evaluate template** operator:
        - Variables from a scope (e.g. `{{project.myVar}}`) were required as input attributes, although their values are provided by the variable scope and not by the input.
        - The template editor and all other variable template editors now apply Jinja syntax highlighting.
        - The variables that a template uses are now determined correctly for complex expressions such as method calls or named arguments. Previously, such templates could be rejected as invalid or receive a wrong input schema and fail at execution time.
        - The template editor now reports references to non-existing global or project variables (e.g. `{{project.typo}}`) while typing, and no longer falsely reports variables that are only bound during execution (e.g. `entities` with full evaluation) as missing.
        - Variables from unknown scopes (e.g. the typo `{{projekt.myVar}}`) are now rejected when the operator or transform rule is saved, instead of failing at execution time.
        - Multi-valued variables can now be indexed in templates, e.g. `{{values[0]}}` or `{{values[-1]}}` for the last value.
        - Template parameters in the rule editor now underline syntax errors and references to non-existing variables while typing, like the task dialogs do.
        - With full evaluation enabled, the execution report always showed "0 templates generated" instead of counting the generated template.
    - Project variables that are referenced by an **Evaluate template** operator can no longer be deleted; the delete dialog shows and links the referencing tasks.
    - Template variable evaluation errors, e.g. a template referencing an undefined variable, were reported with status 500 instead of 400.
    - The first variable workflow run after a restart returned an empty output.
- **Datasets and files:**
    - **Neo4j:**
        - When writing entities where an object property had no value, all object properties following it were dropped for that entity.
        - When writing links with an inverse property configured, the inverse relationship was silently ignored; it is now created in addition to the forward relationship.
        - The source ignored the depth and limit parameters when retrieving types and paths; both are now honored.
        - Writing datatype properties whose URI has no matching project prefix failed with a Cypher syntax error.
        - A backtick in the configured node label or in a generated name broke the generated Cypher queries; names are now properly escaped.
    - S3 resource repositories: deleting a folder also deleted sibling resources whose name starts with the folder name, e.g. deleting `assets` also removed `assets2`.
    - Excel dataset: fixed an error when reading a sheet with a missing or empty header row.
    - JSON dataset: numbers are now retrieved in plain notation instead of scientific notation, e.g. `172800000` instead of `1.728E+8`. Scientific notation is only used if the plain notation would be excessively long.
    - The **Download file** task now fails on HTTP errors instead of downloading the error response.
    - Downloading project files whose name contains non-ASCII characters in decomposed unicode form, e.g. umlaut file names uploaded from macOS, no longer produces an invalid response header that made strict HTTP clients such as Python plugins fail.
    - Writing a single zip file to a dataset in a workflow now refreshes the caches of depending tasks.
    - File resource paths that point outside a project's resource directory are now rejected on all operations, including deletion.
    - The **Parse JSON** operator now fails with a clear error when it is connected directly to a dataset, instead of silently writing nothing.
- **Queries and paths:**
    - Path filters using the `>=` or `<=` comparison operators are now parsed correctly.
    - SPARQL Update tasks now execute their queries in the original order instead of reversing each buffered batch.
    - A URI that starts with `<` but is missing the closing `>` is now reported as invalid instead of silently dropping its last character.
    - SPARQL Update queries are now terminated with a semicolon automatically before they are batched; a template without a trailing `;` previously produced an invalid batch that failed with an opaque parse error.
    - SPARQL restrictions that contain semicolons are now parsed correctly.
    - The **SPARQL Update query** operator no longer requires an input port if its template only uses `$outputProperties`; those values come from the connected output task.
- **Mapping and rule editors:**
    - Requesting mapping suggestions for a transformation whose input is not a dataset now shows a clear error message instead of a misleading "Task not found" error.
    - Requesting transformation examples for an object mapping rule no longer fails with an internal server error; the generated entity URIs are returned as examples.
    - Target vocabulary selection: installed vocabularies were incorrectly shown with a "not installed" warning after selecting them.
    - Changing only the (already existing) language tag of a value mapping rule is now recognized as a change and can be saved.
    - Angle brackets are now removed from already formatted target properties in the mapping editor.
    - Values in the transform and linking evaluation view can now be selected and copied.
    - Undo/redo via hot keys now works in auto-completion enabled inputs, e.g. template input, rule editor input path operators, and mapping rule path inputs.
- **Workflow editor:**
    - The node execution state is now reset immediately when a workflow is started (again).
    - Workflow nodes created with the "Connect to newly created..." handle menu action now have the complete node menu.
    - Dependency connections can no longer be made via drag and drop to task nodes that do not allow a dependency output.
    - Removing a dataset from the workflow canvas now also removes its **Allow replacement** flag, and workflows no longer keep the flag of removed datasets.
- **Other user interface fixes:**
    - Page numbers and page size are now displayed in the project file list.
    - Renamed the **Create** button in the navigation to **Create new** to improve accessibility.
    - Fixed the display of property value pairs in small containers of project variables.
- **Authentication and configuration:**
    - **OAuth:**
        - The refresh token is now only replaced when the OAuth provider returns a new one.
        - Built CSRF protection into the code flow.
        - The redirect URI is now taken from the session state instead of the callback state.
        - The token type is now checked to be a bearer token, otherwise the request fails with an error message.
        - A warning is logged at application start if insecure, non-TLS URLs are used for any OAuth related service URLs.
        - Deprecated (mis-)using the `state` query parameter for post login redirect URLs. Use `postLoginUrl` instead.
    - Startup now fails if OAuth is enabled (`eccencaDataPlatform.oauth = true`) but `eccencaDataPlatform.url` is not configured, instead of silently disabling authentication.
    - Uploading a file to a graph now fails with an error if the request keeps being unauthorized, instead of reporting success without uploading anything.
    - Deleting a graph that repeatedly fails with a server error now reports the error instead of silently leaving the old data in place.
    - Overriding a setting in `dataintegration.conf` now also updates the settings derived from it, e.g. setting `directories.base` moves the data, cache, and log directories along with it.
    - The `profiling.rdfSerialization.enabled` setting now controls the RDF profiling output; previously it was ignored and the output was controlled by `profiling.cache.enabled` instead.

## eccenca Explore v26.2.4

We are pleased to announce the release of Explore v26.2, which introduces the new Manage module, extends Companion with external MCP servers and SHACL based resource authoring, improves SHACL editing and chart handling, and ships a broad platform refresh.

**v26.2.4 of Explore adds the following new features:**

- Added the property `proxy.serviceClausesEnabled` (default: `true`), which controls whether SPARQL queries and updates may contain `SERVICE` clauses.
    Set it to `false` to prevent the execution of `SERVICE` clauses.

**v26.2.4 of Explore introduces the following changes:**

- Updated Spring Boot to 4.1.3.

**v26.2.4 of Explore ships the following fixes:**

- The query rewriting no longer removes group braces under certain conditions.

**v26.2.3 of Explore ships the following security updates:**

- Removed the eMudhra/emSign root CAs from the Java truststore (CVE-2026-111943)
- Updated Spring Boot to 4.1.2

**v26.2.2 of Explore ships the following fixes:**

- **Companion:**
    - openai/anthropic providers without structured output support cannot be used.
        - `explore.llm.structured-output.native-schema` to send the companion response schema in the system message instead of as a provider option
- **Graph Insights:**
    - Updated Graph Insights to v20.0.2, see the [Graph Insights section](#eccenca-graph-insights-v2010-1) below.

**v26.2.1 of Explore introduces the following changes:**

- **Companion:**
    - Added a Spring profile which enables the wire logging of LLM requests and responses.
    - Upgraded Spring AI to 2.0.1.

**v26.2.1 of Explore removes the following functionality:**

- **Store backends:**
    - Removed the support for the Amazon Neptune store backend.
        - The store type `neptune` as well as all `store.neptune.*` properties are gone.
        - This also drops the end-of-life dependencies `com.amazonaws:aws-java-sdk-core` and `aws-java-sdk-s3` together with `amazon-neptune-sigv4-signer`.
        - See the [Migration Notes](#eccenca-explore) below.

**v26.2.1 of Explore ships the following fixes:**

- **Companion:**
    - Special characters are now handled correctly.
    - Partially saving a change set no longer breaks Companion.
    - Fixed a strict JSON schema issue with OpenAI models.
- **SHACL:**
    - The first line of the edit form is no longer cropped.
    - Badges: the color palette is no longer lost.
    - Fixed memory leaks in the batch validation.
- **Business Knowledge Editor (BKE):**
    - A new visualization no longer loses all its nodes when an instance search term is entered.
    - A visualization can now be saved even if a resource has a SHACL violation.
    - Fixed the ontology engineering of `rdfs:subClassOf` relations.
- **Other:**
    - Logging into Explore no longer fails with a `ForbiddenException` if the user has no Build action.
    - The Turtle editor now shows `emptySource` for resources without triples.

**v26.2.0 of Explore adds the following new features:**

- **Manage:**
    - Added a new **Manage** module that provides a consolidated view of the current system state together with administration options.
- **Companion:**
    - Added support for integrating external MCP servers.
        - External MCP servers are configured via the Spring AI MCP client configuration.
        - Corporate Memory servers that use the same realm authentication are configured via dedicated properties (`spring.ai.mcp.client.cmem.*`).
    - Added an MCP server metadata provider.
    - Added support for creating and editing resources based on SHACL shapes.
    - Added support for SHACL validation of resources.
- **Charts:**
    - Added support for query placeholders in charts.

**v26.2.0 of Explore introduces the following changes:**

- **Business Knowledge Editor (BKE):**
    - The BKE edge components now use `RdfResource`.
    - Limited the set of connectable nodes.
- **SHACL:**
    - Markdown literals can now be edited in the Markdown editor.
    - The node shape selector now shows the `shacl:name` and falls back to the title.
    - OWL annotation properties can now be selected as path for property shapes.
    - Property shape: selecting **Show more** now shows more items.
    - The SHACL view now provides SPARQL syntax highlighting.
    - Resources added in the simple view now also update their links.
    - Shacline: badges are now placed on top of the group header.
- **Query Catalog:**
    - The query catalog now supports the DataIntegration variable placeholder syntax.
- **Other:**
    - The graph list now highlights the current graph.
    - Improved data update handling in the UI.
    - Added a setting for the resolution of titles, descriptions, and depictions over all graphs.
    - The Explore backend now builds on Java 25 and Gradle 9.x.
    - Upgraded to Spring Boot 4.1 and Spring AI 2.0.
    - Upgraded Apache Jena to 6.2.0.

**v26.2.0 of Explore ships the following fixes:**

- **SHACL:**
    - The **Open Node Shape** button is now hidden if the default graph is configured, including in the application view.
    - Adjusted the markdown in the tooltip for property shape labels.
    - Values in a select list are now sorted according to the selectable resources query.
    - SPARQL constraints are now evaluated when creating a resource.
- **Charts:**
    - Reading charts in shaped views no longer requires the dedicated chart action.
    - Chart deletion now shows a notification if the deletion fails.
    - Assisted form: added a clearance button to the **Group by** and **Stack** fields.
    - The "Unsaved changes" warning no longer triggers when there are no unsaved changes.
- **Business Knowledge Editor (BKE):**
    - The label of a resource is now shown even if the resource is not in the current graph.
- **Other:**
    - Fixed issues with absolute logout redirect URIs.
    - The initial login into Build now uses the updated `postLoginUrl` parameter.
    - Query resources (`shui:SelectQuery`, `shui:UpdateQuery`) now have a context menu entry for managing them in the query catalog.
    - Badge values are now rendered.
    - Depiction resolving now takes more strategies into account:
        - If a resource is an explicit OWL/RDFS class, the depictions of applicable node shapes are taken into account.
        - If a resource is an implicit OWL/RDFS class and is targeted by a node shape, its depiction is taken into account.
    - Navigation queries now consider complex OWL classes as subclasses. The documentation for using navigation and badge queries has been extended accordingly.
    - Fixed language identification.
    - The health check towards GraphDB is now resilient to dirty disconnects.
    - Project access control: users could see workflows they do not have access to.
    - Fixed parallelism issues in some cases of HTTP store access.
        - Added the new property `store.httpStoreParallelism` to control the number of parallel requests to the HTTP store backend (default: `16`).
    - Long labels are now displayed better in the thesaurus.
    - Refactored queued RTK queries.

## eccenca Marketplace v26.2.9

We are excited to announce the release of eccenca Marketplace v26.2. The Marketplace is a package registry for Corporate Memory: it stores and serves versioned packages, validates their manifests and archives, and installs them into a connected Corporate Memory instance. Corporate Memory 26.2 is the first platform release that ships this component as generally available.

**v26.2.9 of Marketplace ships the following security updates:**

- Updated dependencies, including certifi 2026.10.23, so Marketplace no longer trusts the eMudhra CA certificates whose intermediate private keys were compromised (CVE-2026-111943)

**v26.2.8 of Marketplace adds the following new features:**

- Added an MCP (Model Context Protocol) endpoint at `<root-path>/mcp`, which opens the package catalog and the manifest rules to agents such as Corporate Memory Companion or Claude Code, see [Agent Integration](../../../automate/agent-integration/index.md).
    - The tools are `package_list`, `package_info`, `package_list_installed`, `package_install`, `package_uninstall`, `manifest_check`, `manifest_schema`, `manifest_example` and `package_build_guide`.
    - `ECC_MARKETPLACE_MCP` serves the endpoint and defaults to `True`.
        `ECC_MARKETPLACE_MCP_READ_ONLY` defaults to `True` and decides whether the tools that install and uninstall packages are registered at all.
    - `ECC_MARKETPLACE_PUBLIC_URL` names the externally reachable URL of the instance, which is recorded as the origin of the packages installed from it.
    - The endpoint publishes OAuth 2.0 protected resource metadata (RFC 9728) at `/.well-known/oauth-protected-resource`, so an agent discovers the Keycloak realm to authenticate against.
    - The server instructions name the Corporate Memory deployment the instance is bound to and the marketplaces it is configured for, and `GET /api/info` reports whether the endpoint is enabled, whether it is read-only, and its URL.
- `package_build_guide` describes how to build a package archive (`.cpa`) from a package directory: the layout, the file path rules, the content and metadata limits, and the `cmemc package build` command that builds and validates it locally.
    - It covers choosing the package type, checking that the package id is free before the directory exists, and how a vocabulary graph gets its namespace prefix through `vann:preferredNamespacePrefix` and `vann:preferredNamespaceUri`.
    - It names the [cmem-package-template](https://github.com/eccenca/cmem-package-template) copier template, which most packages in the catalog are generated from.
- `manifest_example` hands out a complete, valid manifest of either package type, tested against the same rules `manifest_check` applies.
- `package_info` takes `include_manifest` and then answers with the whole manifest of the selected version, including its file specifications.
- `package_list` names the marketplace its page came from and reports tag counts in its facets, so the tag vocabulary of a catalog can be asked for instead of being pieced together page by page.
- `ECC_MARKETPLACE_LICENSE_MODE_ALLOWED_LICENSES` restricts header-verified `LICENSE_TOKEN` access to an explicit, comma-separated list of licenses.

**v26.2.8 of Marketplace introduces the following changes:**

- `POST /api/manifest` answers the same verdict as the `manifest_check` MCP tool, from one shared implementation, so a rule cannot hold on one authoring surface and not on the other.
    - The route takes the raw manifest text and always answers `200` with `valid` and the problems found, rather than `204` or `422`.
    - It echoes the declared identity back so a wrong file is recognizable, reports every reserved resource instead of only the first, and refuses something far too large to be a manifest before reading it.
    - It is public now, like the `GET` on the same path, because it reads no package, no marketplace and no Corporate Memory.
        `POST /api/archive` keeps that gate, since it streams and unzips an upload.
- The `$schema` of a manifest defaults to `https://eccenca.market/api/manifest`, the production marketplace, rather than the development one.

**v26.2.8 of Marketplace ships the following fixes:**

- A refused installation or removal through `POST /api/cmem/packages/install/...` or `POST /api/cmem/packages/uninstall` answered an internal server error, and now answers `409 Conflict` carrying the reason reported by Corporate Memory.
- `manifest_check` and `POST /api/manifest` reported a manifest as valid when the package ships a resource of the package management itself, such as the package data graph, the marketplace vocabulary graph or the `marketplace-packages` project.
    Such a package is refused when its archive is built and when it is installed, so both authoring surfaces report it now.
- `manifest_check` and `POST /api/manifest` reported which rule a manifest broke but not which value broke it.
    Both rules now sit on the value they are about, quote the offending URL or agent name, and report every broken rule in one verdict.
- An error inside a discriminated union carried the tag of the union branch in its location, so an agent URL came back at `metadata.agents.0.organization.agent_url`, a path the manifest file does not have.
    The tags of the manifest, agent, file spec and dependency unions are dropped wherever they appear.
- The content limits in `package_build_guide` read as if the 1 MiB text file limit applied to every text file, `.ttl` graphs included, which makes a large vocabulary look impossible to package.
    It applies to `README.md`, `LICENSE` and `CHANGELOG.md` only, and the guide states the graph, project and whole-package limits.
- The JSON Schema of a vocabulary package states the rules that decide its shape: exactly one graph, `register_as_vocabulary` set explicitly, and no dependencies.

**v26.2.7 of Marketplace adds the following new features:**

- Added the `ECC_MARKETPLACE_BOOTSTRAP_DIR` setting, which is unset by default.
    - On startup, the marketplace ingests the `.cpa` archives found in this directory into its local package storage, so a standalone instance in an isolated environment can ship pre-vetted packages without pre-built manifest and metadata JSON files.
    - A missing directory and already installed versions are skipped silently, a bad archive is logged and skipped without failing the startup.

**v26.2.6 of Marketplace introduces the following changes:**

- The package and version read routes (list, get, manifest, download, files) now require an authenticated marketplace user, unless the instance is a central marketplace, i.e. it runs `LICENSE_MODE=LICENSE_TOKEN` and receives the license per request via the `x-eccenca-auth` header instead of a mounted license file or text.
    - Before, these routes were only gated by license validation, which in the default `ANONYMOUS` mode and in the locally licensed `LICENSE_TOKEN` mode never checked the caller, so anyone with network access could list and download the entire package catalog without credentials.
    - The badge routes stay public by design. The publish, delete and Corporate Memory integration routes were already restricted via Keycloak and are unaffected.
    - `canList` of `GET /api/session` reflects this as well, so the web application no longer offers browsing that would be rejected.

**v26.2.6 of Marketplace ships the following fixes:**

- A local-only deployment, i.e. with the local marketplace enabled and no marketplace URLs configured, crashed on the first load with `Configuration Error: No marketplace available` instead of showing the local marketplace.
    The web application now redirects anonymous callers to the login, and shows a "no marketplaces configured" message if there is still nothing to show after the login.
- Installing a package hosted on the local marketplace of the instance via the web application failed with `400: Marketplace URL is not in the configured list of allowed marketplaces`.
    The package is now installed directly from the local package repository of the instance when it is hosted locally and no remote marketplace URL is given.

**v26.2.5 of Marketplace ships the following fixes:**

- `GET /api/manifest` no longer requires a license: it returned `401 missing x-eccenca-auth header` on instances running `LICENSE_MODE=LICENSE_TOKEN` without a locally configured license, which made the manifest JSON Schema unreachable for editors.
    The route is public in every license mode now — the schema is static and carries no package, instance or user data. The validating `POST /api/manifest` and `POST /api/archive` are unchanged and stay behind the Keycloak admin group.

**v26.2.4 of Marketplace introduces the following changes:**

- `ROOT_PATH` now actually serves the application under the configured prefix.
    - The application mounts itself there, so all routes, the API docs, the static files, and the OIDC endpoints live below the prefix, and requests without it are answered with `404`. `GET /` redirects into the application.
    - The reverse proxy has to forward the prefix intact, i.e. without rewriting it, and the docker entrypoint no longer passes uvicorn's `--root-path`, which would strip the prefix before the mount matches.
    - The OIDC redirect URI moves with the prefix, so `<base-url><root-path>/auth/callback` needs to be registered in Keycloak.
    - The served `openapi.json` declares the prefix in `servers` and keeps its paths prefix-free, so the generated frontend client stays independent of the deployment path.
- `/.well-known/openid-configuration` is served below the prefix as well, e.g. as `/marketplace/.well-known/openid-configuration`.
    It is no longer answered at the bare host root, which on a shared host belongs to Corporate Memory.
- The default `ROOT_PATH` is now `/` (was `/marketplace`), which makes a sub-path deployment opt-in and matches what the docker entrypoint used to default to.
- An empty `ROOT_PATH`, e.g. an unset `${VAR}` in a docker compose file, is now read as `/` instead of failing at startup, while a value that cannot be mounted (query, fragment, whitespace, empty, `.` or `..` segments) is rejected.

**v26.2.4 of Marketplace ships the following fixes:**

- A root deployment no longer emits the protocol-relative `<base href="//">` and no longer builds login redirects with a doubled slash (`//auth/login`), which browsers resolve as a host.
    The post-login `next` target is now confined to the deployment, so a target pointing outside the prefix returns to the application root.
- The frontend no longer concatenates a remote marketplace URL and an API path without a separator, so remote marketplaces served under a sub-path are addressed correctly.

**v26.2.3 of Marketplace adds the following new features:**

- Added support for custom CA certificates.
    - `*.crt` and `*.pem` files mounted at `/custom-cacert` are merged with the certifi bundle when the container starts, so self-signed Keycloak, Corporate Memory, and remote marketplace endpoints work.
    - The result is written to `/tmp/pythoncacerts`, which can be overridden with `CA_BUNDLE_FILE`.
- Added the `ECC_MARKETPLACE_SSL_VERIFY` setting, which is also readable as the unprefixed `SSL_VERIFY`.
    - Set it to `false` to skip TLS certificate verification on all outgoing requests, i.e. the Keycloak well-known, JWKS, and token refresh requests, the OIDC login flow, remote marketplaces, and Corporate Memory.
    - This is meant for development only and defaults to `true`.

**v26.2.3 of Marketplace introduces the following changes:**

- The `https://eccenca.market` deployment now also uses the `LICENSE_TOKEN` mode.
- Updated cmem-client and trivy.

**v26.2.2 of Marketplace adds the following new features:**

- Added the `ECC_MARKETPLACE_LICENSE_TEXT` setting, which configures the license as a string, either as a raw multi-line `.asc` value or base64 encoded, instead of mounting a file via `ECC_MARKETPLACE_LICENSE_FILE`. It takes precedence when both are set.

**v26.2.2 of Marketplace ships the following fixes:**

- The secrets `license_text`, `session_secret`, and `keycloak_client_secret` are now masked in the settings dump that is logged at startup.

**v26.2.1 of Marketplace introduces the following changes:**

- Updated cmem-client to the latest version.

**v26.2.0 of Marketplace is the first generally available release and provides the following capabilities:**

- **Web application:**
    - A single-page web application with package list and package detail views, including filtering and pagination.
    - The application is delivered as static assets by the service itself, so no separate web server is required.
    - It supports internationalization, light and dark theming, and the selection of the marketplace to browse.
    - Serving the web application can be disabled with the `FRONTEND` setting.
- **Package management API:**
    - `GET /api/packages` lists all packages with their metadata, with filtering by `package_type`, `name`, and `tags`.
    - `GET /api/packages/paginated` provides the same list in a paginated form.
    - `GET /api/packages/{package}` retrieves the metadata of a single package, including license, comment, agents, URLs, tags, and languages.
    - `DELETE /api/packages/{package}` deletes a package and all its versions. This requires administrative permissions.
- **Package version management API:**
    - `GET /api/packages/{package}/versions` lists the available versions of a package.
    - `POST /api/packages/{package}/versions` uploads a new package version as a ZIP archive. This requires administrative permissions.
    - `GET /api/packages/{package}/versions/{version}` downloads a package version archive.
    - `DELETE /api/packages/{package}/versions/{version}` deletes a specific version. This requires administrative permissions.
    - Additional endpoints retrieve the full manifest of a version, list its declared files and dependencies, and download a single file either by path or by role (`readme`, `license`, `changelog`, `icon`, `marketplace`).
- **Validation tools API:**
    - `GET /api/manifest` retrieves the JSON schema of a valid package manifest.
    - `POST /api/manifest` validates a package manifest and `POST /api/archive` validates a full package version ZIP archive. Both require administrative permissions.
    - Manifests support language tags.
- **Corporate Memory integration API:**
    - `GET /api/cmem/packages/list` lists the packages installed in the connected Corporate Memory.
    - `POST /api/cmem/packages/install/from-marketplace` installs a marketplace package version into Corporate Memory. The marketplace to install from is restricted to the configured marketplace URLs and defaults to the first configured marketplace.
    - `POST /api/cmem/packages/install/from-file` installs a package into Corporate Memory from an uploaded archive.
    - `POST /api/cmem/packages/uninstall` uninstalls a package from Corporate Memory.
    - The API group is only registered when the Corporate Memory connection settings are configured, and it forwards the bearer token of the caller to Corporate Memory.
- **Badges:**
    - `GET /api/packages/{package}/badge` and `GET /api/packages/{package}/versions/{version}/badge` render SVG badges for embedding in package READMEs.
    - The `kind` query parameter selects the badge content: `version` (the default), `type` for the package type, and `license` for the SPDX license identifier.
    - Badges carry the eccenca logo and brand colours and are rendered fully offline, so they also work in air-gapped and on-premises setups.
    - The endpoints are public and unauthenticated, consistent with the other metadata endpoints. Unknown or malformed packages and versions render a "not found" badge with HTTP 200 instead of a 404, so an embedded image always renders.
- **Authentication and authorization:**
    - Browser login via Keycloak using the OIDC authorization code flow, so users no longer need to supply a bearer token manually. `GET /auth/login` and `GET /auth/callback` run the code flow and open a signed session cookie, `GET /auth/logout` clears the session.
    - Protected requests authenticate either from a bearer token, for API clients, or from the browser session, with transparent token refresh. Unauthenticated browser requests are redirected to the login.
    - Authorization is group-based: write and delete endpoints are restricted to the configured administrator group.
- **Licensing:**
    - A licenses endpoint at `GET /api/licenses`.
    - The hosted `marketplace.eccenca.dev` deployment runs with license authorization enabled.
- **Deployment and configuration:**
    - A multi-architecture Docker image based on the Red Hat Universal Base Image 10.
    - A file-based package repository with persistent storage.
    - Configuration via environment variables with the `ECC_MARKETPLACE_` prefix, including the Keycloak connection, the session secret, the list of marketplace URLs, and the Corporate Memory endpoints.
        See [Marketplace configuration](../../../deploy-and-configure/configuration/marketplace/index.md) for the reference of all settings.
    - `ROOT_PATH` supports running the service behind a reverse proxy under a sub-path. The default changed with v26.2.4, see the changes above.
    - The storage and retrieval of packages on the local marketplace can be disabled with the `LOCAL_MARKETPLACE` setting, which also disables the corresponding session capabilities.

## eccenca Corporate Memory Control (cmemc) v26.2.3

We are excited to announce the release of cmemc v26.2, which adds a command group for the view configurations of the Explore application, status reporting for task loading errors, privacy-aware exports and versioned package installation, extends the inspect commands with a single key output, and completes the migration of the command line interface to the cmem-client library.

**v26.2.3 of cmemc ships the following fixes:**

- `workflow io` and `workflow list --filter io` reported no variable inputs and outputs for a workflow of workflows whose replaceable datasets sit in nested workflows
    - the variable inputs and outputs are now taken from the workflow info endpoint, which resolves nested workflows

**v26.2.3 of cmemc ships the following security updates:**

- updated dependencies, including certifi 2026.10.23, so cmemc no longer trusts the eMudhra CA certificates whose intermediate private keys were compromised (CVE-2026-111943)

**v26.2.2 of cmemc adds the following new features:**

- `admin status` lists a `MARKETPLACE` component with its version and health
    - the row is left out on DataIntegration builds older than v26.2, which have no marketplace, so an unreachable marketplace there does not affect the overall health
- `admin status` lists a `GRAPHINSIGHTS` component with its version and health when the Graph Insights extension is active
    - a Graph Insights build without actuator endpoints is shown with `UNKNOWN` version and health and does not affect the overall health

**v26.2.2 of cmemc introduces the following changes:**

- `--version` output also shows the version of the installed cmem-client library
- `MARKETPLACE_BASE_URI` is renamed to `MARKETPLACE_API_ENDPOINT`, matching the `DI_API_ENDPOINT` and `DP_API_ENDPOINT` naming convention, see the [migration notes](#cmemc)

**v26.2.2 of cmemc ships the following fixes:**

- `admin status` crashed with an uncaught `HTTPStatusError` when the bulk workspace status endpoint was unavailable, e.g. on an older DataIntegration build
    - the task loading error check is now best-effort like every other check of the command, instead of aborting the whole status output
- `MARKETPLACE_BASE_URI` set in the config of a connection was silently dropped and never reached the marketplace client
    - `package install` and `package download` always used the default license issuer URL (`CMEM_BASE_URI` + `/marketplace/`) instead of the configured override
- `package export --extract` left stale task files behind
    - resources deleted in Corporate Memory, e.g. a removed task, are now also removed from a previously extracted project directory, instead of surviving and being re-imported on the next `package build` or `package install`

**v26.2.1 of cmemc adds the following new features:**

- `package download` command to fetch a package archive (.cpa) from the marketplace without installing it
    - `--version` downloads a specific version, shell completion lists the available versions
    - `--with-dependencies` also downloads the marketplace packages the package depends on
    - Python plugin dependencies can not be downloaded and are reported as a warning

**v26.2.1 of cmemc ships the following fixes:**

- `workflow status --raw` crashed with `TypeError: Object of type datetime is not JSON serializable`
    - the `queueTime` and `startTime` fields are now emitted as ISO 8601 strings again
    - in addition, all `--raw` output now falls back to the canonical pydantic JSON representation instead of failing hard
- nearly all commands crashed with `Unknown color ''` when click 8.5.0 or newer was installed
    - click 8.5.0 started to validate color arguments, which turned the internal "no color" default into an error

**v26.2.0 of cmemc adds the following new features:**

- `admin view` command group
    - Added a command group to manage the view configurations of the Explore application.
    - `admin view list` lists all Explore application view configurations.
    - `admin view inspect` inspects a selected Explore application view configuration.
        - `--key` outputs the plain value of a single key, `--key all` outputs the complete table.
        - The key completion needs a given profile ID and does not fall back to the first available profile.
    - `admin view create` creates a custom Explore application view configuration, with ID and label only.
    - `admin view delete` deletes a custom Explore application view configuration.
    - `admin view import` and `admin view export` import and export an Explore application view configuration.
    - `admin view update` updates any configuration key, including nested module toggles such as `modules.marketplaceModuleConfiguration.enabled`, using the `a.b[i].c` notation.
- `project status` command
    - Added a command to show the task loading errors of projects.
    - Added the `--all` option to check all projects and the `--exit-1` option to fail on loading errors.
- `admin status` command
    - The command now reports task loading errors across all projects.
    - It uses the bulk `workspace/status` endpoint, i.e. a single request, and prints one summary line per affected project.
    - `project status --all` uses the same bulk endpoint instead of one request per project.
- `admin user` commands
    - Added the `admin user inspect` command to show all metadata of a user account, including the names of the assigned groups. It supports `--raw` for the complete JSON and `--key` for single keys.
    - Added the `--filter group` option to `admin user list` and `admin user delete` to select user accounts by an assigned group name. Unknown group names result in an error which lists the valid groups.
- inspect commands
    - Added the `--key` option to `admin acl inspect`, `admin metrics inspect`, `admin user inspect`, `dataset inspect`, `graph insights inspect`, `project file inspect` and `workflow scheduler inspect`.
    - The option outputs the plain value of a single key, which is useful for scripting, or a table of all keys which start with the given value.
    - `--key all` outputs the complete table, and the shell completion lists the available keys.
    - `package inspect` already had a `--key` option, which now supports `all` and the shell completion as well.
    - `graph validation inspect` is not affected, as it does not output a Key/Value table.
- `project export` and `admin workspace export` commands
    - Added the `--without-userdata` option to exclude user-identifying metadata, i.e. creation and modification timestamps and account names, from the export.
- `package export` command
    - User-identifying metadata is now excluded from the exported project archives.
- `package install` command
    - Added the `--version` option to install a specific version from the marketplace.
    - Shell completion lists the available versions when a package ID is provided.

**v26.2.0 of cmemc introduces the following changes:**

- Migration to cmem-client
    - cmemc is now based solely on cmem-client; the cmem-cmempy dependency was removed.
    - The API client is composed from the resolved connection configuration instead of the environment, so ambient environment variables can no longer leak into the client when a named connection (`-c`) is active. See the migration notes.
    - Migrated all subcommands of the following command groups from cmempy to cmem-client:
        - `admin acl` (`list`, `delete`, `create`, `export`, `import`, `inspect`, `update`, `review`)
        - `admin client` (`list`, `secret`, `open`), including the `client_ids` tab-completion
        - `admin user` (`list`, `create`, `update`, `delete`, `password`, `open`)
        - `admin store` (`bootstrap`, `showcase`, `export`, `import`)
        - `admin workspace python`
        - `graph` (`list`, `import`, `export`, `delete`, `count`, `open`), including the `graph_uris`, `writable_graph_uris`, `ignore_graph_uris` and `catalog_graph_uris` tab-completion
        - `graph validation` (`execute`, `list`, `inspect`, `cancel`, `export`)
        - `graph insights` (`list`, `create`, `delete`, `inspect`)
        - `vocabulary` (`list`, `install`, `uninstall`, `open`, `import`, `cache update`, `cache list`), which no longer uses the removed `/api/vocabs` endpoints
        - `workflow` (`list`, `execute`, `io`, `status`, `open`)
    - Migrated the `admin status` and `admin metrics` commands.
    - Migrated the `MigrationRecipe` base class and all migration recipes. Migration recipes now receive the connected client injected from the command.
    - Migrated the shared helpers (`get_graphs`, `get_query_text`, `GraphLink`, `ResourceLink`, `TitleHelper`) and inject the connected client into them. They are used by the `query`, `graph`, `graph imports`, `graph insights`, `admin acl`, and `graph validation` commands.
    - Removed the cmempy dependency from the `WorkflowLink` string processor.
    - `graph export` and `graph import` use httpx streaming via the cmem-client HTTP client, and `graph count` uses the cmem-client SPARQL wrapper with `owl:imports` resolution disabled.
    - `graph delete` and `graph import` refresh access conditions via cmem-client after access condition graph changes.
    - The `eccenca-marketplace-client` imports moved as well, as the marketplace client is now part of cmem-client.
- inspect commands
    - All inspect commands now output a table caption which names the inspected item and the instance. `package inspect` keeps its manifest caption and `graph validation inspect` is not affected.
    - `--raw` and `--key` can no longer be combined. This combination was accepted before, but `--key` was silently ignored. See the migration notes.
    - `admin metrics inspect --raw` outputs the metric as a JSON object instead of a list with a single object, and the table keys lost the meaningless `0.` prefix. See the migration notes.
    - `workflow scheduler inspect` uses the same key names in the table as in the `--raw` output.
- `graph export` command
    - `--include-imports` now resolves `owl:imports` in the graph store when exporting to a file or to stdout.
        - This needs one request per selected graph instead of one request per graph in the import closure.
        - Exporting to `--output-dir` is unchanged and still resolves the import closure client side, as each graph needs its own `.ttl`/`.graph` pair.
- `vocabulary` command group
    - `vocabulary import` now validates `vann:preferredNamespacePrefix` and `vann:preferredNamespaceUri` in the imported file.
    - `vocabulary import`: re-importing an existing vocabulary without `--replace` now correctly exits with an error.
    - `vocabulary install` and `vocabulary uninstall` show a deprecation note, as the vocabulary catalog is removed from Corporate Memory 26.2 onwards. `vocabulary install` throws an error if no vocabulary catalog is available.
- `workflow list` command
    - The `--raw` output now includes the additional fields `variableInputs`, `variableOutputs`, `tags`, `warnings`, and `projectLabel`, sourced from the task search API.
- Docker image
    - Switched to the ubi10/ubi-minimal base image.
- update dependencies (esp. the certifi CA bundle)

**v26.2.0 of cmemc deprecates the following functionality:**

- `vocabulary` command group
    - `vocabulary install`, `vocabulary uninstall` and `vocabulary list --filter` are deprecated, as the vocabulary catalog is not part of Corporate Memory 26.2 and higher.
    - Use the `package` command group to manage vocabularies instead.

**v26.2.0 of cmemc ships the following fixes:**

- `package install` and `package uninstall` commands
    - `--ignore-lock` now releases the package lock file when the top-level operation finishes, so a stale lock left behind by an interrupted run no longer blocks subsequent commands.
- `graph count` command
    - `--all` sorts its output by graph IRI now, so the output order is deterministic and consistent with `graph list --id-only`.
- `admin metrics` command
    - Fixed the tab completion: the `--id` and `--filter` completers no longer fail silently when `ctx.obj` is unset.
- HTTP errors, e.g. connection failures and timeouts, now result in a proper error message instead of a stack trace.

## eccenca Graph Insights v20.1.0-1

We are excited to announce the release of Graph Insights v20.0, which adds a content language selection for the explored data and visual representations for resources.

**v20.1.0-1 of Graph Insights ships the following security updates:**

- Rebuilt the image, which removes the eMudhra root CAs from the Java truststore where they are present (CVE-2026-111943).

**v20.1.0 of Graph Insights ships the following fixes:**

- Several CVE fixes Jackons

**v20.1.0 of Graph Insights adds the following new features:**

- Actuator Endpoints

**v20.0.2 of Graph Insights ships the following fixes:**

- Several CVE fixes for Tomcat, Jackson, Log4j

**v20.0.0-1 of Graph Insights adds the following new features:**

- **Custom CA certificates:**
    - Added the environment variable `CUSTOM_CERTIFICATE_DIRECTORY`, which names the directory the start script scans for custom CA certificates.
        It defaults to `/customcacerts`.
    - The start script reports which certificate directory was scanned, how many `*.crt` and `*.pem` certificates were found, and whether an existing truststore was reused, which eases the debugging of TLS misconfigurations.

**v20.0.0-1 of Graph Insights introduces the following changes:**

- **Custom CA certificates:** Custom CA certificates have to be mounted at `/customcacerts` instead of `/cacerts`, which is used exclusively for the generated Java truststore now.
    See the [Migration Notes](#eccenca-graph-insights) below.

**v20.0.0-1 of Graph Insights ships the following fixes:**

- An updated certificate is applied correctly: an existing truststore entry with the same alias is removed before the certificate is imported, and a failing import aborts the startup instead of being ignored.

**v20.0.0 of Graph Insights adds the following new features:**

- **Content language:**
    - Added a **Content language** setting to the settings of the current graph, which switches the language used for captions and descriptions of the explored data at any time.
    - The content language selected in Corporate Memory is applied when Graph Insights is opened, and changing it in Graph Insights is carried back to the surrounding application.
- **Resource images and icons:**
    - Resources are now shown with images and icons throughout the exploration. The image properties used for this are configurable.

**v20.0.0 of Graph Insights ships the following fixes:**

- An expired license is now reported with a clear error message when Graph Insights starts, instead of surfacing later during use.

## eccenca n8n Community Node v0.4.2

We are excited to announce the release of the n8n Corporate Memory community node v0.4.2, see [n8n Community Node](../../../automate/n8n-node/index.md) for details.

## Docker Orchestration

The Docker Orchestration is released with the overall version of Corporate Memory and delivers the component versions listed above.
See [Docker Orchestration](../../../deploy-and-configure/configuration/docker-orchestration/index.md) for its configuration.

**v26.2.8 of the orchestration ships the following security updates:**

- The clients of the shipped Keycloak realm are restricted to what they need:
    - **Full scope allowed** is disabled for the clients `cmem`, `cmemc`, `graph-insights` and `marketplace`, and for the service accounts `cmem-service-account` and `graph-insights-service-account`, so their tokens no longer carry every realm role of the user or the service account.
    - The clients `cmem`, `graph-insights` and `marketplace` no longer accept the wildcard `*` as a valid redirect URI, but only their own callbacks `/dataintegration/login`, `/dataplatform/login/oauth2/code/keycloak`, `/graphinsights/login/oauth2/code/keycloak` and `/marketplace/auth/callback`, relative to the root URL.

**v26.2.8 of the orchestration adds the following new features:**

- The shipped Keycloak realm provides the new client `agent` for MCP tools and other agents which log in on behalf of a user.
    It accepts the loopback redirect URIs `http://127.0.0.1/oauth/callback` and `http://localhost:3118/callback` only, and has the full scope disabled.
- The clients `cmem-service-account` and `cmemc` carry the `kc-admin-api` client scope as a default scope, which adds the audience the Keycloak Admin REST API requires.

**v26.2.8 of the orchestration introduces the following changes:**

- `make up` points all clients of the shipped Keycloak realm to `DEPLOY_BASE_URL`.
- Updated the eccenca Keycloak theme to v2.5.1.

**v26.2.7 of the orchestration introduces the following changes:**

- Updated Keycloak to v26.8.2.

**v26.2.7 of the orchestration ships the following fixes:**

- Removed the quotes from `GRAPHINSIGHTS_JAVA_TOOL_OPTIONS`, which let Graph Insights fail to start in some cases.

**v26.2.6 of the orchestration ships the following security updates:**

- Added the Java option `-XX:-UseBASE64Intrinsics` to DataIntegration, Explore, Graph Insights, Keycloak and GraphDB to mitigate CVE-2026-114938, a remote code execution in the base64 decoder of OpenJDK.
    The option is also set in all memory profiles of DataIntegration and Explore.

**v26.2.5 of the orchestration ships the following security updates:**

- Updated Apache httpd to v2.4.71-1, which fixes CVE-2026-119618.

**v26.2.4 of the orchestration introduces the following changes:**

- Updated Apache httpd to v2.4.69-1, Keycloak to v26.8.1-2 and PostgreSQL to v17.11.
- The published container ports are bound to `127.0.0.1` instead of all host interfaces.

**v26.2.4 of the orchestration removes the following functionality:**

- Removed adminer and phpMyAdmin from the extensions.

**v26.2.3 of the orchestration introduces the following changes:**

- Updated the component images to DataIntegration v26.2.1, Explore v26.2.3, cmemc v26.2.3, Marketplace v26.2.9 and Graph Insights v20.1.0-1, together with the eccenca DataIntegration plugins v4.0.1, the eccenca Marketplace packages v1.0.0-1 and the eccenca Keycloak theme v2.5.0.

## Migration Notes

!!! info "Backward and Forward Compatibility"

    We do not guarantee forward compatibility for configuration, data or projects.
    I.e. importing a project created with DataIntegration v26.2.0 into DataIntegration v26.1.0 (or older) might not work.

    Backward compatibility will be ensured or migration paths explained.
    I.e. projects created with DataIntegration v26.1.0 can be imported into DataIntegration v26.2.0.

### eccenca DataIntegration

- **Directory layout:** Files are now organized into separate directories by type below a common base directory.
    - `config` for configuration files
    - `data` for project data
    - `cache` for cache files
    - `logs` for log files
    - If you run the application with custom directory settings, you may need to move existing files into the new layout or adjust the `directories` configuration accordingly.
    - For local installations, the `MigrateDirectories` script (in `app/scripts`) can move files from the old `elds.home` based layout to the new directories. Run it with `--dry-run` first to preview the changes.
    - If you use the provided Docker orchestration or the HELM charts, no action is required: they have already been updated to the new directory layout.

    This change was pre-announced with the v26.1 release notes.

- **Internal datasets:** The internal datasets have been deprecated. Use either the new in-workflow dataset or the in-memory dataset instead.
    - The default for the new `workflowScoped` parameter of the in-memory dataset is `true`. Existing in-memory datasets created before this change have this parameter unset and will therefore pick up the new default after upgrading.
    - To preserve the previous application-scoped behaviour, i.e. data shared across workflow executions and persisting for the lifetime of the process, set `workflowScoped = false` on those datasets after migration.
- **S3 configuration:** The `connectionTTL` parameter no longer accepts `-1` and needs a value in seconds, e.g. `1800`.
    See the AWS S3 SDK entry in the changes section above for further behaviour changes.
- **Templating:** The `Simple` and `Velocity Engine` template modes of SPARQL tasks are deprecated in favour of Jinja, which is now the default template engine. Existing projects continue to work.
- **Workflow nodes:** The `outputPriority` property of workflow nodes has been removed.
    Use dependency connections between workflow nodes to define an explicit execution order instead.

### eccenca Explore

- **Amazon Neptune store backend:** The support for the Amazon Neptune store backend was removed with v26.2.1.
    Deployments which are configured with `store.type: neptune` do not start anymore and need to be migrated to a supported store backend or configured via generic http backend configuration.
- The default configuration of the graph tabs changed: the **Vocabularies** tab now excludes vocabularies marked with `shui:isSystemResource`.

### eccenca Marketplace

- **Authenticated read access:** With v26.2.6, listing, inspecting and downloading packages requires an authenticated marketplace user, except on a central marketplace which receives the license per request.
    Clients which read packages anonymously from an instance in the `ANONYMOUS` mode or in the `LICENSE_TOKEN` mode with a mounted license need to authenticate now.
- **Manifest validation route:** With v26.2.8, `POST /api/manifest` takes the raw manifest text and always answers `200` with the verdict in the body, instead of `204` for a valid manifest and `422` for an invalid one.
    Clients which branch on the status code need to read `valid` from the body now.
    The route no longer requires a Keycloak admin group.

### eccenca Graph Insights

- **Custom CA certificates:** With v20.0.0-1, custom CA certificates have to be mounted at `/customcacerts` instead of `/cacerts`, which is used exclusively for the generated Java truststore now.
    Deployments which mount their certificates at `/cacerts` have to move them, or point the `CUSTOM_CERTIFICATE_DIRECTORY` environment variable at the directory they use.

### cmemc

**v26.2.2 of cmemc changes the following behaviour:**

- The `MARKETPLACE_BASE_URI` configuration key is renamed to `MARKETPLACE_API_ENDPOINT`.
    Connections which set `MARKETPLACE_BASE_URI` in their config, e.g. to override the marketplace URL, need to rename the key to `MARKETPLACE_API_ENDPOINT`.
    cmemc no longer forwards the old name at all, even though the cmem-client library still accepts it as a fallback for other callers.

**v26.2.0 of cmemc changes the following behaviour:**

- The vocabulary catalog is not part of Corporate Memory 26.2 and higher.
    The `vocabulary install`, `vocabulary uninstall` and `vocabulary list --filter` commands are deprecated and show a deprecation note.
    `vocabulary install` fails with an error if no vocabulary catalog is available.
    Use the `package` command group to manage vocabularies instead.
- cmemc is now based solely on cmem-client.
    The API client is composed from the resolved connection configuration instead of the environment, so ambient environment variables no longer leak into the client while a named connection (`-c`) is active.
    Scripts which set configuration keys such as `CMEM_BASE_URI` or `OAUTH_*` in the environment **and** select a connection with `-c` now use the values of the connection exclusively, so these scripts need to be adjusted.
- `admin metrics inspect --raw` outputs a JSON object instead of a list with a single object.
    Scripts which post-process this output need to be adjusted:

    ```shell-session
    # old
    cmemc admin metrics inspect ID --raw | jq '.[0]'
    # new
    cmemc admin metrics inspect ID --raw | jq '.'
    ```

- `--raw` and `--key` can not be combined anymore on the inspect commands.
    This combination was accepted before, but `--key` was silently ignored. It raises an error now, so remove one of both options from your scripts.
