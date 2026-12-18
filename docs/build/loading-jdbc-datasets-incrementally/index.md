---
icon: material/database-sync
tags:
    - ExpertTutorial
    - JDBC
---
# Loading JDBC datasets incrementally

## Introduction

This tutorial loads rows from a relational database table into a Knowledge Graph in portions, with eccenca Corporate Memory.
Each run of the workflow reads the next rows only, instead of the whole table.

The portion is selected with `LIMIT` and `OFFSET` in the SQL query:

```sql
SELECT * FROM services LIMIT 5 OFFSET 0
```

This query reads the first five rows of the `services` table.
With `OFFSET 5`, it reads the next five rows.

Corporate Memory stores the current offset in a metadata graph.
A transformation composes the SQL query from this offset and passes it to the dataset that reads the table.
After the rows are loaded, a SPARQL Update query sets the offset to the highest `id` in the Knowledge Graph, so that the next run continues from there.

!!! abstract

    The complete tutorial is available as a [project file](tutorial-jdbc.project.zip).
    Import it

    - by using the web interface (:eccenca-item-add-artefact: **Create new** → **Project** → **Import project file**) or
    - by using the [command line interface](../../automate/cmemc-command-line-interface/index.md):

        ``` shell-session
        cmemc -c my-cmem project import tutorial-jdbc.project.zip tutorial-jdbc
        ```

    The project file contains no password.
    Enter the password of the database user in the dataset **Services Table (JDBC)** after the import.

## Prerequisites

- A relational database that Corporate Memory can reach.
    Build ships JDBC drivers for MariaDB, PostgreSQL, Microsoft SQL Server, Snowflake and Hive.
- A table with a numeric column that increases by 1 from row to row.
    The tutorial uses the table `services` with the column `id`.
    [services.sql](services.sql) creates this table with twelve rows in a MariaDB database named `serviceDB`.
- A database user with read access to the table.
    The tutorial uses the user `tutorial`.

## 1 Create the Remote SQL endpoint

A **Remote SQL endpoint** dataset connects Corporate Memory to a table of a relational database.

1. In the project, click :eccenca-item-add-artefact: **Create new**.
2. In the **Create new item** dialog, search for `SQL`, select **Remote SQL endpoint** and click **Add**.

    ![Create new item dialog with the search term SQL and Remote SQL endpoint selected](create-remote-sql-endpoint.png){ class="bordered" width="70%" }

3. Fill in the form:

    - **Label**: `Services Table (JDBC)`
    - **JDBC Driver Connection URL**: the JDBC URL of the database, for example `jdbc:mariadb://mariadb:3306/serviceDB`
    - **Table**: `services`
    - **Source query**: `SELECT * FROM services LIMIT 5 OFFSET 0`
    - **Limit**: `5`
    - **Query strategy**: **Execute the given source query. No paging or virtual query.**
    - **User**: the database user, for example `tutorial`
    - **Password**: the password of the database user

    ![Remote SQL endpoint form with the JDBC URL, the table and the source query](remote-sql-endpoint-connection.png){ class="bordered" width="70%" }

    ![Remote SQL endpoint form with the limit and the query strategy](remote-sql-endpoint-query-strategy.png){ class="bordered" width="70%" }

    The source query is a starting value.
    The workflow replaces it on every run.
    The query strategy makes the dataset execute the source query as it is, without paging.

4. Click **Create**.

## 2 Create the metadata graph

The metadata graph holds the offset of the last run.
It identifies the dataset by its IRI, which is composed of the project ID and the dataset ID:

```text
http://dataintegration.eccenca.com/<project-id>/<dataset-id>
```

Both IDs are part of the URL of the dataset in Build, for example `…/workbench/projects/tutorial-jdbc/dataset/services-table`.
Build generates an ID from the label and appends a suffix to it, so read both IDs from the URL.

