---
tags:
    - Configuration
    - GraphInsights
---

# Graph Insights

## Introduction

Graph Insights is an extension of eccenca Corporate Memory for the visual exploration of knowledge graphs.
It runs as a separate service and is shown in Explore as the **Graph Insights** tab of a graph.

Setting it up takes three steps:

1. Enable the extension in the deployment.
2. Switch it on in the application view configuration of Explore.
3. Prepare a Graph Insights snapshot for each graph to explore.

## Enable Graph Insights

### Docker orchestration

Enable the extension on a running Corporate Memory deployment, in the directory of the Docker orchestration:

1. Copy the Graph Insights license to `licenses/graphinsights.lic`.

    ```bash
    cp your-license-file.lic licenses/graphinsights.lic
    ```

2. Start the extension.

    ```bash
    make enable-extension EXTENSION=graphinsights
    ```

    The target starts the `graphinsights` container, restarts Explore with the `graphinsights` Spring profile and adds the `/graphinsights` path to the Apache configuration.
    If the configuration file is not `environments/config.env`, name it in `CONFIGFILE`, as for every other make target.

The extension takes its settings from `environments/default.env` and the configuration file, and its service definition from `extensions/docker-compose.graphinsights.yml`.
`extensions/README.graphinsights.md` describes further options, for example custom or untrusted certificates.

### Kubernetes

In a Helm deployment, Graph Insights runs as an additional StatefulSet.

1. Create a secret with the license file.

    ```bash
    kubectl -n cmem create secret generic graphinsights-license \
        --from-file=graphinsights.lic=your-license-file.lic
    ```

    The chart mounts this secret with `subPath: graphinsights.lic`, so the key in the secret must be exactly `graphinsights.lic`.
    The name of the secret defaults to `graphinsights-license` and is set in `graphinsights.license` in the values file.

2. Enable Graph Insights in `values.yaml`.

    ```yaml
    graphinsights:
      enabled: true
    ```

3. Add the `/graphinsights` path to the Ingress or Route.
    The `values.yaml` of the chart contains this entry as a comment:

    ```yaml
        - path: /graphinsights
          pathType: Prefix
          serviceName: graphinsights
          servicePort: 8080
    ```

