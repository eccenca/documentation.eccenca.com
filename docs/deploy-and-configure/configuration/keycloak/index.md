---
tags:
    - Configuration
    - Security
    - Keycloak
---
# Keycloak

## Introduction

eccenca Corporate Memory uses Keycloak to authenticate users and technical accounts.
The following sections describe how to set up a realm, the clients, the groups and the users that Corporate Memory needs.
The screenshots show the admin console of Keycloak 26.

!!! info

    The [Docker orchestration](../docker-orchestration/index.md) ships a Keycloak with all of these settings, so [Scenario: Local Installation](../../installation/scenario-local-installation/index.md) and [Scenario: Single Node Cloud Installation](../../installation/scenario-single-node-cloud-installation/index.md) need none of the following steps.
    Follow them to connect Corporate Memory to an existing Keycloak.
    For details on the admin console, see the [Keycloak Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/).

## Realm configuration

1. In the Keycloak admin console, select **Manage realms**, then **Create realm**.
2. Enter `cmem` as **Realm name** and select **Create**.
3. Select **Realm settings**.
4. On the **General** tab, set **HTML Display name** to `<span class="ecc-logo"></span>eccenca Corporate Memory` and select **Save**.
5. If the `eccenca` theme is installed in Keycloak, set **Login theme** and **Account theme** on the **Themes** tab to `eccenca` and select **Save**.

!!! warning

    A realm can be exported and imported, but an exported realm does not contain the credentials of its users.

## Client configuration

Corporate Memory uses two clients:

- `cmem` signs in users to the web interfaces of Corporate Memory.
- `cmem-service-account` is a technical account.
  Build runs its schedulers with it, and cmemc and the Docker orchestration use it for administration tasks.

