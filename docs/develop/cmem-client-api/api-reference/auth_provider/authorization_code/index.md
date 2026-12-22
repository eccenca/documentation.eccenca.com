---
title: "cmem-client: auth_provider.authorization_code module"
description: "Authorization Code flow with PKCE for eccenca Corporate Memory."
tags:
  - API
  - Python
  - cmem-client
---

# `cmem_client.auth_provider.authorization_code` {#cmem_client.auth_provider.authorization_code}

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

Authorization Code flow with PKCE for eccenca Corporate Memory.

This module implements the pieces of the OAuth 2.0 Authorization Code flow with
Proof Key for Code Exchange (PKCE, RFC 7636) which eccenca Corporate Memory needs
for an interactive login.

**Classes:**

- [**AuthorizationCodeFlow**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow) – Authentication with a session an interactive login created.
- [**AuthorizationRequest**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest) – One authorization request, with everything needed to validate its callback.
- [**Authorizer**](#cmem_client.auth_provider.authorization_code.Authorizer) – How a front-end turns a login into a token response.
- [**BrowserAuthorizer**](#cmem_client.auth_provider.authorization_code.BrowserAuthorizer) – A login through the browser of the user, answered on a loopback server.
- [**DeviceAuthorizationRequest**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest) – One device authorization request, as RFC 8628 describes it.
- [**DeviceAuthorizer**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizer) – A login on a second device, as RFC 8628 describes it.
- [**DeviceLogin**](#cmem_client.auth_provider.authorization_code.DeviceLogin) – What the realm answers a device authorization request with.
- [**LoginContext**](#cmem_client.auth_provider.authorization_code.LoginContext) – Everything an authorizer needs to obtain a token response.
- [**LogoutResult**](#cmem_client.auth_provider.authorization_code.LogoutResult) – What a logout did.
- [**LoopbackServer**](#cmem_client.auth_provider.authorization_code.LoopbackServer) – An HTTP server on 127.0.0.1 which receives one authorization callback.
- [**PkcePair**](#cmem_client.auth_provider.authorization_code.PkcePair) – A PKCE code verifier together with the challenge derived from it.
- [**RealmEndpoints**](#cmem_client.auth_provider.authorization_code.RealmEndpoints) – The endpoints of a realm, as its discovery document publishes them.

**Functions:**

- [**exchange_at_token_endpoint**](#cmem_client.auth_provider.authorization_code.exchange_at_token_endpoint) – Post a payload to the token endpoint and return its answer.
- [**failure_page**](#cmem_client.auth_provider.authorization_code.failure_page) – Return the page which reports a login that did not complete.
- [**identity_matches**](#cmem_client.auth_provider.authorization_code.identity_matches) – Tell whether the account which logged in is the one which was asked for.
- [**is_offline_session**](#cmem_client.auth_provider.authorization_code.is_offline_session) – Tell whether a token response created an offline session.
- [**refresh_token_payload**](#cmem_client.auth_provider.authorization_code.refresh_token_payload) – Return the form data which exchanges a refresh token for a new access token.
- [**render_page**](#cmem_client.auth_provider.authorization_code.render_page) – Return a page of the login front-end.
- [**success_page**](#cmem_client.auth_provider.authorization_code.success_page) – Return the page which reports a completed login.
- [**supported_scopes**](#cmem_client.auth_provider.authorization_code.supported_scopes) – Drop the scopes the realm does not publish as supported.
- [**waiting_page**](#cmem_client.auth_provider.authorization_code.waiting_page) – Return the page for an answer which this side could not interpret.

**Attributes:**

- [**CALLBACK_PATH**](#cmem_client.auth_provider.authorization_code.CALLBACK_PATH) – The path of the registered redirect URIs.
- [**DEFAULT_DEVICE_INTERVAL**](#cmem_client.auth_provider.authorization_code.DEFAULT_DEVICE_INTERVAL) – Seconds between two polls when the realm names none, as RFC 8628 suggests.
- [**DEFAULT_LOGIN_TIMEOUT**](#cmem_client.auth_provider.authorization_code.DEFAULT_LOGIN_TIMEOUT) – How many seconds a login may take, which has to cover a second factor and an identity provider.
- [**DEFAULT_SCOPES**](#cmem_client.auth_provider.authorization_code.DEFAULT_SCOPES) (<code>Sequence[str]</code>) – The scopes a login requests, see the fallback when offline_access is unavailable.
- [**FALLBACK_SCOPES**](#cmem_client.auth_provider.authorization_code.FALLBACK_SCOPES) (<code>Sequence[str]</code>) – The scopes a login falls back to when the realm refuses one of the optional ones.
- [**HANDLER_TIMEOUT**](#cmem_client.auth_provider.authorization_code.HANDLER_TIMEOUT) – Seconds a single connection may take. Without it one silent connection blocks the login.
- [**LOOPBACK_PORTS**](#cmem_client.auth_provider.authorization_code.LOOPBACK_PORTS) (<code>Sequence[int]</code>) – The loopback ports registered as redirect URIs of the client, in the order they are tried.
- [**OAUTH_ERROR_STATUS**](#cmem_client.auth_provider.authorization_code.OAUTH_ERROR_STATUS) – Statuses which carry an OAuth error response. RFC 6749 allows 401 for invalid_client.
- [**PAGE_TEMPLATE**](#cmem_client.auth_provider.authorization_code.PAGE_TEMPLATE) – The page the browser is answered with.
- [**SLOW_DOWN_INCREMENT**](#cmem_client.auth_provider.authorization_code.SLOW_DOWN_INCREMENT) – Seconds added to the interval when the realm answers slow_down, as RFC 8628 requires.
- [**STATE_BYTES**](#cmem_client.auth_provider.authorization_code.STATE_BYTES) – Number of random bytes behind the state parameter which ties a callback to its request.
- [**VERIFIER_BYTES**](#cmem_client.auth_provider.authorization_code.VERIFIER_BYTES) – Number of random bytes behind a code verifier, which base64url encode to 43 characters.

## `AuthorizationCodeFlow` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow}

```python
AuthorizationCodeFlow(config, client_id, username=None, store=None, authorizer=None)
```

Bases: <code>[AuthProvider](../../auth_provider/abc/index.md#cmem_client.auth_provider.abc.AuthProvider)</code>

Authentication with a session an interactive login created.

The provider never logs in by itself. It refreshes the session it finds in
the store, and asks the authorizer for a new one only when a front-end
provided one, which a command line client does and a server context does
not.

**Attributes:**

- [**config**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.config) – Corporate Memory configuration containing the endpoint URLs.
- [**client_id**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.client_id) – The public Keycloak client the session belongs to.
- [**username**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.username) – The account to use, or ``None`` for the default slot.
- [**store**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.store) – Where sessions are kept between invocations.

**Functions:**

- [**from_cmempy**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.from_cmempy) – Create an authentication provider from a cmempy environment.
- [**from_context**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.from_context) – Create an authentication provider from a cmem-plugin-base context object.
- [**from_dict**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.from_dict) – Create a provider for an interactive grant from a plain dictionary.
- [**from_env**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.from_env) – Create a provider for an interactive grant from environment variables.
- [**get_access_token**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.get_access_token) – Get the access token for Bearer Authorization header.
- [**login**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.login) – Perform an interactive login and store the session it creates.
- [**logout**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.logout) – Give the stored session back to the realm and forget it locally.
- [**revoke**](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.revoke) – Give a session back to the realm without touching the store.

**Parameters:**

- **config** (<code>[Config](../../config/index.md#cmem_client.config.Config)</code>) – Corporate Memory configuration containing the endpoint URLs.
- **client_id** (<code>str</code>) – The public Keycloak client the session belongs to.
- **username** (<code>str | None</code>) – The account to use, or ``None`` for the default slot of
the deployment.
- **store** (<code>[TokenStore](../../auth_provider/token_store/index.md#cmem_client.auth_provider.token_store.TokenStore) | None</code>) – Where sessions are kept. The default store is used when none
is given.
- **authorizer** (<code>[Authorizer](#cmem_client.auth_provider.authorization_code.Authorizer) | None</code>) – The front-end which performs a login. Without one the
provider refreshes a stored session but can never log in, which
is what a server side context needs.

### `authorizer` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.authorizer}

```python
authorizer = authorizer
```

### `client_id` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.client_id}

```python
client_id = client_id
```

### `config` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.config}

```python
config = config
```

### `endpoints` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.endpoints}

```python
endpoints: RealmEndpoints
```

Return the endpoints of the realm, read from it on first use.

A configured token endpoint replaces the discovered one, because the
machine grants post to the configured one and a connection which points
at an external identity provider has to reach the same endpoint here.

### `from_cmempy` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.from_cmempy}

```python
from_cmempy(config)
```

Create an authentication provider from a cmempy environment.

### `from_context` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.from_context}

```python
from_context(context)
```

Create an authentication provider from a cmem-plugin-base context object.

Wraps the token callable exposed by the context's ``UserContext`` in a
``ProvidedToken`` provider.

**Parameters:**

- **context** (<code>object</code>) – An ``ExecutionContext`` or ``PluginContext`` instance from
``cmem-plugin-base``. Must expose a ``user`` attribute
(``UserContext``) with a ``token()`` method that returns a
valid bearer token.

**Returns:**

- <code>[AuthProvider](../../auth_provider/abc/index.md#cmem_client.auth_provider.abc.AuthProvider)</code> – A ``ProvidedToken`` authentication provider backed by the
- <code>[AuthProvider](../../auth_provider/abc/index.md#cmem_client.auth_provider.abc.AuthProvider)</code> – context's ``UserContext.token()`` method.

### `from_dict` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.from_dict}

```python
from_dict(config, d)
```

Create a provider for an interactive grant from a plain dictionary.

**Parameters:**

- **config** (<code>[Config](../../config/index.md#cmem_client.config.Config)</code>) – Corporate Memory configuration containing the endpoint URLs.
- **d** (<code>dict[str, str]</code>) – Dictionary of configuration values. ``OAUTH_CLIENT_ID`` is
required, ``OAUTH_USER`` is optional.

**Returns:**

- <code>[AuthorizationCodeFlow](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow)</code> – A provider for the session of the configured identity.

**Raises:**

- <code>[ClientEnvConfigError](../../exceptions/index.md#cmem_client.exceptions.ClientEnvConfigError)</code> – If ``OAUTH_CLIENT_ID`` is missing.

### `from_env` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.from_env}

```python
from_env(config)
```

Create a provider for an interactive grant from environment variables.

No authorizer is attached: a login needs a front-end, and this factory
is also used where none exists. The provider therefore refreshes a
stored session and reports that a login is needed when there is none.

**Parameters:**

- **config** (<code>[Config](../../config/index.md#cmem_client.config.Config)</code>) – Corporate Memory configuration containing the endpoint URLs.

**Returns:**

- <code>[AuthorizationCodeFlow](#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow)</code> – A provider for the session of the configured identity.

**Raises:**

- <code>[ClientEnvConfigError](../../exceptions/index.md#cmem_client.exceptions.ClientEnvConfigError)</code> – If OAUTH_CLIENT_ID is not set. The machine
grants default to a confidential client, which an interactive
login cannot use, and one variable with two defaults would be
worse than naming the client.

<details class="environment-variables" open markdown="1">
<summary>Environment Variables</summary>

OAUTH_CLIENT_ID (required): The public client to log in with, for
    example ``cmemc``.
OAUTH_USER (optional): The account to use. Without it the session
    of the deployment is used, whoever logged it in.

</details>

### `get_access_token` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.get_access_token}

```python
get_access_token()
```

Get the access token for Bearer Authorization header.

Also sets the preferred username for the authentication provider via the extracted token.

**Returns:**

- <code>str</code> – A valid access token string.

**Raises:**

- <code>ValueError</code> – If the provider returned no access token.

<details class="note" open markdown="1">
<summary>Note</summary>

Implementations should handle token refresh logic internally when
tokens expire, ensuring this method always returns a valid token.

</details>

### `httpx` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.httpx}

```python
httpx: httpx.Client
```

Return the HTTP client, created on first use.

### `key` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.key}

```python
key: SessionKey
```

Return the key of the session this provider uses.

### `logger` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.logger}

```python
logger = logging.getLogger(__name__)
```

### `login` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.login}

```python
login()
```

Perform an interactive login and store the session it creates.

**Returns:**

- <code>[StoredSession](../../models/session/index.md#cmem_client.models.session.StoredSession)</code> – The stored session, naming the account the realm reported.

**Raises:**

- <code>[AuthorizationFlowError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationFlowError)</code> – If this provider has no authorizer, which
is the case wherever no interactive front-end exists.

### `logout` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.logout}

```python
logout()
```

Give the stored session back to the realm and forget it locally.

The refresh token is revoked, which ends this session only. The session
of the browser is deliberately left alone: a command line logout which
signs the user out of the web interface as a side effect would be a
surprise.

The local session is removed even when the revocation fails, because
the moment a logout matters most is often the moment the deployment
cannot be reached. What happened is reported rather than assumed.

**Returns:**

- <code>[LogoutResult](#cmem_client.auth_provider.authorization_code.LogoutResult)</code> – Whether there was a session, and whether the realm took it back.

### `preferred_username` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.preferred_username}

```python
preferred_username: str
```

The preferred username for the authentication provider.

### `revoke` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.revoke}

```python
revoke(session)
```

Give a session back to the realm without touching the store.

This is for a front-end which ends a session it addressed by its
identifier, where the store entry is removed by the identifier as well.

**Parameters:**

- **session** (<code>[StoredSession](../../models/session/index.md#cmem_client.models.session.StoredSession)</code>) – The session to revoke.

**Returns:**

- <code>bool</code> – Whether the realm confirmed the revocation.

### `scopes` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.scopes}

```python
scopes = list(DEFAULT_SCOPES)
```

The scopes the next login requests, narrowed when the realm refuses one.

### `store` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.store}

```python
store = store if store is not None else TokenStore(app_name=config.app_name)
```

### `token` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.token}

```python
token: KeycloakToken | None
```

Return the token of the current session, if one was obtained yet.

The provider is lazy, so this is ``None`` until a command needed a
token or a login created one. The other providers hold their token in
the same attribute, so a caller can read it without knowing which grant
it is talking to.

### `username` {#cmem_client.auth_provider.authorization_code.AuthorizationCodeFlow.username}

```python
username = username
```

## `AuthorizationRequest` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest}

```python
AuthorizationRequest(authorization_endpoint, client_id, redirect_uri, scopes, state, pkce, login_hint=None)
```

One authorization request, with everything needed to validate its callback.

**Attributes:**

- [**authorization_endpoint**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.authorization_endpoint) (<code>str</code>) – The authorization endpoint of the realm, taken
from the discovery document.
- [**client_id**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.client_id) (<code>str</code>) – The public client the login runs against.
- [**redirect_uri**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.redirect_uri) (<code>str</code>) – The loopback URI the browser is sent back to.
- [**scopes**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.scopes) (<code>list[str]</code>) – The scopes to request.
- [**state**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.state) (<code>str</code>) – The random value which ties the callback to this request.
- [**pkce**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.pkce) (<code>[PkcePair](#cmem_client.auth_provider.authorization_code.PkcePair)</code>) – The verifier and challenge of this request.
- [**login_hint**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.login_hint) (<code>str | None</code>) – The username to prefill the login form with, if known.

**Functions:**

- [**code_from_callback**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.code_from_callback) – Return the authorization code of a callback which answers this request.
- [**create**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.create) – Create a request with a fresh state and a fresh PKCE pair.
- [**token_request_payload**](#cmem_client.auth_provider.authorization_code.AuthorizationRequest.token_request_payload) – Return the form data which exchanges an authorization code for tokens.

### `authorization_endpoint` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.authorization_endpoint}

```python
authorization_endpoint: str
```

### `client_id` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.client_id}

```python
client_id: str
```

### `code_from_callback` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.code_from_callback}

```python
code_from_callback(query)
```

Return the authorization code of a callback which answers this request.

The state is compared before anything else is read, so a callback which
belongs to another request, or to no request at all, never reaches the
token endpoint.

**Parameters:**

- **query** (<code>str</code>) – The query string of the loopback callback.

**Returns:**

- <code>str</code> – The authorization code to exchange.

**Raises:**

- <code>[AuthorizationStateMismatchError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationStateMismatchError)</code> – If the callback carries no state or
a state other than the one of this request.
- <code>[AuthorizationFlowError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationFlowError)</code> – If the realm answered with an error instead
of a code, or with neither.

### `create` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.create}

```python
create(authorization_endpoint, client_id, redirect_uri, scopes, login_hint=None)
```

Create a request with a fresh state and a fresh PKCE pair.

**Parameters:**

- **authorization_endpoint** (<code>str</code>) – The authorization endpoint of the realm.
- **client_id** (<code>str</code>) – The public client the login runs against.
- **redirect_uri** (<code>str</code>) – The loopback URI the browser is sent back to.
- **scopes** (<code>list[str]</code>) – The scopes to request.
- **login_hint** (<code>str | None</code>) – The username to prefill the login form with.

**Returns:**

- <code>[AuthorizationRequest](#cmem_client.auth_provider.authorization_code.AuthorizationRequest)</code> – A request which has not been sent yet.

### `login_hint` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.login_hint}

```python
login_hint: str | None = None
```

### `pkce` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.pkce}

```python
pkce: PkcePair
```

### `redirect_uri` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.redirect_uri}

```python
redirect_uri: str
```

### `scopes` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.scopes}

```python
scopes: list[str]
```

### `state` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.state}

```python
state: str
```

### `token_request_payload` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.token_request_payload}

```python
token_request_payload(code)
```

Return the form data which exchanges an authorization code for tokens.

The redirect URI is sent again although the browser is long gone: the
realm compares it with the one of the authorization request.

**Parameters:**

- **code** (<code>str</code>) – The authorization code of the validated callback.

**Returns:**

- <code>dict[str, str]</code> – The form data to post to the token endpoint.

### `url` {#cmem_client.auth_provider.authorization_code.AuthorizationRequest.url}

```python
url: str
```

Return the URL to open in the browser.

``prompt=login`` is always sent: without it Keycloak answers from an
existing browser session, which would log the wrong user in whenever a
different account is still signed in.

## `Authorizer` {#cmem_client.auth_provider.authorization_code.Authorizer}

Bases: <code>Protocol</code>

How a front-end turns a login into a token response.

The browser authorizer and the device authorizer differ only here. What
happens afterwards - storing, refreshing, expiry - is the same for both.

**Functions:**

- [**authorize**](#cmem_client.auth_provider.authorization_code.Authorizer.authorize) – Obtain a token response from the realm.

### `authorize` {#cmem_client.auth_provider.authorization_code.Authorizer.authorize}

```python
authorize(context)
```

Obtain a token response from the realm.

**Parameters:**

- **context** (<code>[LoginContext](#cmem_client.auth_provider.authorization_code.LoginContext)</code>) – Where to log in and what to ask for.

**Returns:**

- <code>dict</code> – The parsed answer of the token endpoint.

## `BrowserAuthorizer` {#cmem_client.auth_provider.authorization_code.BrowserAuthorizer}

```python
BrowserAuthorizer(open_browser=webbrowser.open, timeout=DEFAULT_LOGIN_TIMEOUT, ports=LOOPBACK_PORTS)
```

A login through the browser of the user, answered on a loopback server.

**Attributes:**

- [**open_browser**](#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.open_browser) – What shows the authorization URL to the user. It returns
whether the URL was opened, and is replaced wherever a front-end
wants to print the URL instead of opening it.
- [**timeout**](#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.timeout) – How many seconds to wait for the answer of the browser.
- [**ports**](#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.ports) – The loopback ports to try, which have to be registered redirect
URIs of the client.

**Functions:**

- [**authorize**](#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.authorize) – Log in through the browser and exchange the authorization code.

### `authorize` {#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.authorize}

```python
authorize(context)
```

Log in through the browser and exchange the authorization code.

**Parameters:**

- **context** (<code>[LoginContext](#cmem_client.auth_provider.authorization_code.LoginContext)</code>) – Where to log in and what to ask for.

**Returns:**

- <code>dict</code> – The parsed token response of the completed login.

**Raises:**

- <code>[AuthorizationFlowError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationFlowError)</code> – If no browser opens, if the login times out
or if the realm refuses the code.
- <code>[AuthorizationStateMismatchError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationStateMismatchError)</code> – If the answer does not belong to
this login request.

### `logger` {#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.logger}

```python
logger = logging.getLogger(__name__)
```

### `open_browser` {#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.open_browser}

```python
open_browser = open_browser
```

### `ports` {#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.ports}

```python
ports = ports
```

### `timeout` {#cmem_client.auth_provider.authorization_code.BrowserAuthorizer.timeout}

```python
timeout = timeout
```

## `CALLBACK_PATH` {#cmem_client.auth_provider.authorization_code.CALLBACK_PATH}

```python
CALLBACK_PATH = '/callback'
```

The path of the registered redirect URIs.

## `DEFAULT_DEVICE_INTERVAL` {#cmem_client.auth_provider.authorization_code.DEFAULT_DEVICE_INTERVAL}

```python
DEFAULT_DEVICE_INTERVAL = 5
```

Seconds between two polls when the realm names none, as RFC 8628 suggests.

## `DEFAULT_LOGIN_TIMEOUT` {#cmem_client.auth_provider.authorization_code.DEFAULT_LOGIN_TIMEOUT}

```python
DEFAULT_LOGIN_TIMEOUT = 300
```

How many seconds a login may take, which has to cover a second factor and an identity provider.

## `DEFAULT_SCOPES` {#cmem_client.auth_provider.authorization_code.DEFAULT_SCOPES}

```python
DEFAULT_SCOPES: Sequence[str] = ('openid', 'offline_access')
```

The scopes a login requests, see the fallback when offline_access is unavailable.

## `DeviceAuthorizationRequest` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest}

```python
DeviceAuthorizationRequest(device_endpoint, client_id, scopes, pkce)
```

One device authorization request, as RFC 8628 describes it.

**Attributes:**

- [**device_endpoint**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.device_endpoint) (<code>str</code>) – The device authorization endpoint of the realm.
- [**client_id**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.client_id) (<code>str</code>) – The public client the login runs against.
- [**scopes**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.scopes) (<code>list[str]</code>) – The scopes to request.
- [**pkce**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.pkce) (<code>[PkcePair](#cmem_client.auth_provider.authorization_code.PkcePair)</code>) – The verifier and challenge of this request.

**Functions:**

- [**create**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.create) – Create a request with a fresh PKCE pair.
- [**token_request_payload**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.token_request_payload) – Return the form data of one poll for the token.

### `client_id` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.client_id}

```python
client_id: str
```

### `create` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.create}

```python
create(device_endpoint, client_id, scopes)
```

Create a request with a fresh PKCE pair.

**Parameters:**

- **device_endpoint** (<code>str</code>) – The device authorization endpoint of the realm.
- **client_id** (<code>str</code>) – The public client the login runs against.
- **scopes** (<code>list[str]</code>) – The scopes to request.

**Returns:**

- <code>[DeviceAuthorizationRequest](#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest)</code> – A request which has not been sent yet.

### `device_endpoint` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.device_endpoint}

```python
device_endpoint: str
```

### `payload` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.payload}

```python
payload: dict[str, str]
```

Return the form data which starts the device flow.

A code challenge is sent although RFC 8628 does not ask for one:
Keycloak applies the PKCE requirement of a client to its device
endpoint as well, and refuses a request without it.

### `pkce` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.pkce}

```python
pkce: PkcePair
```

### `scopes` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.scopes}

```python
scopes: list[str]
```

### `token_request_payload` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizationRequest.token_request_payload}

```python
token_request_payload(device_code)
```

Return the form data of one poll for the token.

**Parameters:**

- **device_code** (<code>str</code>) – The device code the realm answered the request with.

**Returns:**

- <code>dict[str, str]</code> – The form data to post to the token endpoint.

## `DeviceAuthorizer` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizer}

```python
DeviceAuthorizer(present, timeout=DEFAULT_LOGIN_TIMEOUT, sleep=time.sleep)
```

A login on a second device, as RFC 8628 describes it.

This is the flow for a machine without a browser, a remote shell for
example: the user approves the login somewhere else and this side polls
until that happened.

**Attributes:**

- [**present**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.present) – What shows the verification URI and the user code to the user.
- [**timeout**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.timeout) – How many seconds to wait for the approval, capped by what the
realm allows.
- [**sleep**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.sleep) – What waits between two polls.

**Functions:**

- [**authorize**](#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.authorize) – Start a device login and wait until it is approved.

### `authorize` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.authorize}

```python
authorize(context)
```

Start a device login and wait until it is approved.

**Parameters:**

- **context** (<code>[LoginContext](#cmem_client.auth_provider.authorization_code.LoginContext)</code>) – Where to log in and what to ask for.

**Returns:**

- <code>dict</code> – The parsed token response of the approved login.

**Raises:**

- <code>[AuthorizationFlowError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationFlowError)</code> – If the realm refuses the request, if the
user denies the login, or if nobody approves it in time.

### `logger` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.logger}

```python
logger = logging.getLogger(__name__)
```

### `present` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.present}

```python
present = present
```

### `sleep` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.sleep}

```python
sleep = sleep
```

### `timeout` {#cmem_client.auth_provider.authorization_code.DeviceAuthorizer.timeout}

```python
timeout = timeout
```

## `DeviceLogin` {#cmem_client.auth_provider.authorization_code.DeviceLogin}

```python
DeviceLogin(device_code, user_code, verification_uri, verification_uri_complete, interval, expires_in)
```

What the realm answers a device authorization request with.

**Attributes:**

- [**device_code**](#cmem_client.auth_provider.authorization_code.DeviceLogin.device_code) (<code>str</code>) – The code this client polls the token endpoint with.
- [**user_code**](#cmem_client.auth_provider.authorization_code.DeviceLogin.user_code) (<code>str</code>) – The code the user types at the verification URI.
- [**verification_uri**](#cmem_client.auth_provider.authorization_code.DeviceLogin.verification_uri) (<code>str</code>) – Where the user approves the login.
- [**verification_uri_complete**](#cmem_client.auth_provider.authorization_code.DeviceLogin.verification_uri_complete) (<code>str</code>) – The same address with the user code in it,
so the user does not have to type the code.
- [**interval**](#cmem_client.auth_provider.authorization_code.DeviceLogin.interval) (<code>int</code>) – How many seconds the realm wants between two polls.
- [**expires_in**](#cmem_client.auth_provider.authorization_code.DeviceLogin.expires_in) (<code>int</code>) – How many seconds the user has to approve the login.

### `device_code` {#cmem_client.auth_provider.authorization_code.DeviceLogin.device_code}

```python
device_code: str
```

### `expires_in` {#cmem_client.auth_provider.authorization_code.DeviceLogin.expires_in}

```python
expires_in: int
```

### `interval` {#cmem_client.auth_provider.authorization_code.DeviceLogin.interval}

```python
interval: int
```

### `user_code` {#cmem_client.auth_provider.authorization_code.DeviceLogin.user_code}

```python
user_code: str
```

### `verification_uri` {#cmem_client.auth_provider.authorization_code.DeviceLogin.verification_uri}

```python
verification_uri: str
```

### `verification_uri_complete` {#cmem_client.auth_provider.authorization_code.DeviceLogin.verification_uri_complete}

```python
verification_uri_complete: str
```

## `FALLBACK_SCOPES` {#cmem_client.auth_provider.authorization_code.FALLBACK_SCOPES}

```python
FALLBACK_SCOPES: Sequence[str] = ('openid',)
```

The scopes a login falls back to when the realm refuses one of the optional ones.

## `HANDLER_TIMEOUT` {#cmem_client.auth_provider.authorization_code.HANDLER_TIMEOUT}

```python
HANDLER_TIMEOUT = 10
```

Seconds a single connection may take. Without it one silent connection blocks the login.

## `LOOPBACK_PORTS` {#cmem_client.auth_provider.authorization_code.LOOPBACK_PORTS}

```python
LOOPBACK_PORTS: Sequence[int] = (26362, 26363, 26364, 26365, 26366)
```

The loopback ports registered as redirect URIs of the client, in the order they are tried.

## `LoginContext` {#cmem_client.auth_provider.authorization_code.LoginContext}

```python
LoginContext(endpoints, client_id, scopes, httpx, login_hint, accept=None)
```

Everything an authorizer needs to obtain a token response.

**Attributes:**

- [**endpoints**](#cmem_client.auth_provider.authorization_code.LoginContext.endpoints) (<code>[RealmEndpoints](#cmem_client.auth_provider.authorization_code.RealmEndpoints)</code>) – The endpoints of the realm.
- [**client_id**](#cmem_client.auth_provider.authorization_code.LoginContext.client_id) (<code>str</code>) – The public client to log in with.
- [**scopes**](#cmem_client.auth_provider.authorization_code.LoginContext.scopes) (<code>list[str]</code>) – The scopes to request.
- [**httpx**](#cmem_client.auth_provider.authorization_code.LoginContext.httpx) (<code>Client</code>) – The HTTP client to use.
- [**login_hint**](#cmem_client.auth_provider.authorization_code.LoginContext.login_hint) (<code>str | None</code>) – The account to prefill the login with, if one is configured.
- [**accept**](#cmem_client.auth_provider.authorization_code.LoginContext.accept) (<code>Callable[[dict], None] | None</code>) – What decides whether a token response is the login which was
asked for, raising if it is not. An authorizer which answers the
user itself calls it before it reports success.

### `accept` {#cmem_client.auth_provider.authorization_code.LoginContext.accept}

```python
accept: Callable[[dict], None] | None = None
```

### `client_id` {#cmem_client.auth_provider.authorization_code.LoginContext.client_id}

```python
client_id: str
```

### `endpoints` {#cmem_client.auth_provider.authorization_code.LoginContext.endpoints}

```python
endpoints: RealmEndpoints
```

### `httpx` {#cmem_client.auth_provider.authorization_code.LoginContext.httpx}

```python
httpx: httpx.Client
```

### `login_hint` {#cmem_client.auth_provider.authorization_code.LoginContext.login_hint}

```python
login_hint: str | None
```

### `scopes` {#cmem_client.auth_provider.authorization_code.LoginContext.scopes}

```python
scopes: list[str]
```

## `LogoutResult` {#cmem_client.auth_provider.authorization_code.LogoutResult}

```python
LogoutResult(found, revoked)
```

What a logout did.

**Attributes:**

- [**found**](#cmem_client.auth_provider.authorization_code.LogoutResult.found) (<code>bool</code>) – Whether there was a stored session to end.
- [**revoked**](#cmem_client.auth_provider.authorization_code.LogoutResult.revoked) (<code>bool</code>) – Whether the realm confirmed that it took the session back. A
session is removed locally either way.

### `found` {#cmem_client.auth_provider.authorization_code.LogoutResult.found}

```python
found: bool
```

### `revoked` {#cmem_client.auth_provider.authorization_code.LogoutResult.revoked}

```python
revoked: bool
```

## `LoopbackServer` {#cmem_client.auth_provider.authorization_code.LoopbackServer}

```python
LoopbackServer(server)
```

An HTTP server on 127.0.0.1 which receives one authorization callback.

The server binds the first free port of ``LOOPBACK_PORTS``. The block exists
because Keycloak cannot register a port wildcard, so every port a login may
use has to be a registered redirect URI of the client, and a single port
would turn any process holding it into a failed login.

**Functions:**

- [**bind**](#cmem_client.auth_provider.authorization_code.LoopbackServer.bind) – Bind the first free port of the block.
- [**close**](#cmem_client.auth_provider.authorization_code.LoopbackServer.close) – Stop listening and release the port.
- [**wait_for_callback**](#cmem_client.auth_provider.authorization_code.LoopbackServer.wait_for_callback) – Serve until the browser delivers the callback of this login.

**Attributes:**

- [**port**](#cmem_client.auth_provider.authorization_code.LoopbackServer.port) (<code>int</code>) – Return the port this server listens on.
- [**redirect_uri**](#cmem_client.auth_provider.authorization_code.LoopbackServer.redirect_uri) (<code>str</code>) – Return the redirect URI which has to be registered for this client.
- [**used_scope_fallback**](#cmem_client.auth_provider.authorization_code.LoopbackServer.used_scope_fallback) (<code>bool</code>) – Tell whether the browser was sent into a second attempt without the optional scopes.

### `bind` {#cmem_client.auth_provider.authorization_code.LoopbackServer.bind}

```python
bind(ports=LOOPBACK_PORTS)
```

Bind the first free port of the block.

**Parameters:**

- **ports** (<code>Sequence[int]</code>) – The ports to try, in order.

**Returns:**

- <code>[LoopbackServer](#cmem_client.auth_provider.authorization_code.LoopbackServer)</code> – A server listening on the first port which was free.

**Raises:**

- <code>[AuthorizationFlowError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationFlowError)</code> – If every port of the block is in use.

### `close` {#cmem_client.auth_provider.authorization_code.LoopbackServer.close}

```python
close()
```

Stop listening and release the port.

### `port` {#cmem_client.auth_provider.authorization_code.LoopbackServer.port}

```python
port: int
```

Return the port this server listens on.

### `redirect_uri` {#cmem_client.auth_provider.authorization_code.LoopbackServer.redirect_uri}

```python
redirect_uri: str
```

Return the redirect URI which has to be registered for this client.

### `used_scope_fallback` {#cmem_client.auth_provider.authorization_code.LoopbackServer.used_scope_fallback}

```python
used_scope_fallback: bool
```

Tell whether the browser was sent into a second attempt without the optional scopes.

### `wait_for_callback` {#cmem_client.auth_provider.authorization_code.LoopbackServer.wait_for_callback}

```python
wait_for_callback(timeout, state, scope_fallback=None, on_result=None)
```

Serve until the browser delivers the callback of this login.

Requests other than the callback are answered and discarded, so the
favicon every browser asks for after the redirect cannot end the login
before its answer arrives.

A callback which reports a refused scope is answered with a redirect to
``scope_fallback_url`` instead of a page, so the browser walks into the
second attempt by itself and the user sees one window.

**Parameters:**

- **timeout** (<code>int</code>) – How many seconds to wait for the callback in total.
- **state** (<code>str</code>) – The state of the request being answered. A request which
carries another one is answered with 404 and ignored.
- **scope_fallback** (<code>tuple[str, str] | None</code>) – The address of a second authorization request and
its state, used when the realm refuses a scope. Without it such
a callback is handed over unchanged and becomes an error.
- **on_result** (<code>Callable[[str], str] | None</code>) – What completes the login and returns the page to answer
the browser with. Its failure is shown in the browser and
raised here afterwards.

**Returns:**

- <code>str</code> – The query string of the callback which carried the result.

**Raises:**

- <code>[AuthorizationFlowError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationFlowError)</code> – If no callback arrives within the timeout.

## `OAUTH_ERROR_STATUS` {#cmem_client.auth_provider.authorization_code.OAUTH_ERROR_STATUS}

```python
OAUTH_ERROR_STATUS = (httpx.codes.BAD_REQUEST, httpx.codes.UNAUTHORIZED, httpx.codes.FORBIDDEN)
```

Statuses which carry an OAuth error response. RFC 6749 allows 401 for invalid_client.

## `PAGE_TEMPLATE` {#cmem_client.auth_provider.authorization_code.PAGE_TEMPLATE}

```python
PAGE_TEMPLATE = '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>eccenca Corporate Memory</title>\n<style>\n*{{box-sizing:border-box}}\nbody{{margin:0;min-height:100vh;display:flex;flex-direction:column;background:#e9e9e9;\ncolor:#1f1f1f;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:16px}}\nheader{{display:flex;align-items:center;gap:.8rem;padding:.7rem 1.1rem;background:#dcdcdc}}\nheader span{{font-weight:700}}\nmain{{flex:1;display:flex;align-items:center;justify-content:center;padding:2rem 1rem}}\n.card{{width:100%;max-width:34rem;background:#fff;border:1px solid #cfcfcf}}\n.card h1{{margin:0;padding:1rem 1.3rem;font-size:1.4rem;font-weight:400;\nborder-bottom:1px solid #cfcfcf}}\n.card p{{margin:0;padding:1.2rem 1.3rem;line-height:1.55;color:#3c3c3c}}\n.card p+p{{padding-top:0}}\ndl{{margin:0;padding:1.2rem 1.3rem;display:grid;grid-template-columns:auto 1fr;\ngap:.45rem 1.2rem;line-height:1.5}}\ndt{{color:#6a6a6a}}\ndd{{margin:0}}\ncode{{background:#f1f1f1;border:1px solid #d9d9d9;padding:.05rem .35rem;font-size:.95em}}\n</style>\n</head>\n<body>\n<header>\n<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true" focusable="false">\n<g stroke="#ef8200" stroke-width="2"><line x1="13" y1="17" x2="27" y2="8"/>\n<line x1="13" y1="17" x2="26" y2="25"/></g>\n<circle cx="13" cy="17" r="9" fill="#ef8200"/><circle cx="27" cy="8" r="4" fill="#ef8200"/>\n<circle cx="26" cy="25" r="3" fill="#ef8200"/>\n</svg>\n<span>eccenca Corporate Memory</span>\n</header>\n<main>\n<div class="card">\n<h1>{title}</h1>\n{body}\n</div>\n</main>\n</body>\n</html>\n'
```

The page the browser is answered with.

It carries its own styling and no external asset, because a loopback server
has nothing else to hand out and a page which fetches from somewhere else
would fail exactly where the deployment is unreachable.

## `PkcePair` {#cmem_client.auth_provider.authorization_code.PkcePair}

```python
PkcePair(verifier, challenge, method='S256')
```

A PKCE code verifier together with the challenge derived from it.

**Attributes:**

- [**verifier**](#cmem_client.auth_provider.authorization_code.PkcePair.verifier) (<code>str</code>) – The high entropy secret which is kept locally and sent to the
token endpoint when the authorization code is exchanged.
- [**challenge**](#cmem_client.auth_provider.authorization_code.PkcePair.challenge) (<code>str</code>) – The value derived from the verifier which is sent to the
authorization endpoint.
- [**method**](#cmem_client.auth_provider.authorization_code.PkcePair.method) (<code>str</code>) – The transformation between the two. Always ``S256``, because
``plain`` sends the verifier unprotected.

**Functions:**

- [**create**](#cmem_client.auth_provider.authorization_code.PkcePair.create) – Create a new pair from a freshly generated code verifier.

### `challenge` {#cmem_client.auth_provider.authorization_code.PkcePair.challenge}

```python
challenge: str
```

### `create` {#cmem_client.auth_provider.authorization_code.PkcePair.create}

```python
create()
```

Create a new pair from a freshly generated code verifier.

### `method` {#cmem_client.auth_provider.authorization_code.PkcePair.method}

```python
method: str = 'S256'
```

### `verifier` {#cmem_client.auth_provider.authorization_code.PkcePair.verifier}

```python
verifier: str
```

## `RealmEndpoints` {#cmem_client.auth_provider.authorization_code.RealmEndpoints}

```python
RealmEndpoints(authorization_endpoint, token_endpoint, device_authorization_endpoint, revocation_endpoint, scopes_supported)
```

The endpoints of a realm, as its discovery document publishes them.

**Attributes:**

- [**authorization_endpoint**](#cmem_client.auth_provider.authorization_code.RealmEndpoints.authorization_endpoint) (<code>str</code>) – Where the browser is sent to log in.
- [**token_endpoint**](#cmem_client.auth_provider.authorization_code.RealmEndpoints.token_endpoint) (<code>str</code>) – Where codes and refresh tokens are exchanged.
- [**device_authorization_endpoint**](#cmem_client.auth_provider.authorization_code.RealmEndpoints.device_authorization_endpoint) (<code>str | None</code>) – Where a device flow starts.
- [**revocation_endpoint**](#cmem_client.auth_provider.authorization_code.RealmEndpoints.revocation_endpoint) (<code>str | None</code>) – Where a token is given back on logout.
- [**scopes_supported**](#cmem_client.auth_provider.authorization_code.RealmEndpoints.scopes_supported) (<code>list[str]</code>) – The scopes the realm admits to supporting.

**Functions:**

- [**discover**](#cmem_client.auth_provider.authorization_code.RealmEndpoints.discover) – Read the discovery document of the configured realm.
- [**from_document**](#cmem_client.auth_provider.authorization_code.RealmEndpoints.from_document) – Read the endpoints out of a discovery document.

### `authorization_endpoint` {#cmem_client.auth_provider.authorization_code.RealmEndpoints.authorization_endpoint}

```python
authorization_endpoint: str
```

### `device_authorization_endpoint` {#cmem_client.auth_provider.authorization_code.RealmEndpoints.device_authorization_endpoint}

```python
device_authorization_endpoint: str | None
```

### `discover` {#cmem_client.auth_provider.authorization_code.RealmEndpoints.discover}

```python
discover(config, httpx_client=None)
```

Read the discovery document of the configured realm.

The endpoints are read rather than assembled, because a deployment may
put Keycloak somewhere else than the paths of a default installation.

**Parameters:**

- **config** (<code>[Config](../../config/index.md#cmem_client.config.Config)</code>) – Corporate Memory configuration naming the Keycloak base URI
and the realm.
- **httpx_client** (<code>Client | None</code>) – The HTTP client to use. A new one is created when
none is given.

**Returns:**

- <code>[RealmEndpoints](#cmem_client.auth_provider.authorization_code.RealmEndpoints)</code> – The endpoints of the realm.

**Raises:**

- <code>HTTPError</code> – If the discovery document cannot be read.

### `from_document` {#cmem_client.auth_provider.authorization_code.RealmEndpoints.from_document}

```python
from_document(document)
```

Read the endpoints out of a discovery document.

The device and the revocation endpoint are optional in OpenID
discovery, and a browser login needs neither, so a realm which
publishes only the required ones stays usable.

**Parameters:**

- **document** (<code>dict</code>) – The parsed discovery document.

**Returns:**

- <code>[RealmEndpoints](#cmem_client.auth_provider.authorization_code.RealmEndpoints)</code> – The endpoints of the realm.

### `revocation_endpoint` {#cmem_client.auth_provider.authorization_code.RealmEndpoints.revocation_endpoint}

```python
revocation_endpoint: str | None
```

### `scopes_supported` {#cmem_client.auth_provider.authorization_code.RealmEndpoints.scopes_supported}

```python
scopes_supported: list[str]
```

### `token_endpoint` {#cmem_client.auth_provider.authorization_code.RealmEndpoints.token_endpoint}

```python
token_endpoint: str
```

## `SLOW_DOWN_INCREMENT` {#cmem_client.auth_provider.authorization_code.SLOW_DOWN_INCREMENT}

```python
SLOW_DOWN_INCREMENT = 5
```

Seconds added to the interval when the realm answers slow_down, as RFC 8628 requires.

## `STATE_BYTES` {#cmem_client.auth_provider.authorization_code.STATE_BYTES}

```python
STATE_BYTES = 16
```

Number of random bytes behind the state parameter which ties a callback to its request.

## `VERIFIER_BYTES` {#cmem_client.auth_provider.authorization_code.VERIFIER_BYTES}

```python
VERIFIER_BYTES = 32
```

Number of random bytes behind a code verifier, which base64url encode to 43 characters.

## `exchange_at_token_endpoint` {#cmem_client.auth_provider.authorization_code.exchange_at_token_endpoint}

```python
exchange_at_token_endpoint(context, payload)
```

Post a payload to the token endpoint and return its answer.

**Parameters:**

- **context** (<code>[LoginContext](#cmem_client.auth_provider.authorization_code.LoginContext)</code>) – Where to post and with which HTTP client.
- **payload** (<code>dict[str, str]</code>) – The form data of the grant being exercised.

**Returns:**

- <code>dict</code> – The parsed token response.

**Raises:**

- <code>[AuthorizationFlowError](../../exceptions/index.md#cmem_client.exceptions.AuthorizationFlowError)</code> – If the realm refuses the exchange.
- <code>HTTPError</code> – If the token endpoint cannot be reached.

## `failure_page` {#cmem_client.auth_provider.authorization_code.failure_page}

```python
failure_page(reason)
```

Return the page which reports a login that did not complete.

**Parameters:**

- **reason** (<code>str</code>) – What went wrong, as the command line reports it too.

**Returns:**

- <code>str</code> – A self-contained HTML page.

## `identity_matches` {#cmem_client.auth_provider.authorization_code.identity_matches}

```python
identity_matches(expected_username, claims)
```

Tell whether the account which logged in is the one which was asked for.

The comparison is case insensitive and accepts the email claim as well,
because the realm allows a login with either the username or the email
address, and the user may have typed either one.

**Parameters:**

- **expected_username** (<code>str | None</code>) – The configured account, or ``None`` when the
configuration names none, in which case whoever logged in is right.
- **claims** (<code>dict</code>) – The claims of the access token.

**Returns:**

- <code>bool</code> – Whether the login may be used under the expected identity.

## `is_offline_session` {#cmem_client.auth_provider.authorization_code.is_offline_session}

```python
is_offline_session(token_response)
```

Tell whether a token response created an offline session.

The refresh token decides, not the granted scope. A realm drops a scope the
user may not use without saying so, so a response can name
``offline_access`` in its scope and still carry a session bound refresh
token, which dies with the Keycloak session instead of surviving it.

**Parameters:**

- **token_response** (<code>dict</code>) – The parsed answer of the token endpoint.

**Returns:**

- <code>bool</code> – Whether the refresh token of this response is an offline token.

## `refresh_token_payload` {#cmem_client.auth_provider.authorization_code.refresh_token_payload}

```python
refresh_token_payload(client_id, refresh_token)
```

Return the form data which exchanges a refresh token for a new access token.

A public client sends no secret here, and no code verifier either: the
verifier belongs to the login, not to the session it created.

**Parameters:**

- **client_id** (<code>str</code>) – The public client the session belongs to.
- **refresh_token** (<code>str</code>) – The stored refresh token.

**Returns:**

- <code>dict[str, str]</code> – The form data to post to the token endpoint.

## `render_page` {#cmem_client.auth_provider.authorization_code.render_page}

```python
render_page(title, body)
```

Return a page of the login front-end.

**Parameters:**

- **title** (<code>str</code>) – The headline of the card.
- **body** (<code>str</code>) – The markup inside the card.

**Returns:**

- <code>str</code> – A self-contained HTML page.

## `success_page` {#cmem_client.auth_provider.authorization_code.success_page}

```python
success_page(token_response, deployment)
```

Return the page which reports a completed login.

The exchange has happened by the time this is rendered, so the page can
name the account, say whether the session survives the browser and how
long it lasts, instead of sending the user to the command line to find
out.

**Parameters:**

- **token_response** (<code>dict</code>) – The parsed answer of the token endpoint.
- **deployment** (<code>str</code>) – The deployment which was logged in to.

**Returns:**

- <code>str</code> – A self-contained HTML page.

## `supported_scopes` {#cmem_client.auth_provider.authorization_code.supported_scopes}

```python
supported_scopes(scopes, endpoints)
```

Drop the scopes the realm does not publish as supported.

Asking for a scope the discovery document does not list costs a refused
authorization request and a second round trip, so it is skipped. A realm
which publishes no list at all is not second guessed.

**Parameters:**

- **scopes** (<code>list[str]</code>) – The scopes the login would like to request.
- **endpoints** (<code>[RealmEndpoints](#cmem_client.auth_provider.authorization_code.RealmEndpoints)</code>) – The endpoints of the realm, including what it supports.

**Returns:**

- <code>list[str]</code> – The scopes to request.

## `waiting_page` {#cmem_client.auth_provider.authorization_code.waiting_page}

```python
waiting_page()
```

Return the page for an answer which this side could not interpret.