1. Download [services-metadata.ttl](services-metadata.ttl):

    ```turtle
    @prefix owl: <http://www.w3.org/2002/07/owl#> .
    @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
    @prefix func: <https://vocab.eccenca.com/di/functions/param_Jdbc_> .

    <http://ld.company.org/services-jdbc-metadata/>
        a <http://rdfs.org/ns/void#Dataset> ;
        rdfs:label "Services Metadata"@en ;
        owl:imports <http://di.eccenca.com/project/tutorial-jdbc> .

    <http://dataintegration.eccenca.com/tutorial-jdbc/services-table>
        func:lastOffset "0" .
    ```

    - `owl:imports` adds the project graph `http://di.eccenca.com/project/<project-id>`.
        It holds the parameters of the dataset, among them `limit` and `table`.
    - `func:lastOffset` is the offset of the last run.
        It starts at `0`, the first row of the table.

    If the project ID or the dataset ID differ from `tutorial-jdbc` and `services-table`, adjust both IRIs in the file.

2. Click the :eccenca-application-explore: **Knowledge graphs** icon in the main menu under **EXPLORE**.
3. In the **Graphs** drop-down, click :eccenca-item-add-artefact: **Add new graph** and select **New graph from File**.
4. Select the file `services-metadata.ttl`.
    The **Target graph URI** shows `http://ld.company.org/services-jdbc-metadata/`.
5. Select the **Add new graph** checkbox and click **Upload**.

Back in the Build project, create a dataset for the metadata graph:

1. Click :eccenca-item-add-artefact: **Create new**, search for `Knowledge Graph`, select **Knowledge Graph** and click **Add**.
2. Fill in the form and click **Create**:

    - **Label**: `Services Metadata Graph`
    - **Graph**: `http://ld.company.org/services-jdbc-metadata/`, confirmed with **Custom entry**

## 3 Compose the SQL query

A transformation reads the offset, the limit and the table name from the metadata graph and composes the SQL query.
Its output is the `sourceQuery` parameter of the Remote SQL endpoint.

1. Click :eccenca-item-add-artefact: **Create new**, select **Transform** and click **Add**.
2. Fill in the form:

    - **Label**: `Compose SQL Query with Offset and Limit`
    - **Input**: **Services Metadata Graph**
    - **Type**: `https://vocab.eccenca.com/di/Dataset`, confirmed with **Custom entry**
    - **Restriction**: `?a <https://vocab.eccenca.com/di/functions/param_Jdbc_limit> ?limit . ?a <https://vocab.eccenca.com/di/functions/param_Jdbc_lastOffset> ?offset .`

    The restriction selects the dataset that has both a limit and an offset.

3. Click **Create**.
4. In the **Mapping editor**, click **Add mapping** and select **Add value mapping**.
5. In **Target property**, enter `sourceQuery` and select **Create option 'sourceQuery'**.
6. Enter the **Mapping label** `SQL Query` and click **Save**.
    A root mapping is not needed.
7. Expand the rule **SQL Query** and click the :eccenca-item-edit: icon next to **Value formula**.
8. In the **Value formula editor**, build the formula from three **Constant** operators, three **Source path** operators and one **Concatenate** operator:

    - **Constant** `SELECT * FROM`, followed by a space
    - **Source path** `func:table`
    - **Constant** `LIMIT`, with a space before and after it
    - **Source path** `func:limit`
    - **Constant** `OFFSET`, with a space before and after it
    - **Source path** `func:lastOffset`

    Connect the operators to the inputs of **Concatenate** in this order, and click **Save**.
    The **Glue** of **Concatenate** stays empty, so the spaces in the constants separate the parts of the query.

    ![Value formula editor with three constants and three source paths connected to Concatenate](sql-query-value-formula.png){ class="bordered" width="50%" }

    The source paths use the project prefix `func` for `https://vocab.eccenca.com/di/functions/param_Jdbc_`.
    Without this prefix, enter the full IRIs, for example `<https://vocab.eccenca.com/di/functions/param_Jdbc_table>`.

The rule shows the composed query under **Examples of target data**:

![SQL Query mapping rule with the transformed value SELECT * FROM services LIMIT 5 OFFSET 0](sql-query-mapping-rule.png){ class="bordered" width="70%" }

## 4 Transform the table rows

A second transformation turns the rows of the table into RDF and writes them to a Knowledge Graph.

1. Create a **Knowledge Graph** dataset for the target graph:

    - **Label**: `Services Knowledge Graph`
    - **Graph**: `http://ld.company.org/services-jdbc/`, confirmed with **Custom entry**

