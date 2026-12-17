---
tags:
    - Configuration
    - Security
    - Keycloak
---
# Change passwords and keys

## Introduction

The [Docker orchestration](../../docker-orchestration/index.md) of eccenca Corporate Memory ships a Keycloak with default credentials:

- the Keycloak administrator `admin` with the password `admin`, in the realm `master`
- the Corporate Memory user `admin` with the password `admin`, in the realm `cmem`
- the client secret of the technical account `cmem-service-account`, which is set in `CMEM_SERVICE_ACCOUNT_CLIENT_SECRET` in the configuration file

Change all three after a new installation, especially if the deployment is reachable from the public internet.
The following sections assume that Corporate Memory runs at `https://cmem.example.com`, which makes the Keycloak admin console available at `https://cmem.example.com/auth/admin/`.

## Change the password of the Keycloak administrator

1. Open the Keycloak admin console and sign in as `admin`.
2. In the upper right corner, select `admin`, then **Manage account**.
   The account console opens in a new browser tab.

    ![User menu of the Keycloak admin console](admin-manage-account.png){ class="bordered" width="40%" }

3. Select **Account security**, then **Signing in**.
4. In **Basic authentication**, select **Update** next to **My password**.

    ![Signing in with the Update button for the password](admin-signing-in.png){ class="bordered" width="70%" }

5. Enter the new password in **New Password** and **Confirm password**, and select **Submit**.

    ![Update password form](admin-update-password.png){ class="bordered" width="40%" }

6. Select **Back to Security Admin Console** to return to the admin console, or close the tab.

No configuration file contains this password, so the change needs no restart.

## Change the secret of `cmem-service-account`

Build, cmemc and the Docker orchestration authenticate with the client `cmem-service-account`, so the new secret must be set in the configuration file as well.

1. In the Keycloak admin console, select **Manage realms**, then `cmem`.
2. Select **Clients**, then `cmem-service-account`, then the **Credentials** tab.
3. Next to **Client Secret**, select **Regenerate**, then **Yes**.

    ![Confirmation to regenerate the client secret](service-account-regenerate.png){ class="bordered" width="70%" }

4. Copy the new **Client Secret**.
5. In the configuration file of the Docker orchestration, set it in `CMEM_SERVICE_ACCOUNT_CLIENT_SECRET`:

    ```bash
    CMEM_SERVICE_ACCOUNT_CLIENT_SECRET=YourNewSecret
    ```

    The configuration file is the file named in `CONFIGFILE` when calling the make targets, by default `environments/config.env` in the directory of the Docker orchestration.
    See [Environment files: loading sequence](../../docker-orchestration/index.md#environment-files-loading-sequence).

6. Restart Corporate Memory with the same configuration file, so that Explore, Build and cmemc use the new secret.
   The examples on this page use `environments/prod.env`:

    ```bash
    CONFIGFILE=environments/prod.env make start
    ```

Until the restart, requests of the technical account fail, because Keycloak no longer accepts the old secret.
For deployments outside the Docker orchestration, see [Corporate Memory configuration after setting up clients](../index.md#corporate-memory-configuration-after-setting-up-clients).

## Change the password of a user

1. In the Keycloak admin console, select **Manage realms**, then `cmem`.
2. Select **Users**, then the user, for example `admin`, then the **Credentials** tab.
3. Select **Reset password**.
4. Enter the new password in **Password** and **New password confirmation**.
5. Switch **Temporary** to **Off**.
6. Select **Save**, then **Reset password**.

![Set password dialog with Temporary switched off](user-reset-password.png){ class="bordered" width="70%" }

!!! note

    **Temporary** is **On** by default.
    With a temporary password, the user must choose a new password at the next sign-in, and cmemc cannot sign in with it.

Repeat these steps for every user with a default password.

## Keep the changes

Keycloak stores all of these changes in its PostgreSQL database.
`make clean` and the other targets that remove the volumes reset the database to the initial dump in `conf/postgres/docker-entrypoint-initdb.d/keycloak_db.sql`, which contains the default credentials.
To make the changes part of the initial dump, run the following targets in the directory of the Docker orchestration:

```bash
CONFIGFILE=environments/prod.env make backup-keycloak
BACKUP=latest CONFIGFILE=environments/prod.env make restore-keycloak
```

- `backup-keycloak` writes a dump of the Keycloak database to `data/backups/keycloak/` and links it as `latest.sql`.
- `restore-keycloak` copies the dump selected with `BACKUP` to `conf/postgres/docker-entrypoint-initdb.d/keycloak_db.sql` and recreates the PostgreSQL volume from it.
  It asks for confirmation before it removes the volume.

Keep the changed `keycloak_db.sql` and the configuration file with the new secret together: a fresh start from this dump needs the matching `CMEM_SERVICE_ACCOUNT_CLIENT_SECRET`.
