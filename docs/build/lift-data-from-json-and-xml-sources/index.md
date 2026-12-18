---
icon: material/family-tree
tags:
  - AdvancedTutorial
  - KnowledgeGraph
---
# Lift data from JSON and XML sources

## Introduction

This tutorial builds two Knowledge Graphs from hierarchical sources with eccenca Corporate Memory: one from a JavaScript Object Notation (JSON) file and one from an Extensible Markup Language (XML) file.
A single workflow reads both files, transforms them with the classes and properties of a sample vocabulary and writes the results to the Knowledge Graphs.

The JSON and the XML pipeline follow the same steps.
Where they differ, the steps show both variants in tabs.

!!! abstract

    The complete tutorial is available as a [project file](tutorial-json-xml.project.zip).
    Import it

    - by using the web interface (:eccenca-item-add-artefact: **Create new** → **Project** → **Import project file**) or
    - by using the [command line interface](../../automate/cmemc-command-line-interface/index.md):

        ``` shell-session
        cmemc -c my-cmem project import tutorial-json-xml.project.zip tutorial-json-xml
        ```

    Install the vocabulary of step 1 as well: the mapping editor offers its classes and properties.

## Sample material

- Sample vocabulary with the classes and properties for the data in the JSON and XML files: [products_vocabulary.nt](../products_vocabulary.nt)

    ![Classes and object properties of the products vocabulary in the Vocab tab of Explore](../products-vocab.png){ class="bordered" }

- Sample JSON file with nine services: [services.json](services.json)

    ```json
    [
        {
            "Price": "748,40 EUR",
            "ProductManager": "Lambert.Faust@company.org",
            "Products": "O491-3823912, I965-1821441, Z655-3173353, ...",
            "ServiceID": "Y704-9764759",
            "ServiceName": "Product Analysis"
        },
        {
            "Price": "1082,00 EUR",
            "ProductManager": "Corinna.Ludwig@company.org",
            "Products": "Z249-1364492, L557-1467804, C721-7900144, ...",
            "ServiceID": "I241-8776317",
            "ServiceName": "Component Confabulation"
        },
        ...
    ]
    ```

- Sample XML file with six departments: [orgmap.xml](orgmap.xml)

    ```xml
    <orgmap>
        <dept id="73191" name="Engineering">
            <manager>
                <email>Thomas.Mueller@company.org</email>
                <name>Thomas Mueller</name>
                <address>Karl-Liebknecht-Straße 885, 82003 Tettnang</address>
                <phone>+49-8200-38218301</phone>
            </manager>
            <employees>
                <employee>
                    <email>Corinna.Ludwig@company.org</email>
                    <name>Corinna Ludwig</name>
                    <address>Ringstraße 276</address>
                    <phone>+49-1743-24836762</phone>
                    <productExpert>Memristor, Gauge, Encoder</productExpert>
                </employee>
                ...
            </employees>
            <products>
                <product id="Z249-1364492" />
                ...
            </products>
            <services>
                <service id="I241-8776317" />
                <service id="D215-3449390" />
            </services>
        </dept>
        <dept id="22183" name="Product Management">
            ...
        </dept>
        ...
    </orgmap>
    ```

## 1 Install the vocabulary

The vocabulary contains the classes and properties that the mappings use.

1. Click :eccenca-application-explore: **Knowledge graphs** in the main menu under **EXPLORE**.
2. Open the **Graphs** drop-down, click :eccenca-item-add-artefact: **Add new graph** and select **New graph from File**.
3. In the **Create graph by upload** dialog, add the file [products_vocabulary.nt](../products_vocabulary.nt).

    **Target graph URI** shows `http://ld.company.org/prod-vocab/`, taken from the file.

4. Select **Add new graph** and click **Upload**.

    ![Create graph by upload dialog with the target graph URI of the products vocabulary and Add new graph selected](vocabulary-upload.png){ class="bordered" width="50%" }

## 2 Create the project