4. Set the OAuth clients and their credentials, see [Helm](#helm).

The chart renders the configuration described below from these files, which usually need no change:

- `configuration-files/explore-application.yml` for Explore
- `configuration-files/cmem.integration.config.yml` for Graph Insights

The Helm values file documents every option.
See also [Kubernetes deployments](../../installation/scenario-k8s-deployment/index.md).

## Activate Graph Insights in Explore

Graph Insights is switched off in every application view by default.

!!! info

    The `enableGraphInsights` setting is part of every application view, whether the extension runs or not.
    Switching it on without a running Graph Insights service does not give a working **Graph Insights** tab.

1. Open the :eccenca-module-workspace-configuration: [**Application view configuration**](../../../explore-and-author/workspace-configuration/index.md) module.
2. Select the application view to change.
3. Expand the **Application view** section and find `enableGraphInsights`.
    The switch next to it shows the value of the system default, `false`, and cannot be changed.
4. Select **Override**.

    ![enableGraphInsights with the system default false and the Override button](explore-application-view-graphinsights-override.png){ class="bordered" }

5. Set the new switch to `true` and select **Save** in the header.

    ![enableGraphInsights overridden with true, and the Save button in the header](explore-application-view-enable-graphinsights.png){ class="bordered" }

To return to the system default, select :eccenca-item-remove: next to the switch, then **Save**.

## Prepare a Graph Insights snapshot

Graph Insights works on a snapshot of a graph, which is prepared once per graph.

1. Open :eccenca-application-explore: **Knowledge graphs**.
2. Open the graph list under **Graphs**.
3. In the row of the graph, select :eccenca-graph-insights-add: **Prepare Graph Insights snapshot**.

    ![Graph list with the Prepare Graph Insights snapshot button](explore-add-snapshot.png){ class="bordered" }

The **Graph Insights** tab appears next to the other tabs of the graph.

![Graph Insights tab of a graph](explore-select-graphinsights-tab.png){ class="bordered" }

Once the snapshot exists, the same button reads **Remove Graph Insights snapshot**.
Removing the snapshot removes the **Graph Insights** tab of that graph.

## Configuration

This section describes the configuration in case the default behavior needs to change.
Graph Insights is integrated into Explore, so both Explore and Graph Insights itself are configured.

The Docker orchestration enables the extension through a Spring profile.
The Helm chart uses templates and a single profile instead, so the files differ between the deployments, while the variable names and the configuration snippets are the same.

### Explore configuration

In the **Docker orchestration**, Explore loads `conf/explore/application-graphinsights.yml` as the `graphinsights` profile.
Environment variables are set in `environments/default.env` and the configuration file.
The memory settings are in the loaded memory profile, for example `environments/config.mem.16g.env`.
The Explore service with the extension is defined in `extensions/docker-compose.graphinsights.yml`.

In **Helm deployments**, the section is the `.Values.graphinsights.enabled` block of `configuration-files/explore-application.yml`, where most of the configuration is inserted with Go templates.
Some environment variables are set in `values.yaml` and rendered into the ConfigMap `templates/explore-configmap.yaml`.

Explore connects to Graph Insights with the service client `explore-service` in its `application.yml`:

```yaml
      explore-service:
        client-id: ${EXPLORE_CMEM_SERVICE_CLIENT}
        client-secret: ${EXPLORE_CMEM_SERVICE_CLIENT_SECRET}
        authorization-grant-type: client_credentials
        provider: keycloak
```

The Docker orchestration sets these variables in `docker-compose.yml`, by default to `cmem-service-account`.
The Helm chart sets them from `global.graphinsightsClientId` and `global.graphinsightsClientSecret` when Graph Insights is enabled, see [OAuth clients](#oauth-clients).

```yaml title="conf/explore/application-graphinsights.yml"
semspect:
  enabled: true
  integration:
    url: http://graphinsights:8080/graphinsights
    externalUrl: ${DEPLOY_BASE_URL}/graphinsights
    automaticResyncCronExpression: "0 0/30 8-10 * * *"
    localDatasetStatePath: /graphinsights/infinispan
    ### Configure either fileShareIntegrationSettings or graph-store-integration-settings
    # fileShareIntegrationSettings:
    localGraphStoragePathExplore: /graphinsights
    # localGraphStoragePathSemspect: /explore-share/
    graph-store-integration-settings:
      semspect-dataplatform-url: http://explore/dataplatform
```

### Graph Insights configuration

Like Explore, Graph Insights is a Spring Boot application, configured with environment variables and a YAML file.

In the **Docker orchestration**, the file is `conf/graphinsights/cmem.integration.config.yml`.
Environment variables are set in `environments/default.env` and the configuration file.
The memory settings are in the loaded memory profile, for example `environments/config.mem.16g.env`.
The service is defined in `extensions/docker-compose.graphinsights.yml`.

In **Helm deployments**, the file is `configuration-files/cmem.integration.config.yml`, rendered into a ConfigMap and mounted into the Graph Insights StatefulSet.
Environment variables are set in `values.yaml` and rendered into the ConfigMap `templates/graphinsights-configmap.yaml`.
Memory, CPU and disk sizing are set in `values.yaml`.

The file of the Docker orchestration is shown below.
The file of the Helm chart differs in a few details, for example it reads the issuer from `OAUTH_ISSUER_URL` instead of `OAUTH_ISSUER_URI`.

```yaml title="conf/graphinsights/cmem.integration.config.yml"
semspect:
  extensions: cmem
  extension.cmem:
    baseUri: "${DEPLOY_BASE_URL}"
    authorization:
      cacheDuration: 60
  core:
    enableCaptionPropertySelection: false
    enableDescriptionPropertySelection: false
    appNameOverride: "Graph Insights"
# Enable this to activate depiction resolving from given external domains and svg mime type
#    payloadResolution:
#      allowedRedirectDomains:
#        - "*.eccenca.com"
#      allowedDataUrlMimeTypes: [ "image/png", "image/jpeg", "image/gif", "image/webp", "image/svg+xml"]

frontend:
  enableLogo: false
  enableAboutWindow: false
  singleDatabaseMode: true
  enableIframeOnlyMode: true
  enableCopyDeepLink: false
  fontFamily: "Roboto, helvetica, arial, sans-serif"
  fontFace: >
    @font-face {
          font-family: 'Roboto';
          font-style: normal;
          font-weight: 400;
          src: url('https://eccenca.com/layouts/default/fonts/roboto-v20-latin-regular.woff2') format('woff2');
    }

  trustedOrigins:
    - "${DEPLOY_BASE_URL}"
    - "${DEPLOY_BASE_URL}/*"

  backlink:
    objectURLTemplate: ${DEPLOY_BASE_URL}/{workspaceID}/explore?resource={objectID}&graph={contextGraphIRI}
    categoryURLTemplate: ${DEPLOY_BASE_URL}/{workspaceID}/explore?type={categoryID}&graph={contextGraphIRI}
    objectBacklinkDestination: "CMEM"
    categoryBacklinkDestination: "CMEM"
    multiObjectBacklinkDestination: "CMEM"
  debug: true
  logLevel: info

# secure /api/** via resourceserver
spring.security.oauth2:
  resourceserver:
    jwt:
      jwk-set-uri: "${OAUTH_JWK_SET_URL}"
  # semspect backend for frontend as oauth2client
  # To enable SLO add this as back-channel logout uri to the client semspect uses:
  # http://docker.localhost/graphinsights/logout/connect/back-channel/keycloak
  client:
    registration:
      keycloak:
        client-id: "${GRAPHINSIGHTS_OAUTH_CLIENT_ID}"
        authorization-grant-type: "authorization_code"
        client-authentication-method: "client_secret_basic"
        # not needed here because we never login to semspect directly
        redirectUri: "${DEPLOY_BASE_URL}/graphinsights/login/oauth2/code/{registrationId}"
        # openid is mandatory as spring somehow does not add it to the userinfo request
        scope:
          - openid
          - profile
          - email
      # service account used for datastore access
      semspect-service:
        client-id: "${GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_ID}"
        client-secret: "${GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_SECRET}"
        authorization-grant-type: client_credentials
        provider: keycloak
    provider:
      keycloak:
        issuer-uri: "${OAUTH_ISSUER_URI}"
        user-name-attribute: "preferred_username"

# same (fixed) session timeout as explore backend
server.servlet.session.timeout: 36000s
logging.level.root: DEBUG
```

### Resources

See [Graph Insights sizing](../../requirements/graph-insights-sizing.md).

## OAuth clients

Like Explore and Build, Graph Insights authenticates with two clients: one for signing in with the browser, and one for the communication between the components.
The defaults differ between the deployments:

| Client | Docker orchestration | Helm chart |
| --- | --- | --- |
| browser | `cmem` | `graph-insights` |
| communication between the components | `cmem-service-account` | `graph-insights-service-account` |

The `cmem` realm that the Docker orchestration creates on a new Keycloak database contains both pairs of clients.
The redirect URI and the backchannel logout URL of `graph-insights` are already set.
Use the separate clients when Graph Insights needs its own credentials, for example in production.

### Docker orchestration

To switch to the separate clients:

1. In the Keycloak admin console, select **Manage realms**, then `cmem`.
2. Select **Clients**, then `graph-insights-service-account`, then the **Credentials** tab.
3. Next to **Client Secret**, select **Regenerate**, then **Yes**, and copy the new secret.

    ![Credentials tab of graph-insights-service-account with the Regenerate button](keycloak-client-secret-regenerate.png){ class="bordered" }

4. Set the clients and the new secret in the configuration file:

    ```bash
    GRAPHINSIGHTS_OAUTH_CLIENT_ID=graph-insights
    GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_ID=graph-insights-service-account
    GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_SECRET=YourNewSecret
    ```

    `environments/default.env` contains a placeholder for the secret, not the secret of the realm, so the secret must be set.

5. In `docker-compose.yml`, change the service client of Explore to these variables:

    ```yaml
          - "EXPLORE_CMEM_SERVICE_CLIENT=${GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_ID}"
          - "EXPLORE_CMEM_SERVICE_CLIENT_SECRET=${GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_SECRET}"
    ```

    By default, these lines use `${CMEM_SERVICE_ACCOUNT_CLIENT_ID}` and `${CMEM_SERVICE_ACCOUNT_CLIENT_SECRET}`.

6. In `extensions/docker-compose.graphinsights.yml`, change the service client of Graph Insights the same way:

    ```yaml
          - "GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_ID=${GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_ID}"
          - "GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_SECRET=${GRAPHINSIGHTS_OAUTH_SERVICE_CLIENT_SECRET}"
    ```

7. Restart Explore and Graph Insights with the new settings:

    ```bash
    make enable-extension EXTENSION=graphinsights
    ```

[Changing passwords and keys](../keycloak/change-passwords-and-keys/index.md) describes how to change the other secrets of the deployment.

### Helm

The Helm chart uses the separate clients by default.
Set the secret of `graph-insights-service-account` in `values.yaml`, and check that both clients exist in the realm:

```yaml
global:
  # GraphInsights service account OAuth credentials (if using GraphInsights).
  # Can use the same credentials as Corporate Memory or separate ones.
  graphinsightsClientId: graph-insights-service-account
  graphinsightsClientSecret: changeme  # IMPORTANT: Change this to a secure value!

  # OAuth client ID for GraphInsights frontend authentication.
  # Default: "graph-insights" (must exist in your Keycloak realm if GraphInsights is enabled).
  oauthClientIdGraphInsights: graph-insights
```

Explore uses the same service client for Graph Insights: the chart passes `graphinsightsClientId` and `graphinsightsClientSecret` to Explore as well.
To use the clients of Corporate Memory instead, set `graphinsightsClientId` to `cmem-service-account` with its secret, and `oauthClientIdGraphInsights` to `cmem`.

### Existing Keycloak database

The separate clients only exist in a realm created from the database dump of the Docker orchestration.
For an existing Keycloak database or an external Keycloak, create them as described in [Keycloak: client configuration](../keycloak/index.md#client-configuration):

- `graph-insights` like `cmem`, for signing in with the browser
- `graph-insights-service-account` like `cmem-service-account`, for the communication between the components

### Backchannel logout

Signing out of Corporate Memory signs out of Graph Insights only if the browser client has a backchannel logout URL.
Set it on the client that Graph Insights uses for the browser, `graph-insights` or `cmem`:

1. In the Keycloak admin console, select **Manage realms**, then `cmem`.
2. Select **Clients**, then the client.
3. On the **Settings** tab, under **Logout settings**, set **Backchannel logout URL** to `https://cmem.example.net/graphinsights/logout/connect/back-channel/keycloak`, with the base URL of the deployment.
4. Select **Save**.

![Logout settings of the graph-insights client with the Backchannel logout URL](keycloak-client-backchannel.png){ class="bordered" }

In a realm created by the Docker orchestration, both `cmem` and `graph-insights` already have this URL.
