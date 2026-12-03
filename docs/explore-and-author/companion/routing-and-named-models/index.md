---
title: "Companion: Route questions and choose models"
icon: eccenca/application-ai-suggestion
status: new
tags:
    - AdvancedTutorial
---
# Route questions and choose models

!!! info "AI Disclaimer"

    Companion is an AI-based feature.
    AI-generated content may be inaccurate or incomplete.
    Verify important information.

## Introduction

The tutorial [Build a Companion catalog](../build-a-companion-catalog/index.md) gives the purchasing team of a fictional hardware company its own agents.
The shipped routing agent `default-router` decides which agent answers, and the agents run on the shipped named models `fast` and `default`.

This tutorial takes control of both, using the module [Companion Management](../management/index.md):

- The named model `procurement` runs the agents of the purchasing team.
    A later change of the model applies to all of them, without changing the agents.
- The routing agent `procurement-router` takes the conversations in the application view **Product Demo** of the purchasing team.
    It hands a question either to `procurement-advisor` or to `domain-expert`, and to no other agent.

The tutorial ends with a check of which routing agent took a conversation.

Each step starts with a short screen recording of the step.

## Prerequisites

- The tutorial [Build a Companion catalog](../build-a-companion-catalog/index.md) is completed.
    The catalog `Procurement Companion` holds the agents `procurement-advisor` and `supplier-lookup`.
- The package **Product Data Demo** (`ecc-product-data-project`) provides the application view **Product Demo** with the identifier `product-demo`.

## 1 Create the named model

A named model points at a model of a provider and sets the parameters it runs with.
Agents reference the named model, not the model of the provider.

<video src="companion-routing-create-named-model.webm" poster="companion-routing-create-named-model.png" title="Creating the named model procurement in the catalog Procurement Companion with the configured default model and the reasoning effort low, then testing it with the prompt Say hi." class="bordered" controls loop muted playsinline preload="metadata"></video>

1. Open **Companion management** under **ADMIN** in the main navigation.
2. Select the **Catalog** tab, then the **Models** tab.
3. Select `Procurement Companion` in the catalog selector above the list, next to **Named models**.
    The selector starts with **CMEM Base Companion Catalog (base)**.
4. Click :eccenca-item-add-artefact: **Add a new named model** in the header.
5. Enter `procurement` in the **Identifier** field and click **Create**.
6. Select **Use the configured default model**, which is marked `recommended`.
    The named model then uses the provider and the model of the application configuration.
    Providers that the deployment has no access to are marked `not configured`.
7. Enter `low` in the **Reasoning effort** field.
    Leave the other fields empty, so that the defaults of the configured model apply.
8. Click **Save changes** in the header.

The list shows the named model as `procurement` with `configured default · reasoning low`.

Test the named model:

1. Click **Test model**.
2. Click **Send** to send the prompt `Say hi.`

The dialog shows the **Reply** of the model and the **Latency**.

![Test model dialog of the named model procurement with the prompt Say hi., the reply and the latency](companion-routing-test-model.png){ class="bordered" width="70%" }

## 2 Switch the agents to the named model

<video src="companion-routing-assign-model.webm" poster="companion-routing-assign-model.png" title="Switching the agents Procurement Advisor and Supplier Lookup to the named model procurement and saving the changes" class="bordered" controls loop muted playsinline preload="metadata"></video>

1. Select the **Agents** tab, with `Procurement Companion` still selected in the catalog selector.
2. Select the agent **Procurement Advisor**.
3. Select `procurement` in the **Model** field under **Prompt**.
4. Select the agent **Supplier Lookup**, and select `procurement` in the **Model** field as well.
5. Click **Save changes** in the header.

Both agents now run on the named model `procurement`.
To give the purchasing team a different model or a different reasoning effort, change only this named model.

## 3 Create the routing agent

A routing agent reads the first message of a conversation and hands it to an interactive agent.
The shipped routing agent `default-router` is available on every application view, may pick any interactive agent and has the priority `0`.
A routing agent with a higher priority takes the conversations of the application views it is available on.

<video src="companion-routing-create-routing-agent.webm" poster="companion-routing-create-routing-agent.png" title="Creating the routing agent procurement-router with the model fast, the application view product-demo, the handoff agents procurement-advisor and domain-expert and the priority 10" class="bordered" controls loop muted playsinline preload="metadata"></video>

