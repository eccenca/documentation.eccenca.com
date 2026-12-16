---
title: "Integrations"
icon: octicons/cross-reference-24
hide:
    - toc
tags:
    - Build
    - Reference
---

# Integrations

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

The following services and applications integrate with eccenca Corporate Memory.
Some are used as part of a workflow, others control Corporate Memory from the outside:

<div class="grid cards" markdown>

- :simple-anthropic:{ .lg .middle } Anthropic / Claude

    ---

    Use the [Execute Instructions](../../build/reference/customtask/cmem_plugin_llm-ExecuteInstructions.md) or [Create Embeddings](../../build/reference/customtask/cmem_plugin_llm-CreateEmbeddings.md) task
    to interact with any
    [Anthropic / Claude provided Large Language Models](https://docs.claude.com/en/docs/about-claude/models/overview)
    (LLMs).


- :simple-googlegemini:{ .lg .middle } Antigravity CLI

    ---

    Connect the [Antigravity CLI](https://antigravity.google/docs/cli) (`agy`) to the Corporate Memory MCP
    servers with a bearer token, see [Agent Integration](../../automate/agent-integration/index.md).


- :other-apify:{ .lg .middle } Apify

    ---

    Use the [Run Apify actor](../../build/reference/customtask/cmem_plugin_apify-RunActor.md) task to run web scrapers and other
    [Apify](https://apify.com) actors, and process the resulting dataset in a workflow.


- :other-apacheavro:{ .lg .middle } Avro

    ---

    Use the [Avro](../../build/reference/dataset/avro.md) dataset to read and write files in the [Avro format](https://avro.apache.org/).


- :material-microsoft-azure:{ .lg .middle } Azure AI Foundry

    ---

    Use the [Execute Instructions](../../build/reference/customtask/cmem_plugin_llm-ExecuteInstructions.md) or [Create Embeddings](../../build/reference/customtask/cmem_plugin_llm-CreateEmbeddings.md) task
    to interact with any [Azure AI Foundry provided Large Language Models](https://ai.azure.com/catalog) (LLMs).


- :material-file-outline:{ .lg .middle } Binary Files

    ---

    Use the [Binary file](../../build/reference/dataset/binaryFile.md) dataset to read and write files of any format, such as images or
    PDF documents, as well as to compress and decompress ZIP archives.


- :other-ckan:{ .lg .middle } CKAN

    ---

    [Download the files](../../build/reference/customtask/cmem_plugin_ckan-Download.md) of a dataset from a
    [CKAN](https://ckan.org) service, or
    [publish files](../../build/reference/customtask/cmem_plugin_ckan-Upload.md) as the resources of a CKAN dataset.


- :simple-claude:{ .lg .middle } Claude Code

    ---

    Connect [Claude Code](https://claude.com/product/claude-code) to the Corporate Memory MCP servers and let it
    inspect, author and run projects, datasets, transformations and workflows, see
    [Agent Integration](../../automate/agent-integration/index.md).


- :fontawesome-brands-openai:{ .lg .middle } Codex

    ---

    Connect [Codex](https://developers.openai.com/codex/cli/) to the Corporate Memory MCP servers with an OAuth
    sign-in or a bearer token, see [Agent Integration](../../automate/agent-integration/index.md).


- :fontawesome-solid-file-csv:{ .lg .middle } CSV

    ---

    Comma-separated values (CSV) is a text data format which can be processed
    (read and write) with the [CSV Dataset](../../build/reference/dataset/csv.md).


- :simple-databricks:{ .lg .middle } Databricks

    ---

    [Databricks](http://databricks.com/) can be accessed with the [Remote SQL endpoint](../../build/reference/dataset/Jdbc.md) dataset and a [Custom JDBC driver](https://github.com/databricks/databricks-jdbc). Please have a look at [Setup and use of JDBC Drivers](../../deploy-and-configure/configuration/dataintegration/jdbc/index.md).


- :eccenca-module-marketplace:{ .lg .middle } eccenca Marketplace

    ---

    Manage [Marketplace Packages](../../develop/marketplace-packages/index.md) in workflows:
    [build package archives](../../build/reference/customtask/cmem_plugin_packages-BuildPackages.md),
    [bump their version](../../build/reference/customtask/cmem_plugin_packages-BumpVersions.md),
    [publish](../../build/reference/customtask/cmem_plugin_packages-PublishPackages.md) them to a Marketplace Server
    such as [eccenca.market](https://eccenca.market), and
    [install](../../build/reference/customtask/cmem_plugin_packages-InstallPackages.md) or
    [uninstall](../../build/reference/customtask/cmem_plugin_packages-UninstallPackages.md) them on an instance.


- :material-email-outline:{ .lg .middle } eMail / SMTP / IMAP

    ---

    Send plain text or HTML formatted [eMail messages](../../build/reference/customtask/SendEMail.md) using an SMTP server,
    or [Get emails](../../build/reference/customtask/cmem-plugin-email-GetEmails.md) including their attachments from an IMAP mailbox.


- :material-file-excel:{ .lg .middle } Excel

    ---

    Use the [Excel](../../build/reference/dataset/excel.md) task to read and write to Excel workbooks in the Open XML format (XLSX).


- :simple-openstreetmap:{ .lg .middle } Geocoding

    ---

    [Search addresses](../../build/reference/customtask/SearchAddresses.md) looks up locations from textual descriptions with a configurable
    geocoding service, such as [Nominatim](https://nominatim.org/),
    [Photon](https://photon.komoot.io/) or the
    [French Base Adresse Nationale](https://adresse.data.gouv.fr/).
    [Geocode addresses](../../build/reference/transformer/Uncategorized/cmem_plugin_geocoding-Geocode.md),
    [reverse geocode coordinates](../../build/reference/transformer/Uncategorized/cmem_plugin_geocoding-ReverseGeocode.md) and
    [search an area](../../build/reference/transformer/Uncategorized/cmem_plugin_geocoding-AreaSearch.md) with those services, with the
    geocoder of the German [Federal Agency for Cartography and Geodesy](https://www.bkg.bund.de/),
    with the French [Géoplateforme](https://geoservices.ign.fr/), or with any OGC Web Feature
    Service that serves address features.


- :simple-github:{ .lg .middle } GitHub

    ---

    [List](../../build/reference/customtask/cmem_plugin_git-List.md) and
    [download](../../build/reference/customtask/cmem_plugin_git-Download.md) files from a GitHub repository, or
    [commit](../../build/reference/customtask/cmem_plugin_git-Upload.md) the results of a workflow back into it.


- :simple-gitlab:{ .lg .middle } GitLab

    ---

    [List](../../build/reference/customtask/cmem_plugin_git-List.md) and
    [download](../../build/reference/customtask/cmem_plugin_git-Download.md) files from a GitLab repository, or
    [commit](../../build/reference/customtask/cmem_plugin_git-Upload.md) the results of a workflow back into it.


- :material-google-drive:{ .lg .middle } Google Drive

    ---

    Use the [Excel (Google Drive)](../../build/reference/dataset/googlespreadsheet.md) to read and write to Excel workbooks in Google Drive.


- :material-map-marker-path:{ .lg .middle } GPS and geo files

    ---

    Read GPX, KML, KMZ, GeoJSON and GML files as GeoSPARQL RDF with
    [Import GPS and geo data](../../build/reference/customtask/cmem_plugin_gps-ImportGeoData.md).


- :other-graphdb:{ .lg .middle } GraphDB

    ---

    Load and write Knowledge Graphs to an external GraphDB store by using the [SPARQL endpoint](../../build/reference/dataset/sparqlEndpoint.md) dataset. Query data from GraphDB by using the SPARQL [Construct](../../build/reference/customtask/sparqlCopyOperator.md), [Select](../../build/reference/customtask/sparqlSelectOperator.md) and [Update](../../build/reference/customtask/sparqlUpdateOperator.md) tasks. GraphDB can be used as the integrated Quad Store as well.


- :simple-graphql:{ .lg .middle } GraphQL

    ---

    Execute a [GraphQL query](../../build/reference/customtask/cmem_plugin_graphql-Query.md) and process the result in a workflow.


- :simple-apachehive:{ .lg .middle } Hive

    ---

    Read from or write to an embedded Apache [Hive database](../../build/reference/dataset/Hive.md) endpoint.


- :simple-jira:{ .lg .middle } Jira

    ---

    Execute a [JQL query](../../build/reference/customtask/cmem_plugin_jira-JqlQuery.md) on a Jira instance to fetch and integrate issue data.


- :material-code-json:{ .lg .middle } JSON

    ---

    Use the [JSON](../../build/reference/dataset/json.md) dataset to read and write JSON files (JavaScript Object Notation).


- :material-code-json:{ .lg .middle } JSON Lines

    ---

    Use the [JSON](../../build/reference/dataset/json.md) dataset to read and write files in the [JSON Lines](https://jsonlines.org/) text file format.


- :simple-apachekafka:{ .lg .middle } Kafka

    ---

    [Send](../../build/reference/customtask/cmem_plugin_kafka-SendMessages.md) and
    [receive messages](../../build/reference/customtask/cmem_plugin_kafka-ReceiveMessages.md) to and from a Kafka topic,
    on a plain broker as well as on a [Confluent Cloud](https://confluent.cloud) cluster.


- :simple-kubernetes:{ .lg .middle } Kubernetes

    ---

    [Execute a command in a kubernetes pod](../../build/reference/customtask/cmem_plugin_kubernetes-Execute.md) and capture its output for further processing.


- :simple-mariadb:{ .lg .middle } MariaDB

    ---

    MariaDB can be accessed with the [Remote SQL endpoint](../../build/reference/dataset/Jdbc.md) dataset (JDBC driver included).


- :simple-mattermost:{ .lg .middle } Mattermost

    ---

    Send workflow reports or any other message to users and groups in Mattermost with
    the [Send Mattermost messages](../../build/reference/customtask/cmem_plugin_mattermost.md) task.


- :material-microsoft:{ .lg .middle } Microsoft SQL

    ---

    The Microsoft SQL Server can be accessed with the [Remote SQL endpoint](../../build/reference/dataset/Jdbc.md) dataset (JDBC driver included).


- :simple-mistralai:{ .lg .middle } Mistral AI

    ---

    Use the [Execute Instructions](../../build/reference/customtask/cmem_plugin_llm-ExecuteInstructions.md) or [Create Embeddings](../../build/reference/customtask/cmem_plugin_llm-CreateEmbeddings.md) task
    to interact with any
    [Mistral AI provided Large Language Models](https://docs.mistral.ai/models/)
    (LLMs) through their OpenAI-compatible endpoint.


- :simple-mistralai:{ .lg .middle } Mistral Vibe

    ---

    Connect [Mistral Vibe](https://github.com/mistralai/mistral-vibe) to the Corporate Memory MCP servers with
    an OAuth sign-in or a bearer token, see [Agent Integration](../../automate/agent-integration/index.md).


- :simple-modelcontextprotocol:{ .lg .middle } Model Context Protocol

    ---

    Reach a [Model Context Protocol](https://modelcontextprotocol.io/) server from a workflow:
    [call one of its tools](../../build/reference/customtask/cmem_plugin_mcp-CallTool.md),
    [read one of its resources](../../build/reference/customtask/cmem_plugin_mcp-ReadResource.md), or list the
    [tools](../../build/reference/customtask/cmem_plugin_mcp-ListTools.md) and
    [resources](../../build/reference/customtask/cmem_plugin_mcp-ListResources.md) it offers.
    Corporate Memory serves MCP servers of its own as well, see
    [Agent Integration](../../automate/agent-integration/index.md).


- :fontawesome-solid-file-csv:{ .lg .middle } Multi CSV ZIP

    ---

    Use the [Multi CSV ZIP](../../build/reference/dataset/multiCsv.md) dataset to read and write multiple CSV files
    from and to a single ZIP archive.


- :simple-mysql:{ .lg .middle } MySQL

    ---

    MySQL can be accessed with the [Remote SQL endpoint](../../build/reference/dataset/Jdbc.md) dataset (JDBC driver included).


- :simple-n8n:{ .lg .middle } n8n

    ---

    Get data and trigger eccenca Corporate Memory build workflows with the
    [n8n Community Node](../../automate/n8n-node/index.md), which is published in the
    [n8n-nodes-corporate-memory repository](https://github.com/eccenca/n8n-nodes-corporate-memory).


- :simple-neo4j:{ .lg .middle } Neo4J

    ---

    Use the [Neo4j](../../build/reference/dataset/neo4j.md) dataset for reading and writing [Neo4j graphs](https://neo4j.com/).


- :simple-nextcloud:{ .lg .middle } Nextcloud

    ---

    Use a Nextcloud instance to [list](../../build/reference/customtask/cmem_plugin_nextcloud-List.md) and
    [download files](../../build/reference/customtask/cmem_plugin_nextcloud-Download.md) to process
    them, or [upload files](../../build/reference/customtask/cmem_plugin_nextcloud-Upload.md) created with Corporate Memory.


- :material-microsoft-office:{ .lg .middle } Office 365

    ---

    Use the [Excel (OneDrive, Office365)](../../build/reference/dataset/office365preadsheet.md) to read and write to Excel workbooks in Office 365, or
    [list](../../build/reference/customtask/cmem_plugin_office365-List.md),
    [download](../../build/reference/customtask/cmem_plugin_office365-Download.md) and
    [upload](../../build/reference/customtask/cmem_plugin_office365-Upload.md) files in Microsoft OneDrive or Sites.


- :simple-ollama:{ .lg .middle } Ollama

    ---

    Use the [Execute Instructions](../../build/reference/customtask/cmem_plugin_llm-ExecuteInstructions.md) or [Create Embeddings](../../build/reference/customtask/cmem_plugin_llm-CreateEmbeddings.md) task
    to interact with Ollama provided Large Language Models (LLMs).


- :fontawesome-brands-openai:{ .lg .middle } OpenAI

    ---

    Use the [Execute Instructions](../../build/reference/customtask/cmem_plugin_llm-ExecuteInstructions.md) or [Create Embeddings](../../build/reference/customtask/cmem_plugin_llm-CreateEmbeddings.md) task
    to interact with any [OpenAI provided Large Language Models](https://platform.openai.com/docs/models) (LLMs).


- :octicons-ai-model-24:{ .lg .middle } OpenRouter

    ---

    Use the [Execute Instructions](../../build/reference/customtask/cmem_plugin_llm-ExecuteInstructions.md) or [Create Embeddings](../../build/reference/customtask/cmem_plugin_llm-CreateEmbeddings.md) task
    to interact with any [OpenRouter provided Large Language Models](https://openrouter.ai/models) (LLMs).


- :other-apacheorc:{ .lg .middle } ORC

    ---

    Use the [ORC](../../build/reference/dataset/orc.md) dataset to read and write files in the [ORC](https://orc.apache.org/) format.


- :simple-apacheparquet:{ .lg .middle } Parquet

    ---

    Use the [Parquet](../../build/reference/dataset/parquet.md) dataset to read and write files in the [Parquet](https://parquet.apache.org/) format.


- :material-file-pdf-box:{ .lg .middle } PDF

    ---

    Read PDF documents with the [Binary file](../../build/reference/dataset/binaryFile.md) dataset and use
    [Extract from PDF files](../../build/reference/customtask/cmem_plugin_pdf_extract-pdf_extract-PdfExtract.md) to get their text and tables.


- :black_large_square:{ .lg .middle } pgvector

    ---

    Store vector embeddings into [pgvector](https://github.com/pgvector/pgvector)
    using the [Search Vector Embeddings](../../build/reference/customtask/cmem_plugin_pgvector-Search.md).


- :simple-postgresql:{ .lg .middle } PostgreSQL

    ---

    PostgreSQL can be accessed with the [Remote SQL endpoint](../../build/reference/dataset/Jdbc.md) dataset (JDBC driver included).


- :other-powerbi:{ .lg .middle } PowerBI

    ---

    Leverage Knowledge Graphs in PowerBI with the
    [Corporate Memory Power-BI-Connector](../../consume/consuming-graphs-in-power-bi/index.md).


- :other-qlever:{ .lg .middle } Qlever

    ---

    Load and write Knowledge Graphs to an external Qlever store by using the [SPARQL endpoint](../../build/reference/dataset/sparqlEndpoint.md) dataset. Query data from Qlever by using the SPARQL [Construct](../../build/reference/customtask/sparqlCopyOperator.md), [Select](../../build/reference/customtask/sparqlSelectOperator.md) and [Update](../../build/reference/customtask/sparqlUpdateOperator.md) tasks. Qlever can be used as the integrated Quad Store as well (beta).


- :simple-semanticweb:{ .lg .middle } RDF

    ---

    Use the [RDF file](../../build/reference/dataset/file.md) dataset to read and write files in the RDF formats
    ([N-Quads](https://www.w3.org/TR/n-quads/), [N-Triples](https://www.w3.org/TR/n-triples/),
    [Turtle](https://www.w3.org/TR/turtle/), [RDF/XML](https://www.w3.org/TR/rdf-syntax-grammar/) or
    [RDF/JSON](https://www.w3.org/TR/rdf-json/)).


- :other-redash:{ .lg .middle } Redash

    ---

    Leverage Knowledge Graphs in Redash with the integrated
    [Corporate Memory Redash-Connector](../../consume/consuming-graphs-with-redash/index.md).


- :material-application-braces-outline:{ .lg .middle } REST

    ---

    Execute REST requests using [Execute REST requests](../../build/reference/customtask/eccencaRestOperator.md).


- :fontawesome-brands-salesforce:{ .lg .middle } Salesforce

    ---

    Interact with Salesforce data, such as [Create/Update Salesforce Objects](../../build/reference/customtask/cmem_plugin_salesforce-workflow-operations-SobjectCreate.md) or
    execute a [SOQL query (Salesforce)](../../build/reference/customtask/cmem_plugin_salesforce-SoqlQuery.md).


- :simple-snowflake:{ .lg .middle } Snowflake

    ---

    Snowflake can be accessed with the [Snowflake SQL endpoint](../../build/reference/dataset/SnowflakeJdbc.md) dataset (JDBC driver included).


- :simple-apachespark:{ .lg .middle } Spark

    ---

    Apply a [Spark](https://spark.apache.org/) function to a specified field using [Execute Spark function](../../build/reference/customtask/SparkFunction.md).


- :simple-sqlite:{ .lg .middle } SQLite

    ---

    SQLite can be accessed with the [Remote SQL endpoint](../../build/reference/dataset/Jdbc.md) dataset and a [Custom JDBC driver](https://central.sonatype.com/artifact/org.xerial/sqlite-jdbc). Please have a look at [Setup and use of JDBC Drivers](../../deploy-and-configure/configuration/dataintegration/jdbc/index.md).


- :material-ssh:{ .lg .middle } SSH

    ---

    Interact with SSH servers: [list](../../build/reference/customtask/cmem_plugin_ssh-List.md),
    [download](../../build/reference/customtask/cmem_plugin_ssh-Download.md) and
    [upload](../../build/reference/customtask/cmem_plugin_ssh-Upload.md) files, or
    [execute commands](../../build/reference/customtask/cmem_plugin_ssh-Execute.md) on them.


- :other-tentris:{ .lg .middle } Tentris

    ---

    Load and write Knowledge Graphs to an external Tentris store by using the [SPARQL endpoint](../../build/reference/dataset/sparqlEndpoint.md) dataset. Query data from Tentris by using the SPARQL [Construct](../../build/reference/customtask/sparqlCopyOperator.md), [Select](../../build/reference/customtask/sparqlSelectOperator.md) and [Update](../../build/reference/customtask/sparqlUpdateOperator.md) tasks. Tentris can be used as the integrated Quad Store as well (beta).


- :material-text-box:{ .lg .middle } Text

    ---

    Use the [Text](../../build/reference/dataset/text.md) dataset to read and write plain text files.


- :simple-trino:{ .lg .middle } Trino

    ---

    [Trino](https://github.com/trinodb/trino) can be access with the [Remote SQL endpoint](../../build/reference/dataset/Jdbc.md) dataset and a [Custom JDBC driver](https://trino.io/docs/current/client/jdbc.html). Please have a look at [Setup and use of JDBC Drivers](../../deploy-and-configure/configuration/dataintegration/jdbc/index.md).


- :black_large_square:{ .lg .middle } Virtuoso

    ---

    Load and write Knowledge Graphs to an external Openlink Virtuoso store by using the [SPARQL endpoint](../../build/reference/dataset/sparqlEndpoint.md) dataset. Query data from Virtuoso by using the SPARQL [Construct](../../build/reference/customtask/sparqlCopyOperator.md), [Select](../../build/reference/customtask/sparqlSelectOperator.md) and [Update](../../build/reference/customtask/sparqlUpdateOperator.md) tasks. Virtuoso can be used as the integrated Quad Store as well (beta).


- :material-spider-web:{ .lg .middle } Web pages

    ---

    [Crawl web pages](../../build/reference/customtask/cmem_plugin_scrape-Crawl.md) by fetching URLs and following their
    links, then [extract entities from the HTML](../../build/reference/customtask/cmem_plugin_scrape-Extract.md) with CSS
    or XPath selectors, in a workflow task or as a
    [transformation](../../build/reference/transformer/Extract/cmem_plugin_scrape-ExtractTransform.md).


- :material-xml:{ .lg .middle } XML

    ---

    Load and write data to XML files with the [XML](../../build/reference/dataset/xml.md) dataset as well as
    [Parse XML](../../build/reference/customtask/XmlParserOperator.md) from external services.


- :simple-yaml:{ .lg .middle } YAML

    ---

    Load and integrate data from YAML files with the [Parse YAML](../../build/reference/customtask/cmem_plugin_yaml-parse.md) task.


- :material-code-json:{ .lg .middle } Zipped JSON

    ---

    Use the [JSON](../../build/reference/dataset/json.md) dataset to read and write JSON files in a ZIP Archive.




</div>