1. Click :eccenca-artefact-project: **Projects** in the main menu under **BUILD**, and click :eccenca-item-add-artefact: **Create new**.
2. In the **Create new item** dialog, select **Project** and click **Add**.
3. Fill in the form:

    - **Title**: `Tutorial: Lift data from JSON and XML sources`
    - **Description** (optional): `Builds a Knowledge Graph from a JSON file and an XML file.`

4. Click **Create**.

## 3 Create the workflow

The workflow holds both pipelines, from the source files to the Knowledge Graphs.
Every item of this tutorial is created from inside the workflow editor.

1. In the **Contents** of the new project, click **Create workflow**.

    In a project that already contains items, click :eccenca-item-add-artefact: **Create new**, select **Workflow** and click **Add** instead.

2. Replace the **Label** `Workflow 1` with `Lift JSON and XML sources`, and click **Create**.

    The workflow opens in the **Workflow editor**.

3. Click :eccenca-toggler-maximize: to use the full browser window for the workflow editor.

## 4 Add the source files

Drop each file on the canvas of the workflow editor.
The file is uploaded, and the dialog for a dataset of the matching type opens.

=== "JSON"

    1. Drag [services.json](services.json) from the file manager of the operating system and drop it on the canvas.

        The **Create new item of type JSON** dialog opens, with `services.json` as **Label**.

    2. Replace the **Label** with `JSON Services` and click **Create**.

=== "XML"

    1. Drag [orgmap.xml](orgmap.xml) from the file manager of the operating system and drop it on the canvas.

        The **Create new item of type XML** dialog opens, with `orgmap.xml` as **Label**.

    2. Replace the **Label** with `Orgmap XML` and click **Create**.

The dataset appears on the canvas.

## 5 Create the transformation

The transformation turns the entities of the dataset into resources of the vocabulary.

1. Click the output port on the right side of the dataset node and select **Connect to newly created Transformation**.

    ![Output port menu of the JSON Services node with Connect to newly created Transformation](dataset-port-menu.png){ class="bordered" width="40%" }

2. Fill in the form:

    === "JSON"

        - **Label**: `Create Service Triples`, replacing `Transform JSON Services`
        - **Description** (optional): `Lifts the Service file into the Knowledge Graph`

    === "XML"

        - **Label**: `Create Organization Triples`, replacing `Transform Orgmap XML`
        - **Description** (optional): `Lifts the Orgmap XML file into the Knowledge Graph`
        - **Type**: `dept`, selected from the list

        **Type** is the XML element that the transformation iterates over: each `dept` element becomes one resource.

    **Input** is already set to the dataset.

3. Click **Create**.

    The transformation appears on the canvas, connected to the dataset.

4. Click **Save** in the workflow editor.

## 6 Map the entities

The root mapping defines the class and the URI of the resources the transformation creates.

1. Click :eccenca-item-moremenu: on the transformation node and select **Mapping editor**.

    ![Menu of the Create Service Triples node with Mapping editor at the top](transform-node-menu.png){ class="bordered" width="35%" }

    The transformation opens in a window over the workflow, with the **Mapping editor** tab selected.

2. Click the root mapping at the top to expand it, and click **Edit**.
3. Fill in the root mapping:

    === "JSON"

        - **Target entity type**: `http://ld.company.org/prod-vocab/Service`, confirmed with **Create option**
        - **URI pattern**: click **Create custom pattern** and enter `http://ld.company.org/prod-inst/service-instances/{ServiceID}`
        - **Mapping label**: `Service`

        `{ServiceID}` is replaced by the value of the key `ServiceID` of each object, for example `Y704-9764759`.

    === "XML"

        - **Target entity type**: `http://ld.company.org/prod-vocab/Department`, confirmed with **Create option**
        - **URI pattern**: click **Create custom pattern** and enter `http://ld.company.org/department/{@id}`
        - **Mapping label**: `Department`

        `{@id}` is replaced by the attribute `id` of each `dept` element, for example `73191`.

    Enter the full IRI of the class.
    Searching for `Service` lists two classes with the same name, the one of the products vocabulary and `schema:Service`, without telling them apart.