Marketplace and Graph Insights can use clients of their own, set up like `cmem` and `cmem-service-account`.
See [Login and Keycloak client](../marketplace/index.md#login-and-keycloak-client) for Marketplace and [OAuth configuration](../graphinsights/index.md#oauth-configuration) for Graph Insights.

### Access conditions, roles and groups

Corporate Memory grants rights through [access conditions](../access-conditions/index.md), which refer to users and groups.
To pass the groups to Corporate Memory, each client needs a mapper that adds them to the `groups` claim of the token:

- The `cmem` client uses a **Group Membership** mapper, which adds the groups of the signed-in user.
- A technical account such as `cmem-service-account` cannot be a member of a group.
  Its client therefore defines roles, and a **User Client Role** mapper adds them to the `groups` claim, where Corporate Memory reads them as groups.

The group `elds-admins` has all rights in Corporate Memory, regardless of the access conditions.
The Explore backend sets this group in `AUTHORIZATION_ABOX_ADMINGROUP=elds-admins`, see [Explore backend authorization configuration](../explore/dataplatform/application-full.md#authorization).

### Option 1: Import the clients from JSON files

The following files contain preconfigured clients:

- [`cmem.json`](cmem.json) - the `cmem` client.
- [`cmem-service-account.json`](cmem-service-account.json) - the `cmem-service-account` client, with its mappers.
- [`marketplace.json`](marketplace.json) - a client for Marketplace.
- [`graph-insights.json`](graph-insights.json) - a client for Graph Insights.

To import a client:

1. Download the file.
2. In the realm `cmem`, select **Clients**, then **Import client**.
3. Select **Browse** and select the downloaded file.
   The form shows the content of the file.
4. Select **Save**.

![Import client form with the content of cmem.json](import-client.png){ class="bordered" width="70%" }

After importing `cmem-service-account.json`, complete the client:

- On the **Credentials** tab, select **Regenerate** to replace the secret contained in the file.
- Create the role `elds-admins` and assign it, as described in steps 6 and 9 of [Add the `cmem-service-account` client](#add-the-cmem-service-account-client).

### Option 2: Create the clients manually

#### Add the `cmem` client

This client signs in users to Explore and Build.
The same steps create a client for Marketplace or Graph Insights.

1. In the realm `cmem`, select **Clients**, then **Create client**.
2. In **General settings**, keep `OpenID Connect` as **Client type**, enter `cmem` as **Client ID** and, optionally, a **Name**.
   Select **Next**.

    ![General settings of a new client](create-client-general-settings.png){ class="bordered" width="70%" }

3. In **Capability config**, keep **Client authentication** and **Authorization** switched off, and keep **Standard flow** selected.
   Select **Next**.

    ![Capability config of the cmem client](create-client-capability-config.png){ class="bordered" width="70%" }

4. In **Login settings**, enter the URL of the deployment with a trailing `/*` in **Valid redirect URIs**, for example `https://corporate-memory.example.com/*`.
   Select **Save**.

    ![Login settings with a valid redirect URI](create-client-login-settings.png){ class="bordered" width="70%" }

5. On the **Client scopes** tab of the client, select `cmem-dedicated`.
6. Select **Configure a new mapper**, then **Group Membership**.
7. Set the mapper as follows and select **Save**:

    - **Name**: `groups`
    - **Token Claim Name**: `groups`
    - **Full group path**: Off
    - **Add to ID token**: Off
    - **Add to access token**: On
    - **Add to userinfo**: On

    ![Group Membership mapper](mapper-group-membership.png){ class="bordered" width="70%" }

In the [Docker orchestration](../docker-orchestration/index.md), set this client ID in `OAUTH_CLIENT_ID` in the configuration file.
The default is `cmem`.

#### Add the `cmem-service-account` client

This client is the technical account of Build schedulers and of cmemc.
To create a technical account with fewer rights, give its role another name than `elds-admins` and grant the rights through an [access condition](../access-conditions/index.md) for that name.

1. In the realm `cmem`, select **Clients**, then **Create client**.
2. In **General settings**, enter `cmem-service-account` as **Client ID** and select **Next**.
3. In **Capability config**, switch **Client authentication** on, keep **Authorization** switched off, clear **Standard flow** and select **Service account roles**.
   Select **Next**.

    ![Capability config of the cmem-service-account client](service-account-capability-config.png){ class="bordered" width="70%" }

4. In **Login settings**, select **Save**.
5. On the **Credentials** tab, copy the **Client Secret**.

    ![Credentials tab with the client secret](service-account-credentials.png){ class="bordered" width="70%" }

6. On the **Roles** tab, select **Create role**, enter `elds-admins` as **Role name** and select **Save**.

    ![Create role form](service-account-create-role.png){ class="bordered" width="70%" }

7. On the **Client scopes** tab of the client, select `cmem-service-account-dedicated`, then **Configure a new mapper** and **User Client Role**.
   If the scope already has mappers, select **Add mapper**, then **By configuration**.
8. Set the mapper as follows and select **Save**:

    - **Name**: `roles`
    - **Client ID**: select **Select client**, select `cmem-service-account` and select **Add**
    - **Multivalued**: On
    - **Token Claim Name**: `groups`
    - **Add to ID token**: On
    - **Add to access token**: On
    - **Add to userinfo**: On

    ![User Client Role mapper](mapper-user-client-role.png){ class="bordered" width="70%" }

9. On the **Service account roles** tab, select **Assign role**, then **Client roles**.
   Select the role `elds-admins` of the client `cmem-service-account` and select **Assign**.

    ![Assign the client role elds-admins](service-account-assign-role.png){ class="bordered" width="70%" }

## Corporate Memory configuration after setting up clients

Build runs its schedulers with the `cmem-service-account` client.
Configure the client ID and secret:

- In the Docker orchestration, set them in the configuration file:

    ```bash
    CMEM_SERVICE_ACCOUNT_CLIENT_ID=cmem-service-account
    CMEM_SERVICE_ACCOUNT_CLIENT_SECRET=YourSecret
    ```

    The orchestration passes these values to Explore, Build and cmemc.

- In Helm, the values are defined by:

    ```yaml
    DATAINTEGRATION_CMEM_SERVICE_CLIENT_SECRET: {{ .Values.global.cmemClientSecret }}
    DATAINTEGRATION_CMEM_SERVICE_CLIENT: {{ .Values.global.cmemClientId }}
    ```

- In the configuration file of Build, set the properties `workbench.superuser.client` and `workbench.superuser.clientSecret`.
- For cmemc, set `OAUTH_CLIENT_ID` and `OAUTH_CLIENT_SECRET`.

### Groups configuration

Corporate Memory needs the group `elds-admins` for users with all rights.
Select **Groups**, then **Create group**, and create `elds-admins`.

Further groups are optional.
Create them for the access conditions of the deployment, or take them over from the user management of the organization, for example from LDAP.

### Users configuration

1. Select **Users**, then **Add user**.
2. Enter a **Username**.
   To give the user all rights, select **Join Groups** and select `elds-admins`.
3. Select **Create**.
4. On the **Credentials** tab of the user, set a password.
