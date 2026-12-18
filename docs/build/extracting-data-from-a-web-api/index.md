---
icon: material/api
tags:
  - ExpertTutorial
---
# Extracting data from a Web API

## Introduction

This tutorial builds a Knowledge Graph from the response of a Web API, with eccenca Corporate Memory.
It uses the [GitHub REST API](https://docs.github.com/en/rest) and requests the repositories of the GitHub organization `vocol`:

``` shell-session
curl https://api.github.com/orgs/vocol/repos
```

The response is a JSON array with one object per repository:

``` json
[
    {
        "id": 22646629,
        "name": "vocol",
        "description": "An integrated environment to support collaborative ontology / vocabulary development in distributed settings ",
        "created_at": "2014-08-05T14:28:37Z",
        "language": "JavaScript",
        …
    },
    …
]
```

A workflow sends the request, writes the response to a JSON dataset, transforms each repository into a resource of the class `doap:Project` and writes the result to a Knowledge Graph.
[repos.json](repos.json) is a saved copy of the response.

!!! abstract

    The complete tutorial is available as a [project file](tutorial-webapi.project.zip).
    Import it

    - by using the web interface (:eccenca-item-add-artefact: **Create new** → **Project** → **Import project file**) or
    - by using the [command line interface](../../automate/cmemc-command-line-interface/index.md):

        ``` shell-session
        cmemc -c my-cmem project import tutorial-webapi.project.zip tutorial-webapi
        ```

## Prerequisites

- Corporate Memory can reach `https://api.github.com`.
- A Build project for the tutorial.

GitHub limits the number of requests without authentication per hour.
[Rate limits for the REST API](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) describes the limits.

## 1 Request the Web API

An **Execute REST requests** task sends the request to the Web API.

1. In the project, click :eccenca-item-add-artefact: **Create new**.
2. In the **Create new item** dialog, search for `REST`, select **Execute REST requests** and click **Add**.

    ![Create new item dialog with the search term REST and Execute REST requests selected](create-rest-request.png){ class="bordered" width="70%" }

3. Fill in the form:

    - **Label**: `GitHub Repositories Request`
    - **URL**: `https://api.github.com/orgs/vocol/repos`

    **Method** keeps the value `GET`.

    ![Execute REST requests form with the URL of the GitHub API and the method GET](rest-request-url.png){ class="bordered" width="70%" }

4. Switch on **Output result as file**.
    The task then writes the response to the file of the dataset that follows it in the workflow.

    ![Output result as file switched on](rest-request-output-result-as-file.png){ class="bordered" width="70%" }

5. Click **Create**.

## 2 Create the JSON dataset

The JSON dataset holds the response of the request.
The transformation reads the repositories from it.

1. Click :eccenca-item-add-artefact: **Create new**, search for `JSON`, select **JSON** and click **Add**.
2. Enter the **Label** `Repos JSON`.
3. Under **FILE**, select **Upload new file** and upload [repos.json](repos.json).
    The uploaded file gives the mapping editor the structure of the response.
    Each run of the workflow replaces its content with the current response.
4. Click **Create**.

## 3 Create the Knowledge Graph dataset

The Knowledge Graph dataset writes the result to a graph.

1. Click :eccenca-item-add-artefact: **Create new**, search for `Knowledge Graph`, select **Knowledge Graph** and click **Add**.
2. Fill in the form:

    - **Label**: `Repository Knowledge Graph`
    - **Graph**: `http://ld.company.org/repository-data/`, confirmed with **Custom entry**

    ![Graph field with the entered graph IRI and the option Custom entry](knowledge-graph-custom-entry.png){ class="bordered" width="70%" }

    Without **Custom entry**, the field stays empty, and the workflow fails with the message that no graph is specified.

3. Click **Create**.

## 4 Map the repositories

The transformation turns each object of the JSON array into a resource of the class `doap:Project` from the [DOAP vocabulary](https://github.com/ewilderj/doap).

1. Click :eccenca-item-add-artefact: **Create new**, select **Transform** and click **Add**.
2. Fill in the form and click **Create**:

    - **Label**: `Transform JSON Response`
    - **Input**: **Repos JSON**
    - **Output**: **Repository Knowledge Graph**

3. In the **Mapping editor**, click the root mapping at the top to expand it, and click **Edit**.
4. Fill in the root mapping and click **Save**:

    - **Target entity type**: `http://usefulinc.com/ns/doap#Project`, confirmed with **Create option**
    - **URI pattern**: click **Create custom pattern** and enter `http://ld.company.org/repository/{id}`
    - **Mapping label**: `Repository`

    **Cardinality** keeps the value **Multiple entities are allowed**, because the response contains several repositories.

5. Click **Add mapping** and select **Add value mapping**.
6. Fill in the value mapping and click **Save**:

    - **Target property**: `http://usefulinc.com/ns/doap#name`, confirmed with **Create option**
    - **Value path**: `name`
    - **Mapping label**: `name`

7. Repeat the last two steps for the other values:

    | Target property | Value path | Mapping label |
    | --- | --- | --- |
    | `http://usefulinc.com/ns/doap#description` | `description` | `description` |
    | `http://usefulinc.com/ns/doap#programming-language` | `language` | `programming language` |
    | `http://usefulinc.com/ns/doap#created` | `created_at` | `created` |

![Mapping editor with the root mapping Repository and four value mappings](repository-mapping-rules.png){ class="bordered" width="70%" }

[Lift data from JSON and XML sources](../lift-data-from-json-and-xml-sources/index.md) describes more complex mappings, for example of nested objects.

## 5 Build the workflow

1. Click :eccenca-item-add-artefact: **Create new**, select **Workflow** and click **Add**.
2. Enter the **Label** `Repository Workflow` and click **Create**.
3. Drag the items from the list on the left into the workflow editor and connect them from left to right:

    **GitHub Repositories Request** → **Repos JSON** → **Transform JSON Response** → **Repository Knowledge Graph**

4. Click **Save**.

## 6 Run the workflow

In the workflow editor, click :eccenca-item-start: to run the workflow.

Each node shows its result after the run.
The request returns 15 repositories, and the transformation writes 15 entities to the Knowledge Graph:

![Workflow from the REST request through the JSON dataset and the transformation to the Knowledge Graph, after a run with 15 entities](repository-workflow.png){ class="bordered" }

The number of repositories follows the GitHub organization and can change.

To check the result, run this query in :eccenca-application-queries: **Queries**:

```sparql
PREFIX doap: <http://usefulinc.com/ns/doap#>

SELECT ?repository ?name ?language ?created
WHERE {
  GRAPH <http://ld.company.org/repository-data/> {
    ?repository a doap:Project ;
      doap:name ?name .
    OPTIONAL { ?repository doap:programming-language ?language }
    OPTIONAL { ?repository doap:created ?created }
  }
}
ORDER BY ?name
```