4. Click **Save**.

    The root mapping shows the first generated URI under **Examples of target data**:

    === "JSON"

        ![Root mapping Service with the class, the URI pattern and the example URI of the service Y704-9764759](root-mapping-json.png){ class="bordered" width="70%" }

    === "XML"

        ![Root mapping Department with the class, the URI pattern and the example URI of the department 73191](root-mapping-xml.png){ class="bordered" width="70%" }

## 7 Map a value

A value mapping adds a property with a value from the source to each resource.

1. Click **Add mapping** and select **Add value mapping**.
2. Fill in the value mapping:

    === "JSON"

        - **Target property**: enter `has product manager` and select the entry with `http://ld.company.org/prod-vocab/hasProductManager`
        - **Data type**: `String`
        - **Value path**: `ProductManager`
        - **Mapping label**: `has Product Manager`

        The value path is relative to the object of the root mapping, so the key needs no leading path segment.

    === "XML"

        - **Target property**: enter `name` and select the entry with `http://ld.company.org/prod-vocab/name`
        - **Data type**: `String`
        - **Value path**: `@name`
        - **Mapping label**: `department name`

        The list also offers `schema:name` and `sh:name`.

3. Click **Save**.
4. Click the new rule to expand it.

    **Examples of target data** shows the value of the first entity:

    === "JSON"

        ![Value mapping has Product Manager with the example value Lambert.Faust@company.org](value-mapping-json.png){ class="bordered" width="60%" }

    === "XML"

        ![Value mapping department name with the example value Engineering](value-mapping-xml.png){ class="bordered" width="60%" }

## 8 Evaluate the transformation

Select the **Transform evaluation** tab of the transformation window.
It lists the transformed entities by their URIs.

=== "JSON"

    ![Transform evaluation with the URIs of the nine services](transform-evaluation-json.png){ class="bordered" width="70%" }

=== "XML"

    ![Transform evaluation with the URIs of the six departments](transform-evaluation-xml.png){ class="bordered" width="70%" }

## 9 Build the Knowledge Graph

The Knowledge Graph is the last node of each pipeline.

1. Close the transformation window.
2. Click the output port on the right side of the transformation node and select **Connect to newly created Knowledge graph**.

    ![Output port menu of the Create Service Triples node with Connect to newly created Knowledge graph](transform-port-menu.png){ class="bordered" width="40%" }

3. Fill in the form:

    === "JSON"

        - **Label**: `Service Knowledge Graph`, replacing `Output Create Service Triples`
        - **Graph**: `http://ld.company.org/prod-instances/`, confirmed with **Custom entry**

    === "XML"

        - **Label**: `Organization Knowledge Graph`, replacing `Output Create Organization Triples`
        - **Graph**: `http://ld.company.org/organization-data/`, confirmed with **Custom entry**

    Without **Custom entry**, the **Graph** field stays empty.

4. Click **Create**.

When both pipelines are complete, run the workflow:

1. Click :eccenca-item-start: in the toolbar of the workflow editor.
2. In the **Workflow will be saved** dialog, click **Save and run workflow**.

    Each node shows a check mark and the number of entities it processed: 9 services from the JSON file and 6 departments from the XML file.

    ![Workflow with the JSON and the XML pipeline after a run, with 9 and 6 entities written](workflow-run.png){ class="bordered" }

## 10 View the Knowledge Graphs

1. Click :eccenca-application-explore: **Knowledge graphs** in the main menu under **EXPLORE**.
2. Open the **Graphs** drop-down and enter the graph IRI in **Search graphs**:

    - JSON: `http://ld.company.org/prod-instances/`
    - XML: `http://ld.company.org/organization-data/`

3. Select the **All** tab, and select the graph from the list.

    The graph has the label of its dataset, for example **Service Knowledge Graph**.
    A tab without a match shows `No graphs available in this group`.

    ![Graphs drop-down with the search for the service graph and the All tab selected](explore-graph-search.png){ class="bordered" width="50%" }
