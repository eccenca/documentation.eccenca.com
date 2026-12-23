---
tags:
    - Configuration
    - Security
    - Keycloak
---
# Configure eccenca Corporate Memory with an external Keycloak

## Introduction

An existing Keycloak can serve eccenca Corporate Memory instead of the Keycloak that comes with the deployment, for example a central Keycloak of the organization, or one Keycloak for several stages of Corporate Memory.
Such a Keycloak often runs on its own host, for example `https://keycloak.example.com`, while Corporate Memory runs on `https://cmem.example.com`.

To have Corporate Memory sign users in and out through that Keycloak, configure Keycloak, then the Docker orchestration or the Helm chart, and cmemc.

## Prerequisites

- Keycloak 26 with the realm `cmem` and the clients Corporate Memory needs, see [Keycloak](../index.md).
- Graph Insights, when it is enabled, needs its clients as well, see [Graph Insights OAuth clients](../../graphinsights/index.md#oauth-clients).

## Keycloak

The clients of the realm accept redirects only to the Corporate Memory host.
In the realm `cmem`, select **Clients**, select the client `cmem`, and set the following in **Access settings**:

- **Root URL**: the URL of Corporate Memory, for example `https://cmem.example.com`
- **Valid redirect URIs**: one entry per component, relative to the root URL:
    - `/dataplatform/login/oauth2/code/keycloak`
    - `/dataintegration/login`
    - `/marketplace/auth/callback`
    - `/graphinsights/login/oauth2/code/keycloak`
- **Valid post logout redirect URIs**: `+`, which accepts the valid redirect URIs, and the URL of Corporate Memory, for example `https://cmem.example.com`

![The Access settings of the cmem client in Keycloak, with the root URL, one valid redirect URI per component and the valid post logout redirect URIs](client-redirect-uri.png){ class="bordered" width="70%" }

Set the same **Root URL** in the clients `marketplace` and `graph-insights`.
The backchannel logout URL of Graph Insights also points to the Corporate Memory host, see [Backchannel logout](../../graphinsights/index.md#backchannel-logout).

**Web origins** stay empty.
Corporate Memory does not call Keycloak from the browser across origins: signing in and signing out are browser redirects.
Neither Keycloak nor Corporate Memory needs a CORS setting for an external Keycloak.

## Docker orchestration

### Configuration file

Set the issuer URL of the realm in the configuration file of the orchestration, for example `environments/config.env`:

```bash
OAUTH_ISSUER_URI=https://keycloak.example.com/auth/realms/cmem
```

The value is the `issuer` of the realm, as given in `https://keycloak.example.com/auth/realms/cmem/.well-known/openid-configuration`.
`environments/default.env` derives the other endpoints from it, so Explore, Build and Graph Insights use the external Keycloak without further settings:

```bash
OAUTH_AUTHORIZATION_URL=${OAUTH_ISSUER_URI}/protocol/openid-connect/auth
OAUTH_TOKEN_URL=${OAUTH_ISSUER_URI}/protocol/openid-connect/token
OAUTH_JWK_SET_URL=${OAUTH_ISSUER_URI}/protocol/openid-connect/certs
OAUTH_USERINFO_URL=${OAUTH_ISSUER_URI}/protocol/openid-connect/userinfo
OAUTH_LOGOUT_URL=${OAUTH_ISSUER_URI}/protocol/openid-connect/logout
OAUTH_LOGOUT_REDIRECT_URL=${DEPLOY_BASE_URL}
```

Signing out ends the session in Keycloak and returns to `OAUTH_LOGOUT_REDIRECT_URL`, which has to be a valid post logout redirect URI of the client.

### Marketplace and cmemc service

Two services in `docker-compose.yml` do not take the Keycloak URL from the configuration file.
Change them as follows:

- In the service `marketplace`, set `ECC_MARKETPLACE_KEYCLOAK_URL` to the base URL of the external Keycloak.
  The default `${DEPLOY_BASE_URL}/auth/` points to the Keycloak of the orchestration, and the Marketplace fails without the change.
- In the service `cmemc`, add `KEYCLOAK_BASE_URI` to `environment`.
  The service checks the connection at startup, and `make bootstrap` uses it.

```yaml
  cmemc:
    environment:
      - "KEYCLOAK_BASE_URI=https://keycloak.example.com/auth/"

  marketplace:
    environment:
      - "ECC_MARKETPLACE_KEYCLOAK_URL=https://keycloak.example.com/auth/"
```

The base URL is the URL of Keycloak up to `/realms`, including a relative path such as `/auth`.

### Certificate of the external Keycloak

Explore, Build, the Marketplace and Graph Insights connect to Keycloak over HTTPS.
If its certificate is not signed by a public certificate authority, add the certificate, or the certificate of the authority that signed it, as a `.pem` file to `conf/ssl/<DEPLOYHOST>/certs`.
The services add every `.pem` and `.crt` file of that directory to their trust stores when they start.

The orchestration still starts its own `keycloak` service, because other services depend on it.
Corporate Memory does not use it once the settings above are made.

## Helm chart

Set the Keycloak URLs and the client IDs in the `global` section of the values:

```yaml
global:
  # Keycloak base URL, used by cmemc in the bootstrap and backup jobs and by the Marketplace
  keycloakBaseUrl: https://keycloak.example.com/auth/
  # issuer URL of the realm, used by Explore, Build and Graph Insights
  keycloakIssuerUrl: https://keycloak.example.com/auth/realms/cmem
  # client for signing in to Explore and Build
  oauthClientId: cmem
  # client for signing in to Graph Insights
  oauthClientIdGraphInsights: graph-insights
```

The chart derives the endpoints and the logout URL from `keycloakIssuerUrl`.
To use another Keycloak URL for the Marketplace only, set `marketplace.config.keycloakUrl`.

## cmemc

cmemc requests its tokens from Keycloak directly.
Set the base URL of the external Keycloak in the connection, for example as environment variables:

```bash
KEYCLOAK_BASE_URI=https://keycloak.example.com/auth/
KEYCLOAK_REALM_ID=cmem
```

`KEYCLOAK_BASE_URI` includes the relative path `/auth`.
Without it, Keycloak answers the token request with `404`.
For the other variables of a connection, see [Environment-based configuration](../../../../automate/cmemc-command-line-interface/configuration/environment-based-configuration/index.md).
