---
title: "Companion: Management"
icon: eccenca/application-ai-suggestion
status: new
tags:
    - Configuration
---
# Companion Management

!!! info "AI Disclaimer"

    Companion is an AI-based feature.
    AI-generated content may be inaccurate or incomplete.
    Verify important information.

The **Companion Management** module configures the Companion of eccenca Corporate Memory.
It shows how agents route a request, holds the catalog of agents, skills and named models, lists the tools an agent can call and keeps the conversations of all users.
The concepts behind these entries are explained in [How the Companion works](../index.md#how-the-companion-works).
For a walkthrough that adds a catalog with two agents and a skill, see [Build a Companion catalog](../build-a-companion-catalog/index.md).

## Prerequisites

- The Companion is configured for the deployment, see [Configuration](../index.md#configuration).
- The user has the action `https://vocab.eccenca.com/auth/Action/Explore-Companion-Manage`, see [Access](../index.md#access).

## Open Companion Management

Click :eccenca-application-ai-suggestion: **Companion management** under **ADMIN** in the main navigation.
The module opens with four tabs:

- **Agent network**
- **Catalog**
- **Tools**
- **History**

## Agent network

The **Agent network** tab shows every path a request can take, not a single conversation.
A request travels from an application view through a routing agent to an interactive agent and back to the user.
Task agents and auxiliary agents are shown below, the graphs that agents focus on are shown under **Focus Graphs**.

![Agent network grouped by kind, with application views, routing, interactive and task agents](companion-management-agent-network.png){ class="bordered" }

Each agent node shows the label, the identifier and the named model of the agent, for example `domain-expert` with `default`.

- Click **Kind** or **Catalog** next to **Group by** to group the nodes by the kind of agent or by the catalog that holds them.
- Click a node to highlight what it reaches.
    Click **Clear selection** to remove the highlight.
- Click **Go to the agent definition** on an agent node to open the agent in the **Catalog** tab.
- Click **Open in explore** on a focus graph to open the graph in **Knowledge Graphs**.
- Use **Zoom In**, **Zoom Out** and **Fit View** in the lower left corner to change the section shown.

The icon next to **Group by** shows the health of the catalog.
Click it to open the [Catalog status](#catalog-status).

## Catalog

The **Catalog** tab holds the entries of the catalog in four tabs:

- **Catalogs**
- **Agents**
- **Skills**
- **Models**

Each tab lists the entries on the left and shows the selected entry on the right.
Enter a search term above the list to filter it.
The **Agents**, **Skills** and **Models** tabs show the entries of one catalog at a time: select the catalog in the selector next to the title of the list.

![Catalogs tab of Companion Management with the base catalog CMEM Base Companion Catalog and the additional catalog Procurement Companion](companion-management-catalog.png){ class="bordered" }

### Identifiers

Agents, skills and named models are referenced by their identifier.
An identifier consists of lower case letters, digits and single hyphens, for example `domain-expert`.
It neither starts nor ends with a hyphen and has at most 35 characters.
**Create** stays disabled until the identifier follows these rules.

### Catalogs

The **Catalog graphs** list shows the base catalog `CMEM Base Companion Catalog` and the additional catalogs it imports.
The base catalog holds the changes of this installation to the defaults of the installed version.
The Companion runs the effective catalog, which merges the defaults, the base catalog and the additional catalogs.
When an entry exists in more than one catalog, the entry of the base catalog applies.
Without a selection, the tab explains this merge.

The list contains only the catalog graphs that the current user can read.
The Companion reads the catalog as administrator, so it also uses catalog graphs that are missing from the list.

Select a catalog graph to see the following fields:

- **Graph**
- **Label in the graph** and **Comment in the graph**
- **Imports**
- **Hash the companion computed**
- **Entries the companion read**, the number of agents, skills and named models

The base catalog is marked `base`.
It also shows the **Catalog properties**, which apply to every agent:

- **Personality:** how the Companion speaks, as plain text put in front of the system message of an interactive agent
- **Output instructions:** how an answer looks, as a Jinja template put behind the system message of an interactive agent
- **Resources instructions:** how the focus graphs of an agent are presented, as a Jinja template
- **Additional properties:** further values, available on the `conversation` object in agent templates.
    Click **Add property** to add one.

An additional catalog shows its **Labels** and **Comments**, which can be changed, and its **Stored JSON** instead.
The following actions apply to it:

- Click **Export** to download the catalog.
- Click **Disable** to stop importing the catalog into the base catalog.
    The Companion no longer uses its agents, skills and named models, and the catalog graph is marked `disabled`.
    Click **Enable** to import it again.
    Both take effect immediately, without **Save changes**.

The following actions apply to a catalog graph in the list:

- Click **Open the agents of this catalog** to open the **Agents** tab with the catalog graph selected.
- Click **Remove customizations** on the base catalog to reset it to the defaults, then confirm with **Delete**.
    The action is available only when the base catalog holds changes.
- Click :eccenca-item-remove: **Delete this catalog graph** to delete an additional catalog, then confirm with **Delete**.
    The graph is deleted and the base catalog no longer imports it.
    This cannot be undone.
    The base catalog cannot be deleted.

!!! warning

    **Remove customizations** deletes the changes stored in the base catalog graph, so the defaults of the installed version apply again.
    Agents, skills and named models changed or added in the base catalog are lost.
    Additional catalogs are kept.

#### Add a catalog

1. Click :eccenca-item-add-artefact: **Add a new catalog** in the header.
2. Enter the **Graph label**, and select its language next to the field.
    Click :eccenca-item-add-artefact: below the field to add a label in another language.
3. Check the **Graph URI**.
    It is generated from the host name of the deployment and the label, for example `https://cmem.example.com/companion/procurement-companion/` for the label `Procurement Companion`.
    Change the field to use another graph.
4. Optionally, add **Comments**.
5. Optionally, click **Upload an export** under **Entries** to start the catalog with the agents, skills and named models of an exported catalog.
6. Click **Create**.

The base catalog imports the new catalog right away.

#### Catalog status

Click the status icon next to **Catalog graphs** in the **Catalogs** tab, or next to **Group by** in the **Agent network** tab, to open the **Catalog status**.

![Catalog status dialog with the health, the base catalog graph and the imported catalog Procurement Companion](companion-management-catalog-status.png){ class="bordered" width="60%" }

The dialog shows the following fields:

- **Health** of the catalog, for example `Healthy`
- **Base catalog graph**
- **Loaded at**, the time the catalog was last loaded
- **Catalog hash**
- **Entries**, the number of agents, skills and named models in the effective catalog
- **Imported catalogs**, with the graph, the status and the number of entries of each additional catalog

Click **Reload catalog** to load the catalog from the graphs again.

### Agents

The **Agents** tab lists the agents of the selected catalog, grouped by kind: **Routing agents**, **Interactive agents**, **Task agents** and **Auxiliary agents**.

![Agents tab of Companion Management with the agent Domain Expert selected and its sections](companion-management-agent.png){ class="bordered" }

- Select an agent to edit it.
- Click :eccenca-item-clone: **Clone** to create a copy of an agent with a new identifier.
- Click :eccenca-item-remove: **Delete** to delete an agent.
- Click :eccenca-item-add-artefact: **Add a new agent** in the header to create an agent.
    Select the **Kind of agent**, enter the **Identifier** and click **Create**.
    Routing agents, interactive agents and task agents can be created, auxiliary agents cannot.

The kind of an agent is set when the agent is created and cannot be changed afterwards.
To change the kind, delete the agent and create it again.

Above the sections of the agent, **Enabled** switches the agent on and off, and **Try it** tests the agent.
The sections contain the following fields, depending on the kind of agent:

- **General**
    - **Id:** the identifier of the agent, see [Identifiers](#identifiers).
        Change it to rename the agent.
        The identifier of an auxiliary agent cannot be changed, because the Companion calls it by its identifier.
    - **Label**
    - **Description:** used as the description of the handoff or subagent tool through which other agents call the agent
- **Prompt**
    - **Model:** the named model the agent runs on, for example `default`
    - **System message:** the instructions of the agent as a Jinja template.
        The info button lists the variables the template can read.
    - **Advanced prompt options**, for interactive agents and task agents:
        **Own personality**, **Own resources rendering** and **Own output instructions** keep the personality, the resources overview and the output instructions of the catalog out of the system message of this agent.
    - **Preview system message:** the rendered system message.
        Click **Add sample property** to add a value for the preview, and **Render preview** to render it.
- **Agent resources**
    - **Application views:** the application views on which the agent is available.
        Without an entry, the agent is available on every application view.
    - **Focus graphs**, for interactive agents and task agents: the graphs the agent focuses on, selected by their labels.
        They are rendered into an overview for the system message of the agent.
- **Tools**
    - **Available tool patterns:** the tools the agent may use, as a list of filter entries.
        Click **Add filter entry** to add an entry.
        An agent without a filter entry gets no tools of the MCP servers.
- **Agentic Collaboration**
    - **Task agents**, for interactive agents and auxiliary agents: the task agents this agent may start
    - **Handoff agents**, for interactive agents: the interactive agents this agent may hand the conversation to
    - **Handoff agents**, for routing agents: the interactive agents this routing agent may pick.
        Glob patterns are allowed.
        Without an entry, the routing agent may pick any interactive agent.
    - **Priority**, for routing agents: when several routing agents match the application view, the one with the higher priority takes the conversation
- **Runtime**
    - **Activity verbs**, for interactive agents: the words shown in the chat while the agent works, for example `Looking up` or `Querying`
    - **Timeout (seconds)**, for task agents: the time after which the task agent is ended.
        Time spent waiting for the user does not count.
        Without a value, the default of the installation applies.
    - **Input schema (JSON)** and **Output schema (JSON)**, for auxiliary agents

#### Filter entries

A filter entry selects tools by server, by name and by the hints the tools declare about themselves.
The tools of all entries of an agent are combined.

- **Servers:** the MCP servers of the tools, for example `cmem-explore`, see [Tools](#tools).
- **Tool names:** glob patterns of the tool names on these servers, for example `resource-*`.
    A pattern without `*` is an exact tool name.
    Without a pattern, the entry takes every tool of the servers.
- **Constraints:** **Read-only**, **Destructive**, **Idempotent** and **Open world** narrow the entry to the tools that declare these hints.
    Click a constraint to change it, for example from **Read-only: any** to **Read-only: yes**.
    Click **Set all constraints to any** to remove the constraints.

Each entry states how many tools it takes, for example **Takes 20 of 88 tools**.

### Skills

The **Skills** tab lists the skills of the selected catalog with their name, for example `/summarize-graph`.
A skill has the following fields:

- **Enabled:** switches the skill on and off
- **Id:** the identifier of the skill, which is also the name the user enters after the slash, see [Identifiers](#identifiers)
- **Description:** shown next to the skill in the chat.
    Click :eccenca-item-add-artefact: to add a description, and select its language next to the field.
- **Prompt:** a Jinja template.
    The text the user enters after the name of the skill is passed to it.
- **Application views:** the application views on which the skill is available.
    Without an entry, the skill is available on every application view.

The following actions apply to the skills:

- Click :eccenca-item-add-artefact: **Add a new skill** in the header to create a skill.
- Click **Import skills** or **Export skills** in the header to import skills into the catalog or to export its skills.
- Click **Export as SKILL.md** in the list to download one skill.
- Click :eccenca-item-clone: **Clone** or :eccenca-item-remove: **Delete** in the list as for agents.

### Models

The **Models** tab lists the named models of the selected catalog, for example `fast`, `default` and `expert`, with their provider and reasoning effort.
A named model has the following fields:

- **Name:** the identifier that agents reference, see [Identifiers](#identifiers)
- **Provider:** `configured default` uses the provider and the model of the application configuration
- **Model**, **Temperature**, **Max tokens**, **Top P** and **Reasoning effort:** the parameters the model runs with

Click **Test model** to test the named model.
Click :eccenca-item-add-artefact: **Add a new named model** in the header to create a named model.

### Save changes

Changes to catalogs, agents, skills and named models are collected until they are saved.
**Save changes** shows the number of unsaved changes, for example **Save changes (2)**, and the list marks each changed entry with `changed`.

- Click :eccenca-operation-undo: **Undo** or :eccenca-operation-redo: **Redo** to step through the unsaved changes.
- Click **Discard changes** to drop all unsaved changes.
- Click **Save changes** to write the changes into the catalog graph.

An entry with an invalid value is marked with `not valid`, and the changes are not saved until it is corrected.
The field that is not valid says what is wrong.

As long as the catalog has not been saved, the Companion uses the catalog shipped with Corporate Memory.
The first save writes the changes into the base catalog graph.

## Tools

The **Tools** tab lists the tools an agent can call, grouped by MCP server, for example **build** with the prefix `cmem-build--*`.
Besides the servers of the Corporate Memory components, the list contains the tools of the Companion itself (`companion-helper--*`) and the tools that the model provider runs (`provider--*`).
Each tool shows its description, its arguments and the hints it declares about itself, such as `read`, `write` or `open world`.
A required argument is marked with `*`.

A tool that declares no hints counts as changing data, so the Companion asks for a confirmation before it runs the tool.

- Enter a term in **Search tools** to filter the list.
- Click **What this server says about its tools** to read the full description of a server.
- Click **Try it out** to call a tool.

## History

The **History** tab lists **All interactions** of all users with the Companion.
It requires the action `https://vocab.eccenca.com/auth/Action/Explore-Companion-Admin` in addition, see [Access](../index.md#access).
Each entry shows the title, the user, the agent, the number of messages and the time of the last message.

Filter the list with the following fields:

- **Search by name**
- **User:** the account name
- **From** and **To:** the time range
- **Kind:** `Conversations`, `Agent previews` or `System runs`

The following actions apply to a single entry:

- Click **Open** to read the conversation.
- Click **Export** to download the conversation.
- Click **Delete** to delete the conversation.

Click **Back up all** to download all interactions, and **Restore** to load them from a backup.
