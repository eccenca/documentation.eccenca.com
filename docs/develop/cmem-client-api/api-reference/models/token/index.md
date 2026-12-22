---
title: "cmem-client: models.token module"
description: "Authentication token models for OAuth 2.0 flows."
tags:
  - API
  - Python
  - cmem-client
---

# `cmem_client.models.token` {#cmem_client.models.token}

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

Authentication token models for OAuth 2.0 flows.

This module provides models for handling OAuth 2.0 tokens, particularly
Keycloak tokens used in eccenca Corporate Memory authentication. It includes
automatic JWT parsing and expiration checking functionality.

The KeycloakToken model handles token lifecycle management, including
automatically parsing JWT contents and providing expiration checking
to support token refresh logic in authentication providers.

**Classes:**

- [**KeycloakToken**](#cmem_client.models.token.KeycloakToken) – A Keycloak token

**Functions:**

- [**default_factory_now**](#cmem_client.models.token.default_factory_now) – Get the current UTC datetime

## `KeycloakToken` {#cmem_client.models.token.KeycloakToken}

Bases: <code>[Model](../../models/base/index.md#cmem_client.models.base.Model)</code>

A Keycloak token

**Attributes:**

- [**access_token**](#cmem_client.models.token.KeycloakToken.access_token) (<code>str</code>) – The encoded bearer token, as sent in the ``Authorization``
header.
- [**expires_in**](#cmem_client.models.token.KeycloakToken.expires_in) (<code>int</code>) – Lifetime of the token in seconds, counted from when Keycloak
issued it.
- [**expires**](#cmem_client.models.token.KeycloakToken.expires) (<code>datetime</code>) – When the token expires. Taken from the ``exp`` claim of the decoded
token on creation, so the default is never what a caller sees.
- [**jwt**](#cmem_client.models.token.KeycloakToken.jwt) (<code>dict</code>) – Claims of the decoded token. The signature is not verified here, because
the token comes straight from the token endpoint over TLS.
- [**refresh_token**](#cmem_client.models.token.KeycloakToken.refresh_token) (<code>str | None</code>) – Credential which obtains a new access token, if the grant
provides one. The machine grants do not.
- [**refresh_expires_in**](#cmem_client.models.token.KeycloakToken.refresh_expires_in) (<code>int</code>) – Lifetime of the refresh token in seconds. An offline
token reports the idle timeout of the realm here; a realm which
reports nothing leaves this at zero.
- [**scope**](#cmem_client.models.token.KeycloakToken.scope) (<code>str | None</code>) – The scopes the realm granted, which can be fewer than the ones
which were requested.
- [**token_type**](#cmem_client.models.token.KeycloakToken.token_type) (<code>str | None</code>) – How the access token is used, which is ``Bearer`` here.

**Functions:**

- [**is_expired**](#cmem_client.models.token.KeycloakToken.is_expired) – Check if token is expired
- [**model_post_init**](#cmem_client.models.token.KeycloakToken.model_post_init) – Do the post init

### `access_token` {#cmem_client.models.token.KeycloakToken.access_token}

```python
access_token: str
```

### `expires` {#cmem_client.models.token.KeycloakToken.expires}

```python
expires: datetime = Field(default_factory=default_factory_now)
```

### `expires_in` {#cmem_client.models.token.KeycloakToken.expires_in}

```python
expires_in: int
```

### `is_expired` {#cmem_client.models.token.KeycloakToken.is_expired}

```python
is_expired()
```

Check if token is expired

### `jwt` {#cmem_client.models.token.KeycloakToken.jwt}

```python
jwt: dict = Field(default_factory=dict)
```

### `model_config` {#cmem_client.models.token.KeycloakToken.model_config}

```python
model_config = ConfigDict(extra='allow', populate_by_name=True)
```

### `model_post_init` {#cmem_client.models.token.KeycloakToken.model_post_init}

```python
model_post_init(context)
```

Do the post init

### `refresh_expires_in` {#cmem_client.models.token.KeycloakToken.refresh_expires_in}

```python
refresh_expires_in: int = 0
```

### `refresh_token` {#cmem_client.models.token.KeycloakToken.refresh_token}

```python
refresh_token: str | None = None
```

### `scope` {#cmem_client.models.token.KeycloakToken.scope}

```python
scope: str | None = None
```

### `token_type` {#cmem_client.models.token.KeycloakToken.token_type}

```python
token_type: str | None = None
```

## `default_factory_now` {#cmem_client.models.token.default_factory_now}

```python
default_factory_now()
```

Get the current UTC datetime

