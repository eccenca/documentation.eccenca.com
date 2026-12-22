---
title: "cmemc: Command Group - config"
description: "List and edit configs as well as get config values."
icon: material/cog-outline
tags:
  - Configuration
  - cmemc
---

# config Command Group

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

```text
List and edit configs as well as get config values.

Configurations are identified by the section identifier in the
config file. Each configuration represent a Corporate Memory deployment
with its specific access method as well as credentials.

How a configuration authenticates is the OAUTH_GRANT_TYPE of its section.
Which one to use depends on who runs the command.

For your own account, log in through the browser of your machine. This
needs no credential in the configuration file, and the `auth login`
command stores the session:


[example.org]
CMEM_BASE_URI=https://cmem.example.org/
OAUTH_GRANT_TYPE=authorization_code
OAUTH_USER=your.name@example.org

On a machine without a browser, a remote shell for example, log in on
another device with `auth login --device`:


[example.org-remote]
CMEM_BASE_URI=https://cmem.example.org/
OAUTH_GRANT_TYPE=device_code
OAUTH_USER=your.name@example.org

For automation, which has nobody to log in, use a service account:


[example.org-automation]
CMEM_BASE_URI=https://cmem.example.org/
OAUTH_GRANT_TYPE=client_credentials
OAUTH_CLIENT_ID=cmem-service-account
OAUTH_CLIENT_SECRET=my-secret-account-pass

A token which was fetched elsewhere can be used as it is, which is what a
pipeline step does when an earlier step obtained it:


[example.org-prefetched]
CMEM_BASE_URI=https://cmem.example.org/
OAUTH_GRANT_TYPE=prefetched_token
OAUTH_ACCESS_TOKEN=my-token

OAUTH_GRANT_TYPE=password, which puts your own password into the
configuration, is deprecated in favour of authorization_code and will be
removed in 27.2.0.

Note that OAUTH_CLIENT_ID defaults to `cmemc` for the grants which log a
person in (`authorization_code`, `device_code` and `password`), since those
need a client which accepts a user login, and to `cmem-service-account` for
`client_credentials`, which authenticates with a secret.

The interactive grants also require OAUTH_USER. It selects the stored
session of the connection and is compared with the account which actually
logs in: a login as somebody else is refused rather than stored under the
configured name.

In addition to that, the following config parameters can be used as well:


SSL_VERIFY=False    - for ignoring certificate issues (not recommended)
DP_API_ENDPOINT=URL - to point to a non-standard Explore backend (DataPlatform) location
DI_API_ENDPOINT=URL - to point to a non-standard Build (DataIntegration) location
OAUTH_TOKEN_URI=URL - to point to an external IdentityProvider location
OAUTH_USER=username - the account; required for authorization_code and device_code
OAUTH_PASSWORD=password - only if OAUTH_GRANT_TYPE=password
OAUTH_ACCESS_TOKEN=token - only if OAUTH_GRANT_TYPE=prefetched_token

In order to get credential information from an external process, you can
use the parameter OAUTH_PASSWORD_PROCESS, OAUTH_CLIENT_SECRET_PROCESS and
OAUTH_ACCESS_TOKEN_PROCESS to set up an external executable.


OAUTH_CLIENT_SECRET_PROCESS=/path/to/getpass.sh
OAUTH_PASSWORD_PROCESS=["getpass.sh", "parameter1", "parameter2"]

The interactive grants use none of these, since they have no credential to
fetch: the login happens in the browser and the session is stored on this
machine.

The credential executable can use the cmemc environment for fetching the
credential (e.g. CMEM_BASE_URI and OAUTH_USER).
If the credential executable is not given with a full path, cmemc
will look into your environment PATH for something which can be executed.
The configured process needs to return the credential on the first line
of stdout. In addition to that, the process needs to exit with exit
code 0 (without failure). There are examples available in the online
manual.

```

## config list

List configured connections.

```shell-session title="Usage"
cmemc config list [OPTIONS]
```




This command lists all configured connections from the currently used config file. Each connection is listed with its name, base URI, and grant type.

The connection identifier can be used with the `--connection` option in order to use a specific Corporate Memory instance.

You can use the `--filter` option to filter connections by regex matching the connection name.

In order to apply commands on more than one instance, you need to use typical unix gear such as xargs or parallel.

```shell-session title="Example"
cmemc config list
```


```shell-session title="Example"
cmemc config list --id-only | xargs -I % sh -c 'cmemc -c % admin status'
```


```shell-session title="Example"
cmemc config list --id-only | parallel --jobs 5 cmemc -c {} admin status
```




??? info "Options"
    ```text

    --filter <TEXT TEXT>...  Filter connections by one of the following filter
                             names and a corresponding value: regex.
    --id-only                Lists only connection names. This is useful for
                             piping the names into other cmemc commands.
    ```

## config edit

Edit the user-scope configuration file.

```shell-session title="Usage"
cmemc config edit
```





## config get

Get the value of a known cmemc configuration key.

```shell-session title="Usage"
$ cmemc config get {cmem_base_uri|ssl_verify|requests_ca_bundle|dp_api_end
             point|di_api_endpoint|marketplace_api_endpoint|keycloak_base_uri|
             keycloak_realm_id|oauth_token_uri|oauth_grant_type|oauth_user|oau
             th_password|oauth_client_id|oauth_client_secret|oauth_access_toke
             n}
```




In order to automate processes such as fetching custom API data from multiple Corporate Memory instances, this command provides a way to get the value of a cmemc configuration key for the selected deployment.

```shell-session title="Example"
curl -H "Authorization: Bearer $(cmemc -c my admin token)" $(cmemc -c my config get DP_API_ENDPOINT)/api/custom/slug
```


The commands return with exit code 1 if the config key is not used in the current configuration.



## config eval

Export all configuration values of a configuration for evaluation.

```shell-session title="Usage"
cmemc config eval [OPTIONS]
```




The output of this command is suitable to be used by a shell's `eval` command. It will output the complete configuration as `export key="value"` statements, which allow for the preparation of a shell environment.

```shell-session title="Example"
eval $(cmemc -c my config eval)
```


!!! warning
    Please be aware that credential details are shown in cleartext with this command. A connection which logs in interactively (`OAUTH_GRANT_TYPE=authorization_code` or `device_code`) has no credential to export, since its session is stored on this machine.




??? info "Options"
    ```text

    --unset     Instead of exporting all configuration keys, this option will
                unset all keys.
    ```
