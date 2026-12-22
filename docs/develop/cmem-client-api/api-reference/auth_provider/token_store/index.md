---
title: "cmem-client: auth_provider.token_store module"
description: "Storage of interactive login sessions for eccenca Corporate Memory."
tags:
  - API
  - Python
  - cmem-client
---

# `cmem_client.auth_provider.token_store` {#cmem_client.auth_provider.token_store}

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

Storage of interactive login sessions for eccenca Corporate Memory.

An interactive login is worth nothing to a command line client unless it
survives the process which performed it. This module keeps the session of a
login, so the next invocation refreshes instead of opening a browser again.

**Classes:**

- [**SessionKey**](#cmem_client.auth_provider.token_store.SessionKey) – The identity a stored session belongs to.
- [**TokenStore**](#cmem_client.auth_provider.token_store.TokenStore) – Sessions of interactive logins, one file per identity.

**Functions:**

- [**default_directory**](#cmem_client.auth_provider.token_store.default_directory) – Return the directory the sessions of an application are kept in.

**Attributes:**

- [**DEFAULT_APP_NAME**](#cmem_client.auth_provider.token_store.DEFAULT_APP_NAME) – Which application the sessions belong to when none says otherwise.
- [**SESSION_ID_LENGTH**](#cmem_client.auth_provider.token_store.SESSION_ID_LENGTH) – Number of hexadecimal characters of a session identifier.

## `DEFAULT_APP_NAME` {#cmem_client.auth_provider.token_store.DEFAULT_APP_NAME}

```python
DEFAULT_APP_NAME = 'cmem-client'
```

Which application the sessions belong to when none says otherwise.

An application using this library passes its own name, so that two of them do
not share one store and a user finds their sessions under the name of the tool
they ran.

## `SESSION_ID_LENGTH` {#cmem_client.auth_provider.token_store.SESSION_ID_LENGTH}

```python
SESSION_ID_LENGTH = 12
```

Number of hexadecimal characters of a session identifier.

## `SessionKey` {#cmem_client.auth_provider.token_store.SessionKey}

```python
SessionKey(base_uri, realm, client_id, username=None)
```

The identity a stored session belongs to.

The username is part of the key because one deployment can be used with
more than one account, and the key has to be known before the browser round
trip reveals who logged in.

**Attributes:**

- [**base_uri**](#cmem_client.auth_provider.token_store.SessionKey.base_uri) (<code>str</code>) – Base URI of the Corporate Memory deployment.
- [**realm**](#cmem_client.auth_provider.token_store.SessionKey.realm) (<code>str</code>) – The Keycloak realm which issues the tokens.
- [**client_id**](#cmem_client.auth_provider.token_store.SessionKey.client_id) (<code>str</code>) – The Keycloak client the login runs against.
- [**username**](#cmem_client.auth_provider.token_store.SessionKey.username) (<code>str | None</code>) – The account, or ``None`` for the default slot of the
deployment, which is what a configuration without a username uses.

### `base_uri` {#cmem_client.auth_provider.token_store.SessionKey.base_uri}

```python
base_uri: str
```

### `client_id` {#cmem_client.auth_provider.token_store.SessionKey.client_id}

```python
client_id: str
```

### `id` {#cmem_client.auth_provider.token_store.SessionKey.id}

```python
id: str
```

Return the short identifier of this key.

The identifier is a hash and not a readable composite: ``user@host``
collides as soon as two realms or two clients sit behind one host, and
a logout which hits the wrong session is a bad way to find that out.

### `realm` {#cmem_client.auth_provider.token_store.SessionKey.realm}

```python
realm: str
```

### `username` {#cmem_client.auth_provider.token_store.SessionKey.username}

```python
username: str | None = None
```

## `TokenStore` {#cmem_client.auth_provider.token_store.TokenStore}

```python
TokenStore(directory=None, app_name=DEFAULT_APP_NAME)
```

Sessions of interactive logins, one file per identity.

One file per identity rather than one file for all of them: parallel runs
against different deployments never write the same file, so they cannot
lose each other's session.

**Functions:**

- [**delete**](#cmem_client.auth_provider.token_store.TokenStore.delete) – Remove the stored session of an identity.
- [**delete_by_id**](#cmem_client.auth_provider.token_store.TokenStore.delete_by_id) – Remove a stored session by its identifier.
- [**load**](#cmem_client.auth_provider.token_store.TokenStore.load) – Return the stored session of an identity.
- [**save**](#cmem_client.auth_provider.token_store.TokenStore.save) – Store a session, replacing whatever was stored for this identity.
- [**sessions**](#cmem_client.auth_provider.token_store.TokenStore.sessions) – Return every stored session, by the identifier of its identity.

**Attributes:**

- [**directory**](#cmem_client.auth_provider.token_store.TokenStore.directory) –

**Parameters:**

- **directory** (<code>Path | None</code>) – Where the sessions are kept. Derived from the
application name when none is given.
- **app_name** (<code>str</code>) – The application whose sessions these are, which names the
directory under the state directory of the user.

### `delete` {#cmem_client.auth_provider.token_store.TokenStore.delete}

```python
delete(key)
```

Remove the stored session of an identity.

**Parameters:**

- **key** (<code>[SessionKey](#cmem_client.auth_provider.token_store.SessionKey)</code>) – The identity to forget.

**Returns:**

- <code>bool</code> – Whether there was something to remove.

### `delete_by_id` {#cmem_client.auth_provider.token_store.TokenStore.delete_by_id}

```python
delete_by_id(identifier)
```

Remove a stored session by its identifier.

The identifier is what an enumeration reports. A session cannot be
addressed by the account it records, because the file is named after
the identity which was configured, and the record names the account the
realm reported, which are not always the same.

**Parameters:**

- **identifier** (<code>str</code>) – The identifier of the session to remove.

**Returns:**

- <code>bool</code> – Whether there was something to remove.

### `directory` {#cmem_client.auth_provider.token_store.TokenStore.directory}

```python
directory = directory if directory is not None else default_directory(app_name)
```

### `load` {#cmem_client.auth_provider.token_store.TokenStore.load}

```python
load(key)
```

Return the stored session of an identity.

**Parameters:**

- **key** (<code>[SessionKey](#cmem_client.auth_provider.token_store.SessionKey)</code>) – The identity to look up.

A file which cannot be read as a session counts as no session, the way
an enumeration skips it. Reporting it instead would block every command
of the connection, including the login which would replace it.

**Returns:**

- <code>[StoredSession](../../models/session/index.md#cmem_client.models.session.StoredSession) | None</code> – The stored session, or ``None`` if this identity never logged in or
- <code>[StoredSession](../../models/session/index.md#cmem_client.models.session.StoredSession) | None</code> – its file cannot be read.

### `save` {#cmem_client.auth_provider.token_store.TokenStore.save}

```python
save(key, session)
```

Store a session, replacing whatever was stored for this identity.

The file is written with owner only permissions and moved into place in
one step, so a reader never sees a half written session and no other
account on the machine reads the refresh token.

**Parameters:**

- **key** (<code>[SessionKey](#cmem_client.auth_provider.token_store.SessionKey)</code>) – The identity the session belongs to.
- **session** (<code>[StoredSession](../../models/session/index.md#cmem_client.models.session.StoredSession)</code>) – The session to store.

### `sessions` {#cmem_client.auth_provider.token_store.TokenStore.sessions}

```python
sessions()
```

Return every stored session, by the identifier of its identity.

A file which cannot be read as a session is skipped rather than
reported: the directory lives on a real machine, and one leftover must
not hide the sessions which do work.

**Returns:**

- <code>dict[str, [StoredSession](../../models/session/index.md#cmem_client.models.session.StoredSession)]</code> – The stored sessions, keyed by session identifier.

## `default_directory` {#cmem_client.auth_provider.token_store.default_directory}

```python
default_directory(app_name=DEFAULT_APP_NAME)
```

Return the directory the sessions of an application are kept in.

The state directory is used and not the cache directory: a cache is
something a system may clean at any time, and a login which disappears
because a cleaner ran is a bad way to learn where it was kept.

**Parameters:**

- **app_name** (<code>str</code>) – The application whose sessions these are.

**Returns:**

- <code>Path</code> – The directory, which may not exist yet.

