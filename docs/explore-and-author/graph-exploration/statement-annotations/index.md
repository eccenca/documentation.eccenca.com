---
icon: material/chat-plus-outline
tags:
    - KnowledgeGraph
---
# Statement Annotations

## Introduction

Statement Annotations provide a way to express knowledge about statements.
Typical use cases for Statement Annotations include:

- the temporal validity of information,
- the origin of information, or
- just a way to annotate a specific statement with a human readable comment.

## Usage

If enabled on a specific type of statement or type of resource, a Statement Annotation text bubble appears beside every annotatable statement:

![Resource tab of a project with a text bubble beside each statement and the tooltip Edit Statement Annotations](statementannotationoveriew.png){ class="bordered" }

The text bubble shows the state of the statement:

- A **text bubble with a plus sign** indicates that the statement has no annotation, but the annotation feature is enabled for this statement.
- A **text bubble without a plus sign** indicates that the statement has at least one annotation.
- **No text bubble** indicates that the annotation feature is not enabled for this type of statement.

Select a text bubble to open the **Statement annotations** dialog for this statement:

![Statement annotations dialog with the annotation type Source note selected](./createstatementannotations.png){ class="bordered" }

To add an annotation to the statement:

1. Under **Create a new statement annotation**, select the annotation type and select **Create**.
2. In the dialog that opens, fill in the fields.
   The title of the dialog names the annotation type, for example **Create a new "Source note"**.
   To add an optional field, select **Add data** and the field.
3. Select **Create**.

![Dialog Create a new "Source note" with the fields Source and Comment filled in](./statementedit.png){ class="bordered" width="60%" }

The annotation appears in the **Statement annotations** dialog, where it can be edited or removed.

## Setup

In order to have a working Statement Annotation setup, the following steps need to be done in the component **:eccenca-application-explore: Knowledge Graphs**:

??? note "1. Create a Statement Annotation Graph"

    Open the graph selection and create a new graph :material-plus-circle-outline:.
    Choose **New Statement Annotation Graph** and provide the needed meta data.

    <video src="create-annotation-graph.webm" poster="create-annotation-graph.png" title="Creating the statement annotation graph My Annotations with the New Statement Annotation Graph option of the graph selection" class="bordered" controls loop muted playsinline preload="metadata"></video>

??? note "2. Setup and import the Statement Annotation Graph in your data graph"

    Open the graph selection and switch to your data graph where the resources exist which you want to annotate.
    :material-pencil-circle-outline: Edit the graph description and :material-plus-circle-outline: add the property **Statement Annotation Graph** as well as **Imports**, where your select your newly created annotation graph in both fields.

    <video src="import-select-annotation-graph.webm" poster="import-select-annotation-graph.png" title="Selecting My Annotations as Statement Annotation Graph and as import in the graph description of the data graph My Data" class="bordered" controls loop muted playsinline preload="metadata"></video>

??? note "3. Create a shape which will be used to annotate statements"

    Open the graph selection and switch to your Shape Catalog where your project shapes are managed.
    Create a node shape which can be used as an Annotation and configure **Provide as Shape** in the Group **Statement Annotation** to true for this node shape.

    <video src="create-annotation-shape.webm" poster="create-annotation-shape.png" title="Creating the node shape My Annotation in the Shape Catalog and setting Provide as Shape to true" class="bordered" controls loop muted playsinline preload="metadata"></video>

??? note "4. Allow statement annotations for specific Classes or Properties"

    Open the graph selection and switch to your Shape Catalog where your project shapes are managed.
    Select the Node or Property Shape from your Shape Catalog and enable annotations by setting the Enable option in the Statement Annotations group to true.

    <video src="enable-annotations-on-data.webm" poster="enable-annotations-on-data.png" title="Setting Enable to true in the Statement Annotation group of the node shape Person" class="bordered" controls loop muted playsinline preload="metadata"></video>

    This will enable the feature on the statements of all resources shown with this Node Shape or on all statements shown with this Property Shape.

## Technical Background

From the technical point of view, the Statement Annotation feature uses RDF Reification to annotate Statements (Triples) with additional background information.
Statement resources can be annotated with custom Annotation Resources.
These Annotation Resources are based on specific Shapes which are enabled as Statement Annotation shapes.
Reification Resources as well as Annotation Resources are managed in a Statement Annotation Graph, which need to be configured on a Graph as well as imported to this Graph.
The following illustration depicts this schema with boxes and arrows:

![Schema of a statement annotation, explained in the text above](20-10-StatementAnnotationSchema.png){ class="bordered" width="91%" }

!!! note "Some notes on this:"

    - There is one Statement Reification Resource per Statement Annotation.
    - Removing the Statement Annotation also removes the Statement Reification Resource.
    - All annotation triples (8 triples in the image) are created in the Statement Annotation Graph, so Step 2 of the setup procedure is important.

## Querying Statement Annotations

In order to automate access to Statement Annotations, you can query them with SPARQL e.g. via [cmemc](../../../automate/cmemc-command-line-interface/index.md) or the API endpoint.

Here is a query example to start with:

```sparql
# Select resources with statement annotations and statement annotation graph
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
SELECT DISTINCT ?AnnotatedResource ?StatementAnnotationGraph ?AnnotationResource
WHERE {
  GRAPH ?StatementAnnotationGraph {
    [] a rdf:Statement ;
        rdf:subject ?AnnotatedResource ;
        rdf:value ?AnnotationResource .
  }
}
```