1. Click :eccenca-item-add-artefact: **Add a new agent** in the header, with `Procurement Companion` still selected in the catalog selector.
2. Select **Routing agents** under **Kind of agent**.
3. Enter `procurement-router` in the **Identifier** field and click **Create**.
4. Enter the following values under **General** and **Prompt**:

    - **Label:** `Procurement Router`, filled from the identifier
    - **Description:** `Routes the questions asked in the product data view to the purchasing team or to the domain expert.`
    - **Model:** `fast`
    - **System message:**

        ```text
        You route the first message of a user in the product data view to the agent that fits it best.
        Questions about hardware parts, their suppliers and their prices go to procurement-advisor.
        All other questions go to domain-expert.
        Call exactly one handoff tool and do not answer the user yourself.
        ```

    A routing agent only decides who answers, so the fast model is enough.

5. Expand **Agent resources**, and select `product-demo` in the **Application views** field.
6. Expand **Agentic Collaboration**, and select `procurement-advisor` and `domain-expert` in the **Handoff agents** field.
    The routing agent can hand a conversation only to these agents.
7. Enter `10` in the **Priority** field.
    The higher priority wins over `default-router` in the application view **Product Demo**.
8. Click **Save changes** in the header.

## 4 Check the agent network

<video src="companion-routing-agent-network.webm" poster="companion-routing-agent-network.png" title="Selecting the application view product-demo in the agent network, which highlights the routing agents Procurement Router and User Message Router" class="bordered" controls loop muted playsinline preload="metadata"></video>

1. Select the **Agent network** tab.
2. Click the application view `product-demo` under **Application views**.

The view highlights both routing agents, **Procurement Router** and **User Message Router**, because both are available on the application view `product-demo`.
The agent network does not show which of them takes a conversation: the priority decides.
The nodes **Procurement Advisor** and **Supplier Lookup** show the named model `procurement`.

![Agent network with the application view product-demo selected, connected to the routing agents Procurement Router and User Message Router](companion-routing-agent-network-product-demo.png){ class="bordered" }

## 5 Ask the Companion in the application view

The Companion receives the application view in which the chat is open.
`procurement-router` is available only on the application view **Product Demo**: in any other application view, `default-router` takes the question.
Explore keeps the application view that was selected last.

<video src="companion-routing-ask-companion.webm" poster="companion-routing-ask-companion.png" title="Switching to the application view Product Demo in the user menu, then asking about the suppliers of the Resonator Transformer and what a knowledge graph is" class="bordered" controls loop muted playsinline preload="metadata"></video>

1. Click the :eccenca-application-useraccount: user menu in the application header.
2. Select `Product Demo (en)` in the **Application view** selector at the top of the user menu.
    The selector shows the application view that is open, and **Default Application View** before the switch.
3. Click :eccenca-application-ai-suggestion: **Chat with the companion** in the application header.
4. Click **New chat**.
5. Enter the following question and press ++enter++:

    ```text
    Who supplies the Resonator Transformer, and which supplier is cheapest?
    ```

    The answer names `procurement-advisor` above the answer.

6. Click **New chat**.
7. Enter the following question and press ++enter++:

    ```text
    What is a knowledge graph? Answer in two sentences.
    ```

    The answer names `domain-expert`.
    In the application view **Default Application View**, `default-router` takes the same question and may hand it to another agent, such as `knowledge-graph-expert`.

## 6 Check which routing agent took the conversation

<video src="companion-routing-check-history.webm" poster="companion-routing-check-history.png" title="Opening the newest conversation in the History tab, where the first agent message names procurement-router and its handoff tool" class="bordered" controls loop muted playsinline preload="metadata"></video>

1. Open **Companion management** under **ADMIN** in the main navigation.
2. Select the **History** tab.
3. Click **Open** at the right of the newest conversation.
    The list starts with the newest conversation.
    The line below its title names the user and the agent that answered, for example `admin · domain-expert`.

The first agent message names the routing agent, `procurement-router`, and the handoff tool it called, for example `companion-core--handoff-domain-expert`.

![Conversation in the History tab with the agent message of procurement-router and its handoff to domain-expert](companion-routing-history.png){ class="bordered" width="60%" }
