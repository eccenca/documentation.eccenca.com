---
title: "cmemc: Command Group - auth"
description: "Log in, log out and inspect the authentication of a connection."
icon: material/login-variant
tags:
  - Keycloak
  - Security
  - cmemc
---

# auth Command Group

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

Log in, log out and inspect the authentication of a connection.

This command group is about the credentials cmemc uses to talk to a Corporate Memory deployment. Which method a connection uses is part of its configuration, see the `config` command group.


## auth list

List the logins stored on this machine.

```shell-session title="Usage"
cmemc auth list [OPTIONS]
```




This lists the sessions of all connections you logged in to, not only the one of the current connection. The identifier of a session is a hash of the deployment, the realm, the client and the user, because a readable composite would collide as soon as two realms sit behind one host.

The refresh token of a session is never part of this output.



??? info "Options"
    ```text

    --raw                    Outputs raw JSON.
    --id-only                Lists only session identifiers. This is useful for
                             piping the IDs into other commands.
    --filter <TEXT TEXT>...  Filter sessions by one of the following filter
                             names and a corresponding value: host, user,
                             offline, expired.
    ```

## auth login

Log in to a connection which uses an interactive grant.

```shell-session title="Usage"
cmemc auth login [OPTIONS]
```




This opens the login page of the deployment in a browser and waits until you have logged in. The session is then stored on this machine, so that the next command does not need a browser again.

No other command ever opens a browser by itself: in a pipeline or an overnight batch, a command which waits for a login is worse than one which reports that a login is needed.



??? info "Options"
    ```text

    --device                 Log in on another device instead of in a browser on
                             this machine. This is the way to log in over a
                             remote shell.
    --browser                Log in with a browser on this machine, even when
                             the connection is configured for a device login.
    --no-browser             Do not open a browser, but output the address to
                             open. Use this when the browser of this machine is
                             not the one you want to log in with.
    --timeout INTEGER RANGE  How many seconds to wait for the login to be
                             completed.  [default: 300; 30<=x<=1800]
    ```

## auth logout

End a login session.

```shell-session title="Usage"
cmemc auth logout [OPTIONS] [SESSION_IDS]...
```




Without an argument this ends the session of the current connection. Given session IDs, as the `auth list` command shows them, ``--filter`` or ``--all``, it ends those instead, which is how a session of another connection is ended from here.

A session is revoked at the deployment and removed from this machine. The browser session is not touched, so you stay logged in to the web interface.



??? info "Options"
    ```text

    --all                    End all sessions stored on this machine.
    --filter <TEXT TEXT>...  Filter sessions by one of the following filter
                             names and a corresponding value: host, user,
                             offline, expired.
    ```

## auth status

Show how the current connection authenticates.

```shell-session title="Usage"
cmemc auth status
```




For an interactive connection this shows the stored session, if there is one. For the other authentication methods it shows which one is in use, since they need no login.



## auth token

Fetch and output an access token.

```shell-session title="Usage"
cmemc auth token [OPTIONS]
```




This command can be used to check for correct authentication as well as to use the token with wget / curl or similar standard tools:

```shell-session title="Example"
curl -H "Authorization: Bearer $(cmemc -c my auth token)" $(cmemc -c my config get DP_API_ENDPOINT)/api/custom/slug
```


Please be aware that this command can reveal secrets which you might not want to be present in log files or on the screen.



??? info "Options"
    ```text

    --raw                    Outputs raw JSON. Note that this option will always
                             try to fetch a new JSON token response. In case you
                             are working with OAUTH_GRANT_TYPE=prefetched_token,
                             this may lead to an error.
    --decode                 Decode the access token and outputs the raw JSON.
                             Note that the access token is only decoded and esp.
                             not validated.
    --ttl                    Output information about the lifetime of the access
                             token. In combination with --raw, it outputs the
                             TTL in seconds.
    --include-refresh-token  Include the refresh token in the raw output. The
                             refresh token is a credential which can be used to
                             get new access tokens, so it is left out by
                             default.
    ```
