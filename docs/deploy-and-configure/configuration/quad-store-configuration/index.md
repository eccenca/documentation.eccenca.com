---
tags:
    - Configuration
---
# Quad Store Configuration

## Virtuoso setup

This section only covers setup options that have a direct impact on the interoperability between Explore and Virtuoso.
There are far more options which can significantly improve the overall performance.
For an overview of all configuration files and options of Virtuoso refer to the [OpenLink Virtuoso Universal Server Documentation](https://docs.openlinksw.com/virtuoso/).
Ensure to add the suggested parameters to the corresponding subsections of the configuration file before starting the server.

### Compatibility

- **Virtuoso 7.2.4.2** - Explore is compatible with [Virtuoso 7.2.4.2](https://github.com/openlink/virtuoso-opensource/releases/tag/v7.2.4.2). Compatibility with other versions is not guaranteed.

### Configuration

The following options apply to the Virtuoso configuration file `virtuoso.ini`. Check these options before starting Explore and adjust them if necessary.

#### SSL support

Mandatory configuration if `sparqlEndpoints.virtuoso[i].sslEnabled=true`. The server must have a valid certificate, which must be trusted by the system where Explore backend (DataPlatform) runs. In this case, the `sparqlEndpoints.virtuoso[i].port` property must point to the `SSLServerPort`.

```conf
[Parameters]
SSLServerPort      = 2111
;; Make sure that <PATH_TO_CERTS_DIR> is contained by DirsAllowed
SSLCertificate     = <PATH_TO_CERTS_DIR>/public-cert.pem
SSLPrivateKey      = <PATH_TO_CERTS_DIR>/private-key.pem
```

#### Transaction size limit (optional)

This option has impact on the maximum file size which can be uploaded using the SPARQL Graph Store endpoint and executing update queries.\
The maximum value you can set for this option is `2147483000` bytes.

```conf
[Parameters]
TransactionAfterImageLimit = <size_limit_in_bytes> # default 50000000
```

#### Database buffers

These options determine the amount of RAM used by Virtuoso to cache database files. To choose the appropriate values consult the `virtuoso.ini` file.

```conf
[Parameters]
NumberOfBuffers          = <size>
MaxDirtyBuffers          = <size>
```

#### ResultSet max rows

This setting is used to limit the number of rows in a result. The effective limit is the lowest value of this setting and the SPARQL query `LIMIT` clause value (if present). The exact value is situation-related and depends on the size of the datasets and the consequential number of returned rows. We recommend to set this option to `0` to disable the limitation.

```turtle
[SPARQL]
ResultSetMaxRows = 0 # default 10000
```

## GraphDB setup

This section covers the options that have a direct impact on the interoperability between Explore and GraphDB.
For an overview of all configuration options of GraphDB, refer to the [GraphDB documentation](https://graphdb.ontotext.com/documentation/).

### Compatibility  <!-- graphdb setup -->

- GraphDB 11.5.3 - Explore v26.3 supports GraphDB 11.5.3.

At startup, Explore reads the version of GraphDB and writes it to its log.
`cmemc admin status` shows it as the store version, for example `GraphDB/11.5.3 RDF4J/12`.

### Configuration  <!-- graphdb setup -->

The connection to GraphDB is configured in the Explore configuration, see [GraphDB](../explore/dataplatform/application-graphdb-full.md).

#### Repository

Explore creates its repository in GraphDB at startup if it does not exist yet (`store.graphdb.create-repository-on-startup`, default `true`).
The repository uses the ruleset `empty`, so GraphDB infers no statements, and has the context index and the literal index switched on.
A repository that is created in GraphDB beforehand needs the same settings.

#### Full-text search

Explore runs its searches on a Lucene connector of GraphDB, by default `http://www.ontotext.com/connectors/lucene/instance#cmembaseindex` (`store.graphdb.gdbBaseIndex`).
Explore creates this connector and keeps it in sync with `proxy.labelProperties`.

#### Data upload

Explore uploads files to GraphDB in one of two ways:

- Directly through the Graph Store API of GraphDB, which is the default (`store.graphdb.useDirectTransfer: true`).
- Through the import of the GraphDB Workbench (`store.graphdb.useDirectTransfer: false`).
    Explore writes the files to a directory that GraphDB reads as well.
    Set this directory in `store.graphdb.importDirectory`.

## Tentris setup

This section covers the options that have a direct impact on the interoperability between Explore and Tentris.
For an overview of all configuration options of Tentris, refer to the [Tentris documentation](https://docs.tentris.io/).

### Compatibility  <!-- tentris setup -->

- Tentris 1.7.0 - Explore v26.3 supports Tentris 1.7.0.

At startup, Explore reads the version of Tentris and writes it to its log.
`cmemc admin status` shows it as the store version, for example `TENTRIS/1.7.0`.

### License  <!-- tentris setup -->

Tentris needs a license file.
eccenca provides it together with the license for eccenca Corporate Memory.
Pass it to Tentris with the option `--license <path>`.
The Tentris Docker image reads the license from `/config/tentris-license.toml`.

### Configuration  <!-- tentris setup -->

Set the store type to `tentris` and point Explore to the Tentris server in the Explore configuration (`application.yml`):

```yaml
store:
  type: tentris
  tentris:
    host: "tentris.example.com"
    port: 9080
```

The following options apply to `store.tentris`:

- `host` - The host name of the Tentris server.
    Required.
- `port` - The port of the Tentris server.
    Default: `9080`.
- `sslEnabled` - Connect to Tentris with HTTPS instead of HTTP.
    Default: `false`.
- `enableQueryStreaming` - Send queries to the streaming endpoint `/stream` of Tentris instead of `/sparql`.
    Default: `true`.
- `graphListQuery` - The query Explore uses to list the graphs of the store.
    Default: `SELECT distinct ?g {graph ?g {?s ?p ?o}}`.

The general store options, such as `store.owlImportsResolution` and `store.authorization`, apply to Tentris the same way as to the other stores, see [Store configuration](../explore/dataplatform/application-full.md#store-configuration).

#### Default graph mode

Set the default graph mode of Tentris to `union`.
Tentris then treats the union of all graphs as the default graph, which matches the behavior of GraphDB.
With the Tentris default `standalone`, queries that name no graph with `GRAPH` or `FROM` return no results, for example in the query editor of Explore.

Set the option in the Tentris configuration file (`tentris-server-config.toml`):

```toml
[serve]
default-graph-mode = "union"
```

With the Tentris Docker image, set the environment variable `TENTRIS_DEFAULT_GRAPH_MODE=union` instead.