2. Create a transformation with the input **Services Table (JDBC)** and map the columns of the table.
    [Lift data from tabular data such as CSV, XSLX or database tables](../lift-data-from-tabular-data-such-as-csv-xslx-or-database-tables/index.md) describes how.

    The next step reads the highest service ID from the property `http://ld.company.org/prod-vocab/id`.
    Map the column `id` to this property, together with the class `http://ld.company.org/prod-vocab/Service`.

The transformation **Transform Services Table -> RDF** in the project file maps `id`, `ServiceID`, `ServiceName`, `Price` and `Currency`.

## 5 Update the offset

A **SPARQL Update query** sets the offset in the metadata graph to the highest service ID in the Knowledge Graph.

1. Click :eccenca-item-add-artefact: **Create new**, search for `SPARQL Update`, select **SPARQL Update query** and click **Add**.
2. Enter the **Label** `Update Offset`.
3. In **SPARQL update query**, enter the following query:

    ```sparql
    PREFIX meta: <http://ld.company.org/services-jdbc-metadata/>
    PREFIX table: <http://dataintegration.eccenca.com/tutorial-jdbc/services-table>
    PREFIX func: <https://vocab.eccenca.com/di/functions/param_Jdbc_>
    PREFIX prod: <http://ld.company.org/prod-vocab/>
    PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

    DELETE { GRAPH meta: { table: func:lastOffset ?lastOffset . } }
    INSERT { GRAPH meta: { table: func:lastOffset ?newOffset . } }
    WHERE {
      {
        SELECT ?lastOffset
        WHERE { GRAPH meta: { table: func:lastOffset ?lastOffset } }
      }
      {
        SELECT (MAX(xsd:integer(?id)) AS ?newOffset)
        WHERE {
          GRAPH <http://ld.company.org/services-jdbc/> {
            ?service a prod:Service ;
              prod:id ?id .
          }
        }
      }
    }
    ```

    Adjust the IRIs of `meta:`, `table:` and the Knowledge Graph if they differ.
    `xsd:integer` converts the IDs to numbers, so that `MAX` compares them as numbers and not as text.

4. Click **Create**.

## 6 Build the workflow

The workflow connects the parts.
The composed SQL query goes into the config port of the Remote SQL endpoint, which replaces the configured source query for this run.
[Workflows](../workflows/index.md#workflow-reconfiguration) describes the config port.

1. Click :eccenca-item-add-artefact: **Create new**, select **Workflow** and click **Add**.
2. Enter the **Label** `Incremental Data Ingestion Workflow` and click **Create**.
3. Drag the items from the list on the left into the workflow editor and connect them from left to right:

    - **Services Metadata Graph** → **Compose SQL Query with Offset and Limit**
    - **Services Table (JDBC)** → **Transform Services Table -> RDF** → **Services Knowledge Graph** → **Update Offset** → **Services Metadata Graph**

    The second **Services Metadata Graph** is the same dataset again, as the output of **Update Offset**.

4. Click :eccenca-item-moremenu: on **Services Table (JDBC)** and select **Show config port**.
    The config port appears at the top of the node.
5. Connect the output of **Compose SQL Query with Offset and Limit** to the config port of **Services Table (JDBC)**.
6. Click **Save**.

![Workflow from the metadata graph through the SQL composition, the table, the transformation and the Knowledge Graph to the offset update](incremental-load-workflow.png){ class="bordered" }

## 7 Run the workflow

1. In the workflow editor, click :eccenca-item-start: to run the workflow.
2. Run the workflow again for the next rows.

Each run loads the next five rows and moves the offset.
With the twelve rows of `services.sql`, the runs load 5, 10 and 12 services, and the offset follows with `5`, `10` and `12`.
A run after the last row loads nothing new.

To check the state, run this query in :eccenca-application-queries: **Queries**:

```sparql
SELECT (COUNT(DISTINCT ?s) AS ?services) (SAMPLE(?off) AS ?offset)
WHERE {
  OPTIONAL { GRAPH <http://ld.company.org/services-jdbc/> { ?s a <http://ld.company.org/prod-vocab/Service> } }
  OPTIONAL { GRAPH <http://ld.company.org/services-jdbc-metadata/> { ?x <https://vocab.eccenca.com/di/functions/param_Jdbc_lastOffset> ?off } }
}
```
