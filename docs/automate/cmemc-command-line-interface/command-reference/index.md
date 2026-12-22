---
title: "cmemc: Command Reference"
description: "This page lists all commands with its short descriptions."
icon: octicons/cross-reference-24
tags:
  - Reference
  - cmemc
---

# Command Reference

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! info

    cmemc is organized as a tree of command groups, each with a set of
    commands. You can access the command groups in the table as well as in the
    navigation on the left. You can access the commands directly from the table
    or by visiting a command group page first.

| Command Group | Command | Description |
| ------------: | :------ | :---------- |
| [admin](admin/index.md) | [status](admin/index.md#admin-status) | Output health and version information. |
| [admin](admin/index.md) | [token](admin/index.md#admin-token) | Fetch and output an access token (deprecated). |
| [admin acl](admin/acl/index.md) | [list](admin/acl/index.md#admin-acl-list) | List access conditions. |
| [admin acl](admin/acl/index.md) | [inspect](admin/acl/index.md#admin-acl-inspect) | Inspect an access condition. |
| [admin acl](admin/acl/index.md) | [create](admin/acl/index.md#admin-acl-create) | Create an access condition. |
| [admin acl](admin/acl/index.md) | [update](admin/acl/index.md#admin-acl-update) | Update an access condition. |
| [admin acl](admin/acl/index.md) | [delete](admin/acl/index.md#admin-acl-delete) | Delete access conditions. |
| [admin acl](admin/acl/index.md) | [export](admin/acl/index.md#admin-acl-export) | Export access conditions to a JSON file. |
| [admin acl](admin/acl/index.md) | [import](admin/acl/index.md#admin-acl-import) | Import access conditions from a JSON file. |
| [admin acl](admin/acl/index.md) | [review](admin/acl/index.md#admin-acl-review) | Review grants for a given account. |
| [admin client](admin/client/index.md) | [list](admin/client/index.md#admin-client-list) | List client accounts. |
| [admin client](admin/client/index.md) | [secret](admin/client/index.md#admin-client-secret) | Get or generate a new secret for a client account. |
| [admin client](admin/client/index.md) | [open](admin/client/index.md#admin-client-open) | Open clients in the browser. |
| [admin companion](admin/companion/index.md) | [export](admin/companion/index.md#admin-companion-export) | Backup the companion conversation history to a ZIP archive. |
| [admin companion](admin/companion/index.md) | [import](admin/companion/index.md#admin-companion-import) | Restore the companion conversation history from a ZIP archive. |
| [admin logs](admin/logs/index.md) | [list](admin/logs/index.md#admin-logs-list) | List the most recent log lines of the jobs. |
| [admin logs](admin/logs/index.md) | [status](admin/logs/index.md#admin-logs-status) | Get the state of the in-memory log buffers. |
| [admin metrics](admin/metrics/index.md) | [get](admin/metrics/index.md#admin-metrics-get) | Get sample data of a metric. |
| [admin metrics](admin/metrics/index.md) | [inspect](admin/metrics/index.md#admin-metrics-inspect) | Inspect a metric. |
| [admin metrics](admin/metrics/index.md) | [list](admin/metrics/index.md#admin-metrics-list) | List metrics for a specific job. |
| [admin migration](admin/migration/index.md) | [list](admin/migration/index.md#admin-migration-list) | List migration recipies. |
| [admin migration](admin/migration/index.md) | [execute](admin/migration/index.md#admin-migration-execute) | Execute needed migration recipes. |
| [admin store](admin/store/index.md) | [showcase](admin/store/index.md#admin-store-showcase) | Create showcase data. |
| [admin store](admin/store/index.md) | [bootstrap](admin/store/index.md#admin-store-bootstrap) | Update/Import or remove bootstrap data. |
| [admin store](admin/store/index.md) | [export](admin/store/index.md#admin-store-export) | Backup all knowledge graphs to a ZIP archive. |
| [admin store](admin/store/index.md) | [import](admin/store/index.md#admin-store-import) | Restore graphs from a ZIP archive. |
| [admin user](admin/user/index.md) | [list](admin/user/index.md#admin-user-list) | List user accounts. |
| [admin user](admin/user/index.md) | [inspect](admin/user/index.md#admin-user-inspect) | Display all metadata of a user account. |
| [admin user](admin/user/index.md) | [create](admin/user/index.md#admin-user-create) | Create a user account. |
| [admin user](admin/user/index.md) | [update](admin/user/index.md#admin-user-update) | Update a user account. |
| [admin user](admin/user/index.md) | [delete](admin/user/index.md#admin-user-delete) | Delete user accounts. |
| [admin user](admin/user/index.md) | [password](admin/user/index.md#admin-user-password) | Change the password of a user account. |
| [admin user](admin/user/index.md) | [open](admin/user/index.md#admin-user-open) | Open user in the browser. |
| [admin view](admin/view/index.md) | [list](admin/view/index.md#admin-view-list) | List Explore application view configurations. |
| [admin view](admin/view/index.md) | [export](admin/view/index.md#admin-view-export) | Export application view configurations to a JSON file. |
| [admin view](admin/view/index.md) | [import](admin/view/index.md#admin-view-import) | Import application view configurations from a JSON file. |
| [admin view](admin/view/index.md) | [delete](admin/view/index.md#admin-view-delete) | Delete custom application view configurations. |
| [admin view](admin/view/index.md) | [create](admin/view/index.md#admin-view-create) | Create a new Explore application view configuration. |
| [admin view](admin/view/index.md) | [update](admin/view/index.md#admin-view-update) | Update a key in an existing Explore application view configuration. |
| [admin view](admin/view/index.md) | [inspect](admin/view/index.md#admin-view-inspect) | Inspect the configuration of an application view profile. |
| [admin workspace](admin/workspace/index.md) | [export](admin/workspace/index.md#admin-workspace-export) | Export the complete workspace (all projects) to a ZIP file. |
| [admin workspace](admin/workspace/index.md) | [import](admin/workspace/index.md#admin-workspace-import) | Import the workspace from a file. |
| [admin workspace](admin/workspace/index.md) | [reload](admin/workspace/index.md#admin-workspace-reload) | Reload the workspace from the backend. |
| [admin workspace](admin/workspace/index.md) | [thread-dump](admin/workspace/index.md#admin-workspace-thread-dump) | Request a thread dump for all live threads. |
| [admin workspace python](admin/workspace/python/index.md) | [install](admin/workspace/python/index.md#admin-workspace-python-install) | Install a python package to the workspace. |
| [admin workspace python](admin/workspace/python/index.md) | [uninstall](admin/workspace/python/index.md#admin-workspace-python-uninstall) | Uninstall a python packages from the workspace. |
| [admin workspace python](admin/workspace/python/index.md) | [list](admin/workspace/python/index.md#admin-workspace-python-list) | List installed python packages. |
| [admin workspace python](admin/workspace/python/index.md) | [list-plugins](admin/workspace/python/index.md#admin-workspace-python-list-plugins) | List installed workspace plugins. |
| [admin workspace python](admin/workspace/python/index.md) | [open](admin/workspace/python/index.md#admin-workspace-python-open) | Open a package pypi.org page in the browser. |
| [admin workspace python](admin/workspace/python/index.md) | [reload](admin/workspace/python/index.md#admin-workspace-python-reload) | Reload / Register all installed plugins. |
| [auth](auth/index.md) | [list](auth/index.md#auth-list) | List the logins stored on this machine. |
| [auth](auth/index.md) | [login](auth/index.md#auth-login) | Log in to a connection which uses an interactive grant. |
| [auth](auth/index.md) | [logout](auth/index.md#auth-logout) | End a login session. |
| [auth](auth/index.md) | [status](auth/index.md#auth-status) | Show how the current connection authenticates. |
| [auth](auth/index.md) | [token](auth/index.md#auth-token) | Fetch and output an access token. |
| [config](config/index.md) | [list](config/index.md#config-list) | List configured connections. |
| [config](config/index.md) | [edit](config/index.md#config-edit) | Edit the user-scope configuration file. |
| [config](config/index.md) | [get](config/index.md#config-get) | Get the value of a known cmemc configuration key. |
| [config](config/index.md) | [eval](config/index.md#config-eval) | Export all configuration values of a configuration for evaluation. |
| [dataset](dataset/index.md) | [list](dataset/index.md#dataset-list) | List available datasets. |
| [dataset](dataset/index.md) | [delete](dataset/index.md#dataset-delete) | Delete datasets. |
| [dataset](dataset/index.md) | [download](dataset/index.md#dataset-download) | Download the resource file of a dataset. |
| [dataset](dataset/index.md) | [upload](dataset/index.md#dataset-upload) | Upload a resource file to a dataset. |
| [dataset](dataset/index.md) | [inspect](dataset/index.md#dataset-inspect) | Display metadata of a dataset. |
| [dataset](dataset/index.md) | [create](dataset/index.md#dataset-create) | Create a dataset. |
| [dataset](dataset/index.md) | [open](dataset/index.md#dataset-open) | Open datasets in the browser. |
| [dataset](dataset/index.md) | [update](dataset/index.md#dataset-update) | Update a dataset. |
| [graph](graph/index.md) | [count](graph/index.md#graph-count) | Count triples in graph(s). |
| [graph](graph/index.md) | [list](graph/index.md#graph-list) | List accessible graphs. |
| [graph](graph/index.md) | [export](graph/index.md#graph-export) | Export graph(s) as NTriples to stdout (-), file or directory. |
| [graph](graph/index.md) | [delete](graph/index.md#graph-delete) | Delete graph(s) from the store. |
| [graph](graph/index.md) | [import](graph/index.md#graph-import) | Import graph(s) to the store. |
| [graph](graph/index.md) | [open](graph/index.md#graph-open) | Open / explore a graph in the browser. |
| [graph imports](graph/imports/index.md) | [tree](graph/imports/index.md#graph-imports-tree) | Show graph tree(s) of the imports statement hierarchy. |
| [graph imports](graph/imports/index.md) | [list](graph/imports/index.md#graph-imports-list) | List accessible graph imports statements. |
| [graph imports](graph/imports/index.md) | [create](graph/imports/index.md#graph-imports-create) | Add statement to import a TO_GRAPH into a FROM_GRAPH. |
| [graph imports](graph/imports/index.md) | [delete](graph/imports/index.md#graph-imports-delete) | Delete statement to import a TO_GRAPH into a FROM_GRAPH. |
| [graph insights](graph/insights/index.md) | [list](graph/insights/index.md#graph-insights-list) | List graph insight snapshots. |
| [graph insights](graph/insights/index.md) | [delete](graph/insights/index.md#graph-insights-delete) | Delete graph insight snapshots. |
| [graph insights](graph/insights/index.md) | [create](graph/insights/index.md#graph-insights-create) | Create or update a graph insight snapshot. |
| [graph insights](graph/insights/index.md) | [update](graph/insights/index.md#graph-insights-update) | Update a graph insight snapshot. |
| [graph insights](graph/insights/index.md) | [inspect](graph/insights/index.md#graph-insights-inspect) | Inspect the metadata of a graph insight snapshot. |
| [graph validation](graph/validation/index.md) | [execute](graph/validation/index.md#graph-validation-execute) | Start a new validation process. |
| [graph validation](graph/validation/index.md) | [list](graph/validation/index.md#graph-validation-list) | List running and finished validation processes. |
| [graph validation](graph/validation/index.md) | [inspect](graph/validation/index.md#graph-validation-inspect) | List and inspect errors found with a validation process. |
| [graph validation](graph/validation/index.md) | [cancel](graph/validation/index.md#graph-validation-cancel) | Cancel a running validation process. |
| [graph validation](graph/validation/index.md) | [export](graph/validation/index.md#graph-validation-export) | Export a report of finished validations. |
| [package](package/index.md) | [inspect](package/index.md#package-inspect) | Inspect the manifest of a package. |
| [package](package/index.md) | [list](package/index.md#package-list) | List installed packages. |
| [package](package/index.md) | [dependencies](package/index.md#package-dependencies) | Show the dependency tree of the installed packages. |
| [package](package/index.md) | [install](package/index.md#package-install) | Install packages. |
| [package](package/index.md) | [download](package/index.md#package-download) | Download a package archive from the marketplace. |
| [package](package/index.md) | [uninstall](package/index.md#package-uninstall) | Uninstall installed packages. |
| [package](package/index.md) | [export](package/index.md#package-export) | Export installed packages to package directories. |
| [package](package/index.md) | [build](package/index.md#package-build) | Build a package archive from a package directory. |
| [package](package/index.md) | [publish](package/index.md#package-publish) | Publish a package archive to the marketplace server. |
| [package](package/index.md) | [search](package/index.md#package-search) | Search for available packages with a given search text. |
| [project](project/index.md) | [open](project/index.md#project-open) | Open projects in the browser. |
| [project](project/index.md) | [list](project/index.md#project-list) | List available projects. |
| [project](project/index.md) | [export](project/index.md#project-export) | Export projects to files. |
| [project](project/index.md) | [import](project/index.md#project-import) | Import a project from a file or directory. |
| [project](project/index.md) | [delete](project/index.md#project-delete) | Delete projects. |
| [project](project/index.md) | [create](project/index.md#project-create) | Create projects. |
| [project](project/index.md) | [reload](project/index.md#project-reload) | Reload projects from the workspace provider. |
| [project](project/index.md) | [status](project/index.md#project-status) | Show task loading errors of projects. |
| [project file](project/file/index.md) | [list](project/file/index.md#project-file-list) | List available file resources. |
| [project file](project/file/index.md) | [delete](project/file/index.md#project-file-delete) | Delete file resources. |
| [project file](project/file/index.md) | [download](project/file/index.md#project-file-download) | Download file resources to the local file system. |
| [project file](project/file/index.md) | [upload](project/file/index.md#project-file-upload) | Upload a file to a project. |
| [project file](project/file/index.md) | [inspect](project/file/index.md#project-file-inspect) | Display all metadata of a file resource. |
| [project file](project/file/index.md) | [usage](project/file/index.md#project-file-usage) | Display all usage data of a file resource. |
| [project rule-block](project/rule-block/index.md) | [list](project/rule-block/index.md#project-rule-block-list) | List available rule blocks. |
| [project rule-block](project/rule-block/index.md) | [inspect](project/rule-block/index.md#project-rule-block-inspect) | Display all metadata of a rule block. |
| [project rule-block](project/rule-block/index.md) | [open](project/rule-block/index.md#project-rule-block-open) | Open rule blocks in the browser. |
| [project rule-block](project/rule-block/index.md) | [usage](project/rule-block/index.md#project-rule-block-usage) | Display all tasks which use a rule block. |
| [project rule-block](project/rule-block/index.md) | [create](project/rule-block/index.md#project-rule-block-create) | Create an empty rule block. |
| [project rule-block](project/rule-block/index.md) | [update](project/rule-block/index.md#project-rule-block-update) | Update a key of an existing rule block. |
| [project rule-block](project/rule-block/index.md) | [export](project/rule-block/index.md#project-rule-block-export) | Export rule blocks to JSON files. |
| [project rule-block](project/rule-block/index.md) | [import](project/rule-block/index.md#project-rule-block-import) | Import rule blocks from JSON files. |
| [project rule-block](project/rule-block/index.md) | [delete](project/rule-block/index.md#project-rule-block-delete) | Delete rule blocks. |
| [project rule-block](project/rule-block/index.md) | [eval](project/rule-block/index.md#project-rule-block-eval) | Evaluate a rule block against its stored input examples. |
| [project variable](project/variable/index.md) | [list](project/variable/index.md#project-variable-list) | List available project, execution and global variables. |
| [project variable](project/variable/index.md) | [get](project/variable/index.md#project-variable-get) | Get the value or other data of a project, execution or global variable. |
| [project variable](project/variable/index.md) | [delete](project/variable/index.md#project-variable-delete) | Delete project and execution variables. |
| [project variable](project/variable/index.md) | [create](project/variable/index.md#project-variable-create) | Create a new project or execution variable. |
| [project variable](project/variable/index.md) | [update](project/variable/index.md#project-variable-update) | Update data of an existing project or execution variable. |
| [query](query/index.md) | [execute](query/index.md#query-execute) | Execute queries which are loaded from files or a query catalog. |
| [query](query/index.md) | [list](query/index.md#query-list) | List available queries from a query catalog. |
| [query](query/index.md) | [open](query/index.md#query-open) | Open queries in the editor of a query catalog in your browser. |
| [query](query/index.md) | [status](query/index.md#query-status) | Get status information of executed and running queries. |
| [query](query/index.md) | [replay](query/index.md#query-replay) | Re-execute queries from a replay file. |
| [query](query/index.md) | [cancel](query/index.md#query-cancel) | Cancel a running query. |
| [query](query/index.md) | [explain](query/index.md#query-explain) | Explain queries by showing their logical execution plan. |
| [query](query/index.md) | [create](query/index.md#query-create) | Create a new query in a query catalog. |
| [query](query/index.md) | [update](query/index.md#query-update) | Update an existing query in a query catalog. |
| [query](query/index.md) | [delete](query/index.md#query-delete) | Delete queries from a query catalog. |
| [vocabulary](vocabulary/index.md) | [open](vocabulary/index.md#vocabulary-open) | Open / explore a vocabulary graph in the browser. |
| [vocabulary](vocabulary/index.md) | [list](vocabulary/index.md#vocabulary-list) | Output a list of vocabularies. |
| [vocabulary](vocabulary/index.md) | [install](vocabulary/index.md#vocabulary-install) | Install one or more vocabularies from the catalog (deprecated). |
| [vocabulary](vocabulary/index.md) | [uninstall](vocabulary/index.md#vocabulary-uninstall) | Uninstall one or more vocabularies. |
| [vocabulary](vocabulary/index.md) | [import](vocabulary/index.md#vocabulary-import) | Import a turtle file as a vocabulary. |
| [vocabulary cache](vocabulary/cache/index.md) | [update](vocabulary/cache/index.md#vocabulary-cache-update) | Reload / updates the data integration cache for a vocabulary. |
| [vocabulary cache](vocabulary/cache/index.md) | [list](vocabulary/cache/index.md#vocabulary-cache-list) | Output the content of the global vocabulary cache. |
| [workflow](workflow/index.md) | [execute](workflow/index.md#workflow-execute) | Execute workflow(s). |
| [workflow](workflow/index.md) | [io](workflow/index.md#workflow-io) | Execute a workflow with file input/output. |
| [workflow](workflow/index.md) | [list](workflow/index.md#workflow-list) | List available workflow. |
| [workflow](workflow/index.md) | [status](workflow/index.md#workflow-status) | Get status information of workflow(s). |
| [workflow](workflow/index.md) | [variables](workflow/index.md#workflow-variables) | List the execution variables a workflow run needs. |
| [workflow](workflow/index.md) | [open](workflow/index.md#workflow-open) | Open a workflow in your browser. |
| [workflow scheduler](workflow/scheduler/index.md) | [open](workflow/scheduler/index.md#workflow-scheduler-open) | Open scheduler(s) in the browser. |
| [workflow scheduler](workflow/scheduler/index.md) | [list](workflow/scheduler/index.md#workflow-scheduler-list) | List available scheduler. |
| [workflow scheduler](workflow/scheduler/index.md) | [inspect](workflow/scheduler/index.md#workflow-scheduler-inspect) | Display all metadata of a scheduler. |
| [workflow scheduler](workflow/scheduler/index.md) | [disable](workflow/scheduler/index.md#workflow-scheduler-disable) | Disable scheduler(s). |
| [workflow scheduler](workflow/scheduler/index.md) | [enable](workflow/scheduler/index.md#workflow-scheduler-enable) | Enable scheduler(s). |
