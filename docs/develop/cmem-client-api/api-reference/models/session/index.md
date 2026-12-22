---
title: "cmem-client: models.session module"
description: "Model of a stored interactive login session of eccenca Corporate Memory."
tags:
  - API
  - Python
  - cmem-client
---

# `cmem_client.models.session` {#cmem_client.models.session}

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

Model of a stored interactive login session of eccenca Corporate Memory.

**Classes:**

- [**StoredSession**](#cmem_client.models.session.StoredSession) – What an interactive login leaves behind for the next invocation.

## `StoredSession` {#cmem_client.models.session.StoredSession}

Bases: <code>[Model](../../models/base/index.md#cmem_client.models.base.Model)</code>

What an interactive login leaves behind for the next invocation.

The access token is deliberately not part of this: it lives five minutes in
a typical realm, so storing it would mean writing a file for a value which
is stale before it is read again.

**Attributes:**

- [**refresh_token**](#cmem_client.models.session.StoredSession.refresh_token) (<code>str</code>) – The credential the next invocation refreshes with.
- [**username**](#cmem_client.models.session.StoredSession.username) (<code>str</code>) – The account which logged in, as the realm reported it in the
``preferred_username`` claim.
- [**offline**](#cmem_client.models.session.StoredSession.offline) (<code>bool</code>) – Whether the refresh token is an offline token. A session bound
token dies with the Keycloak session, an offline token outlives it.
- [**base_uri**](#cmem_client.models.session.StoredSession.base_uri) (<code>str</code>) – Base URI of the deployment this session belongs to.
- [**realm**](#cmem_client.models.session.StoredSession.realm) (<code>str</code>) – The Keycloak realm which issued the token.
- [**client_id**](#cmem_client.models.session.StoredSession.client_id) (<code>str</code>) – The Keycloak client the login ran against.
- [**idle_expires**](#cmem_client.models.session.StoredSession.idle_expires) (<code>datetime | None</code>) – When the refresh token stops being accepted if it is not
used, as the realm reported it at the last exchange. ``None`` when
the realm reported nothing, which is what a realm does for a
session bound token it ties to its own session instead.

### `base_uri` {#cmem_client.models.session.StoredSession.base_uri}

```python
base_uri: str
```

### `client_id` {#cmem_client.models.session.StoredSession.client_id}

```python
client_id: str
```

### `idle_expires` {#cmem_client.models.session.StoredSession.idle_expires}

```python
idle_expires: datetime | None = None
```

### `model_config` {#cmem_client.models.session.StoredSession.model_config}

```python
model_config = ConfigDict(extra='allow', populate_by_name=True)
```

### `offline` {#cmem_client.models.session.StoredSession.offline}

```python
offline: bool
```

### `realm` {#cmem_client.models.session.StoredSession.realm}

```python
realm: str
```

### `refresh_token` {#cmem_client.models.session.StoredSession.refresh_token}

```python
refresh_token: str
```

### `username` {#cmem_client.models.session.StoredSession.username}

```python
username: str
```

