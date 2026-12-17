---
tags:
    - Configuration
    - Security
---
# Production-ready settings

## Introduction

Before eccenca Corporate Memory is reachable from a network that is not fully trusted, check the following settings.
The [Docker orchestration](../docker-orchestration/index.md) of 26.3 already sets restrictive defaults for several of them.
The following sections say which defaults apply and what remains to be changed.

Change the default passwords and keys first, see [Change passwords and keys](../keycloak/change-passwords-and-keys/index.md).

## Run Corporate Memory over HTTPS

Run a deployment that is reachable from outside over HTTPS, see the HTTPS configuration of the [Docker orchestration](../docker-orchestration/index.md).

Over HTTPS, Explore and Keycloak set the `secure` flag on their session cookies, so that browsers send them over encrypted connections only.
Build sets it if `DATAINTEGRATION_SECURE_COOKIE` is `true`, which the HTTPS templates of the Docker orchestration do.

## Restrict the redirect URIs

Keycloak sends a user back to Corporate Memory only to the redirect URIs registered for the client.
As the [Keycloak Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/index.html#unspecific-redirect-uris_server_administration_guide) states:

> Make your registered redirect URIs as specific as possible. Registering vague redirect URIs for Authorization Code Flows may allow malicious clients to impersonate another client with broader access.

The `cmem` client of the Docker orchestration registers one relative redirect URI per component.
Keycloak resolves them against the **Root URL** of the client.
When the Docker orchestration starts with a new Keycloak database, it sets the **Root URL** and the **Valid post logout redirect URIs** of the shipped clients to `DEPLOY_BASE_URL`.
A new deployment needs no change here.

Check the settings of the client in the following cases:

- Corporate Memory uses a Keycloak outside the Docker orchestration.
- The URL of an existing deployment changes, for example from `http` to `https` or to another host.
  The Keycloak database keeps the previous URL.

To check and set them:

1. In the Keycloak admin console, select **Manage realms**, then `cmem`.
2. Select **Clients**, then `cmem`.
3. On the **Settings** tab, in **Access settings**, set the following fields:

    - **Root URL**: the URL of the deployment, for example `https://cmem.example.com`
    - **Valid redirect URIs**: the paths of the components in use, and no wildcards:
        - Explore: `/dataplatform/login/oauth2/code/keycloak`
        - Build: `/dataintegration/login`
        - Marketplace: `/marketplace/auth/callback`
        - Graph Insights: `/graphinsights/login/oauth2/code/keycloak`
    - **Valid post logout redirect URIs**: `+`, which allows the valid redirect URIs, and the URL of the deployment

4. Select **Save**.

![Access settings of the cmem client](client-access-settings.png){ class="bordered" width="70%" }

If the **Root URL** does not match the URL in the browser, including `http` or `https`, Keycloak refuses the sign-in with "Invalid parameter: redirect_uri".

The clients `marketplace` and `graph-insights` have a **Root URL** as well.
Check it in the same way if Marketplace or Graph Insights use their own client.

## Logout redirect of Explore and Build

After a sign-out, Explore and Build send the user to the URL of the deployment.
Keycloak accepts this redirect only if it is listed in **Valid post logout redirect URIs** of the client, as described in [Restrict the redirect URIs](#restrict-the-redirect-uris).

The Docker orchestration derives the logout settings from `DEPLOY_BASE_URL`, so they need no change:

- Explore: `DEPLOY_POST_LOGOUT_REDIRECT_URI`, which sets `deploy.post-logout-redirect-uri`
- Build: `OAUTH_LOGOUT_URL` and `OAUTH_LOGOUT_REDIRECT_URL`, which set `oauth.endSessionUrl` and `oauth.logoutRedirectUrl` in `dataintegration.conf`

Outside the Docker orchestration, set these properties in the configuration of Explore and Build:

```yaml
deploy.post-logout-redirect-uri: "https://cmem.example.com"
```

```conf
oauth.endSessionUrl = "https://cmem.example.com/auth/realms/cmem/protocol/openid-connect/logout"
oauth.logoutRedirectUrl = "https://cmem.example.com"
oauth.idToken = true
```

## Require HTTPS in Keycloak

Keycloak can refuse every request that does not use HTTPS.
In the shipped configuration, the realm `cmem` accepts HTTP.

1. In the Keycloak admin console, select **Manage realms**, then `cmem`.
2. Select **Realm settings**, then the **General** tab.
3. Set **Require SSL** to `All requests` and select **Save**.

![Require SSL with its options](realm-require-ssl.png){ class="bordered" width="70%" }

!!! warning

    With `All requests`, Keycloak answers every HTTP request with "HTTPS required".
    Browser sign-in and cmemc then stop working on a deployment that runs over HTTP.
    Set it only on a deployment that runs over HTTPS.

## Password policies

Keycloak can enforce strong passwords for the users it manages, for example a minimum length.

1. In the Keycloak admin console, select **Manage realms**, then `cmem`.
2. Select **Authentication**, then the **Policies** tab and **Password policy**.
3. Select **Add policy** and choose a policy, for example **Minimum Length**.
4. Set its value, for example `12`, and select **Save**.

Keycloak then refuses new passwords that do not meet the policy, for example with "Invalid password: minimum length 12.".

For the available policies, see [Password policies](https://www.keycloak.org/docs/latest/server_admin/index.html#_password-policies) in the Keycloak documentation.

## Cookie settings

Over HTTPS, the session cookies of Corporate Memory have the following attributes:

| Cookie | Set by | `Secure` | `SameSite` |
| --- | --- | --- | --- |
| `SESSION` | Explore | always over HTTPS | `Lax` |
| `PLAY_SESSION` | Build | if `DATAINTEGRATION_SECURE_COOKIE` is `true` | `Lax` |
| `KEYCLOAK_SESSION`, `KEYCLOAK_IDENTITY` and further | Keycloak | always over HTTPS | `None` |

In the Docker orchestration, `DATAINTEGRATION_SECURE_COOKIE` is `false` by default and `true` in the HTTPS templates.
Set it to `true` in the configuration file of every deployment that runs over HTTPS.
For the session settings of Build, see [Session configuration](https://www.playframework.com/documentation/2.8.x/SettingsSession) in the Play documentation.

## CORS settings

Cross-origin resource sharing (CORS) controls which other websites may send requests to Corporate Memory from a browser.
In the Docker orchestration, Explore and Build accept such requests from the URL of the deployment only (`DEPLOY_BASE_URL`).

To allow a browser application on another domain, change the following files of the Docker orchestration, then restart the containers of Explore and Build:

- Explore accepts a list of origins in `http.cors.allowedOrigins` in `conf/explore/application.yml`, see [Cross-origin resource sharing (CORS)](../explore/dataplatform/application-full.md#cross-origin-resource-sharing-cors).
  Add the origin to the list:

    ```yaml
    http:
      cors:
        allowedOrigins:
          - "${DEPLOY_BASE_URL}"
          - "https://app.example.com"
    ```

- Build accepts one origin only, in `cors.config.allowOrigins` in `conf/dataintegration/dataintegration.conf`.
  Replace `${DEPLOY_BASE_URL}` with the origin of the application.
  The web interface of Build keeps working, because it runs on the URL of the deployment and needs no CORS:

    ```conf
    cors.config.allowOrigins = "https://app.example.com"
    ```

Do not use `*`, which allows every website.
