---
icon: material/database-export
tags:
  - AdvancedTutorial
  - KnowledgeGraph
---
# Connect to Snowflake

## Introduction

This tutorial builds a Knowledge Graph from a table in Snowflake, a cloud data warehouse, with eccenca Corporate Memory.
A **Snowflake SQL endpoint** dataset reads the table, and a transformation turns its rows into resources of a sample vocabulary.

!!! abstract

    The complete tutorial is available as a [project file](tutorial-snowflake.project.zip).
    Import it

    - by using the web interface (:eccenca-item-add-artefact: **Create new** → **Project** → **Import project file**) or
    - by using the [command line interface](../../automate/cmemc-command-line-interface/index.md):

        ``` shell-session
        cmemc -c my-cmem project import tutorial-snowflake.project.zip tutorial-snowflake
        ```

    The project file contains no account, user or password.
    Enter them in the dataset **Products (Snowflake)** after the import.
    Create the table of step 1 and install the vocabulary of step 2 as well.

## Prerequisites

- A Snowflake account and its [account identifier](https://docs.snowflake.com/en/user-guide/admin-account-identifier), for example `myorg-myaccount`.
- A Snowflake user that signs in with a password, and a warehouse the user can use, for example `COMPUTE_WH`.
    For step 1, the user needs the privilege to create a database.
- Corporate Memory can reach `<orgname>-<account_name>.snowflakecomputing.com` on port `443`.

## Sample material

- Sample vocabulary with the classes and properties for the products: [products_vocabulary.nt](../products_vocabulary.nt)
- SQL script that creates the table `PRODUCT` with 1000 products: [products.sql](products.sql)

    ```sql
    CREATE DATABASE IF NOT EXISTS PRODUCT;
    CREATE SCHEMA IF NOT EXISTS PRODUCT.PRODUCTS;
    USE SCHEMA PRODUCT.PRODUCTS;

    CREATE OR REPLACE TABLE product (
        product_id        VARCHAR(12) NOT NULL PRIMARY KEY,
        product_name      VARCHAR(50) NOT NULL,
        height            INTEGER     NOT NULL,
        width             INTEGER     NOT NULL,
        depth             INTEGER     NOT NULL,
        weight            INTEGER     NOT NULL,
        product_manager   VARCHAR(50) NOT NULL,
        price             VARCHAR(10) NOT NULL
    );

    INSERT INTO product(product_id,product_name,height,width,depth,weight,product_manager,price) VALUES
     ('I241-8776317','Strain Compensator',12,68,15,8,'Baldwin.Dirksen@company.org','0,50 EUR')
    ,('D215-3449390','Gauge Crystal',77,58,19,15,'Wanja.Hoffmann@company.org','2,00 EUR')
    ...
    ```

## 1 Create the table in Snowflake

1. Sign in to Snowflake and open a new [SQL worksheet](https://docs.snowflake.com/en/user-guide/ui-snowsight-worksheets-gs).
2. Select a warehouse for the worksheet, for example `COMPUTE_WH`.
3. Paste the content of [products.sql](products.sql) into the worksheet and run all statements.

    The script creates the database `PRODUCT`, the schema `PRODUCTS` and the table `PRODUCT`, and inserts 1000 rows.

Snowflake stores names that are not quoted in upper case.
Corporate Memory shows the database, the schema, the table and the columns in upper case, for example `PRODUCT_ID`.

## 2 Install the vocabulary

The vocabulary contains the class and the properties that the mapping uses.

1. Click :eccenca-application-explore: **Knowledge graphs** in the main menu under **EXPLORE**.
2. Open the **Graphs** drop-down, click :eccenca-item-add-artefact: **Add new graph** and select **New graph from File**.
3. In the **Create graph by upload** dialog, add the file [products_vocabulary.nt](../products_vocabulary.nt).

    **Target graph URI** shows `http://ld.company.org/prod-vocab/`, taken from the file.

4. Select **Add new graph** and click **Upload**.

## 3 Create the project

1. Click :eccenca-artefact-project: **Projects** in the main menu under **BUILD**, and click :eccenca-item-add-artefact: **Create new**.
2. In the **Create new item** dialog, select **Project** and click **Add**.
3. Fill in the form:

    - **Title**: `Tutorial: Connect to Snowflake`
    - **Description** (optional): `Builds a Knowledge Graph from a Snowflake table.`

4. Click **Create**.

## 4 Create the Snowflake SQL endpoint

The **Snowflake SQL endpoint** dataset connects Corporate Memory to the table in Snowflake.

1. In the project, click :eccenca-item-add-artefact: **Create new**.
2. In the **Create new item** dialog, search for `Snowflake`, select **Snowflake SQL endpoint** and click **Add**.

    ![Create new item dialog with the search term Snowflake and Snowflake SQL endpoint selected](create-snowflake-sql-endpoint.png){ class="bordered" width="50%" }

3. Fill in the form:

    - **Label**: `Products (Snowflake)`
    - **Account URL hostname**: the account identifier followed by `.snowflakecomputing.com`, for example `myorg-myaccount.snowflakecomputing.com`
    - **User**: the Snowflake user
    - **Password**: the password of the Snowflake user

    ![CONNECTION section with the account URL hostname, the port, the user and the password](connection.png){ class="bordered" width="70%" }

4. Select the following values from the lists:

    - **Warehouse**: `COMPUTE_WH`
    - **Database**: `PRODUCT`
    - **Schema**: `PRODUCTS`
    - **Table**: `PRODUCT`

    ![Warehouse COMPUTE_WH, database PRODUCT, schema PRODUCTS and table PRODUCT selected](warehouse-database-schema-table.png){ class="bordered" width="70%" }

    The lists show what the Snowflake user can access, so fill in the connection first.
    When the connection changes after a selection, the form highlights the four fields with `This parameter depends on a changed parameter`.

5. Clear **Limit**.

    ![Empty Limit field and the query strategy Read one complete table](limit.png){ class="bordered" width="70%" }

    **Limit** is `10` by default, and the transformation then reads only the first 10 rows of the table.
    **Query strategy** stays at `Read one complete table. Execute an optional Spark SQL query.`

6. Click **Load preview**.

    **Data preview** shows the first rows of the table:

    ![Data preview with the columns PRODUCT_ID to PRICE and the first ten products](data-preview.png){ class="bordered" width="70%" }

7. Click **Create**.

## 5 Create the Knowledge Graph

The Knowledge Graph dataset is the target of the transformation.

1. Click :eccenca-item-add-artefact: **Create new**, search for `Knowledge Graph`, select **Knowledge Graph** and click **Add**.
2. Fill in the form:

    - **Label**: `Products Knowledge Graph`
    - **Graph**: `http://ld.company.org/snowflake-products/`, confirmed with **Custom entry**

    Without **Custom entry**, the **Graph** field stays empty.

3. Click **Create**.

## 6 Create the transformation

1. Click :eccenca-item-add-artefact: **Create new**, search for `Transform`, select **Transform** and click **Add**.
2. Fill in the form:

    - **Label**: `Lift Products`
    - **Input**: **Products (Snowflake)**, selected from the list
    - **Output dataset**: **Products Knowledge Graph**, selected from the list

    **Type** stays empty: the dataset reads one table.

3. Click **Create**.

    The transformation opens with the **Mapping editor** tab selected.

## 7 Map the products

The root mapping defines the class and the URI of the resources the transformation creates.

1. Click the root mapping at the top to expand it, and click **Edit**.
2. Fill in the root mapping:

    - **Target entity type**: `http://ld.company.org/prod-vocab/Product`, confirmed with **Create option**
    - **URI pattern**: click **Create custom pattern** and enter `http://ld.company.org/prod-inst/{PRODUCT_ID}`
    - **Mapping label**: `Product`

    Enter the full IRI of the class, so that the mapping uses the class of the products vocabulary.
    `{PRODUCT_ID}` is replaced by the value of the column `PRODUCT_ID` of each row.

3. Click **Save**.

    **Examples of target data** shows the first generated URI, `http://ld.company.org/prod-inst/I241-8776317`.

Add a value mapping for the name and one for the ID of each product:

1. Click **Add mapping** and select **Add value mapping**.
2. Fill in the value mapping:

    - **Target property**: enter `name` and select the entry with `pv:name`
    - **Data type**: `String`
    - **Value path**: `PRODUCT_NAME`
    - **Mapping label**: `product name`

    The list also offers `schema:name` and `sh:name`.

3. Click **Save**.
4. Repeat the steps for the ID:

    - **Target property**: enter `ID` and select the entry with `pv:id`
    - **Data type**: `String`
    - **Value path**: `PRODUCT_ID`
    - **Mapping label**: `product ID`

The mapping editor lists both rules under the root mapping:

![Root mapping Product with the rules product name and product ID](mapping-rules.png){ class="bordered" width="70%" }

## 8 Run the transformation

1. Select the **Transform execution** tab.
2. Click :eccenca-item-start: next to **Execute Transform**.

    The transformation reads the table from Snowflake and writes the products to the Knowledge Graph.
    The tab shows `Execution: 1000 entities generated` and a sample of the output entities.

    ![Transform execution with 1000 entities generated and the sample output entities of pv:Product](transform-execution.png){ class="bordered" width="70%" }

## 9 View the Knowledge Graph

1. Click :eccenca-application-explore: **Knowledge graphs** in the main menu under **EXPLORE**.
2. Open the **Graphs** drop-down and enter `http://ld.company.org/snowflake-products/` in **Search graphs**.
3. Select the **All** tab, and select the graph from the list.
