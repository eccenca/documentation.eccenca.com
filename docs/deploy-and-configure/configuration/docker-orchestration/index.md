---
tags:
    - Configuration
    - Docker
---
# Docker Orchestration

## Introduction

eccenca Corporate Memory ships with an orchestration based on `docker compose`.
It is configured with environment files in its directory `environments/`.
The following sections explain how these files are loaded, how to create a configuration for a deployment, and which variables a deployment usually sets.

## Environment files: loading sequence

The make targets of the orchestration load three environment files, in this order:

1. `environments/default.env` - the defaults of all variables.
2. The file named in `CONFIGFILE`, by default `environments/config.env`.
3. The memory profile named in `MEMORY_SETTINGS`, by default `environments/config.mem.16g.env`.

A value in a later file overrides the value of the same variable in an earlier file.
To use another configuration file, name it in `CONFIGFILE` when calling a make target:

```bash
CONFIGFILE=environments/prod.env make clean-pull-start-bootstrap
```

!!! warning

    Do not change `environments/default.env`.
    Its content changes between releases, so changes made there are lost on the next upgrade.
    Set values in the configuration file instead.

## Creating a configuration file

Start from one of the templates in `environments/`:

- `config.env` - a deployment with HTTP, for example a local installation.
- `config.ssl.env` - a deployment with HTTPS and its own or self-signed certificates.
- `config.ssl-letsencrypt.env` - a deployment with HTTPS and certificates from Let's Encrypt.

Copy the template and set at least `DEPLOYHOST` and the [secrets](#secrets) in the copy:

```bash
cp environments/config.env environments/prod.env
```

Then start the orchestration with `CONFIGFILE=environments/prod.env`, as shown above.
[Scenario: Local Installation](../../installation/scenario-local-installation/index.md) and [Scenario: Single Node Cloud Installation](../../installation/scenario-single-node-cloud-installation/index.md) walk through complete installations.

## Configuration variables

`environments/default.env` lists all variables of the orchestration, each with a comment.
The following tables list the variables that a deployment usually sets.
The defaults are the ones of `environments/default.env`; the templates set some of them differently.

### Secrets

`config.env` marks these variables as mandatory.
The HTTPS templates do not contain `MARKETPLACE_SESSION_SECRET`; add it there.
Set `DATAINTEGRATION_PLAY_HTTP_SECRET`, `DATAINTEGRATION_PASSWORD_CRYPT_KEY` and `MARKETPLACE_SESSION_SECRET` to newly generated values.

Keep the value of `CMEM_SERVICE_ACCOUNT_CLIENT_SECRET` from the template for the first start.
Keycloak creates the client `cmem-service-account` with this secret, so a different value makes the start fail.
To change the secret afterwards, regenerate it in Keycloak as described in [Change passwords and keys](../keycloak/change-passwords-and-keys/index.md), set the new value in the configuration file and restart the orchestration.

| Variable | Purpose |
| --- | --- |
| `CMEM_SERVICE_ACCOUNT_CLIENT_SECRET` | The secret of the Keycloak client `cmem-service-account`, which Explore, Build and cmemc use. It must match the secret of the client in Keycloak. |
| `DATAINTEGRATION_PLAY_HTTP_SECRET` | The key Build uses to encrypt JWT tokens and the HTTP session state (`play.http.secret.key`). |
| `DATAINTEGRATION_PASSWORD_CRYPT_KEY` | The key Build uses to encrypt password parameters of its tasks, for example of a task that sends notification emails (`plugin.parameters.password.crypt.key`). |
| `MARKETPLACE_SESSION_SECRET` | The secret Marketplace uses for its sessions. |

### Deployment

| Variable | Default | Purpose |
| --- | --- | --- |
| `DEPLOYHOST` | `docker.localhost` | The host name of the deployment, for example `corporate-memory.example.com`. |
| `DEPLOYPROTOCOL` | `http` | `http` or `https`. The HTTPS templates set `https`. |
| `PORT` | `80` | The port Apache listens on. The HTTPS templates set `443`. |
| `PROJECT_NAME_SUFFIX` | (empty) | A suffix for the `docker compose` project name, which the orchestration derives from `DEPLOYHOST`. |
| `DOCKER_CMD_ADD` | (empty) | Additional arguments for every `docker compose` call, such as `--tlscacert`, `--tlscert`, `--tlskey` or `--tlsverify`. |
| `AUTHORIZATION_ABOX_ADMINGROUP` | `elds-admins` | The user group with administration rights in Corporate Memory. |

### Graph store

| Variable | Default | Purpose |
| --- | --- | --- |
| `EXPLORE_STORE` | `graphdb` | The graph store the orchestration runs and Explore connects to: `graphdb`, `tentris` or `virtuoso`. See [Quad Store Configuration](../quad-store-configuration/index.md). |

### Language models of Companion

| Variable | Default | Purpose |
| --- | --- | --- |
| `EXPLORE_LLM_PROFILE` | `llm-disabled` | The language model profile of Explore. To switch Companion on, set one of `llm-openai-gpt62sol`, `llm-anthropic-sonnet55`, `llm-openrouter-ergo10`, `llm-openrouter-gemini4neon`, `llm-mistral-large4`, `llm-ollama`. |
| `EXPLORE_AI_APIKEY_OPENAI`, `EXPLORE_AI_APIKEY_ANTHROPIC`, `EXPLORE_AI_APIKEY_OPENROUTER`, `EXPLORE_AI_APIKEY_MISTRAL` | `changeme` | The API key of each provider. Set the key the selected profile needs; every key that is set makes its provider available to the named models of Companion as well. Keep `changeme` for a key that is not needed: with an empty `EXPLORE_AI_APIKEY_MISTRAL`, Explore does not start. |
| `EXPLORE_AI_WEBSEARCH` | `false` | Lets the provider search the web while it answers. The provider bills each search. Served by the OpenAI, Anthropic and OpenRouter profiles. |
| `EXPLORE_SPRING_PROFILES_ADDITIONAL` | (empty) | Further Explore profiles to switch on, comma separated, for example `llm-wirelog` to log the traffic with the language model. |

### Memory

| Variable | Default | Purpose |
| --- | --- | --- |
| `MEMORY_SETTINGS` | `config.mem.16g.env` | The memory profile, a file in `environments/`. It sets the memory of all containers for a host of the given size. |

The orchestration ships two memory profiles:

- `config.mem.16g.env` - for a host with 16 GB, the default.
- `config.mem.32g.env` - for a host with 32 GB.

The Java options of Explore, Build, Graph Insights and GraphDB consist of three variables each, for example `EXPLORE_JAVA_TOOL_OPTIONS_DEFAULT`, `EXPLORE_JAVA_TOOL_OPTIONS_MEM` and `EXPLORE_JAVA_TOOL_OPTIONS_APPEND`.
The memory profile sets the `_MEM` part.
Add further options to the `_APPEND` part and repeat its default there, because setting `_APPEND` replaces the default.

### Component versions

| Variable | Purpose |
| --- | --- |
| `EXPLORE_VERSION` | The version of the Explore image. |
| `DI_VERSION` | The version of the Build image. |
| `MARKETPLACE_VERSION` | The version of the Marketplace image. |
| `CMEMC_VERSION` | The version of the cmemc image. |

The defaults are the versions the release of the orchestration ships with.
Set these variables only to run a version other than the shipped one.

## HTTPS configuration

The templates `config.ssl.env` and `config.ssl-letsencrypt.env` contain a block of settings marked "Do NOT CHANGE these settings".
These settings switch the orchestration to HTTPS: `DEPLOYPROTOCOL=https`, `PORT=443`, the Apache files in `APACHE_BASE_FILE` and `APACHE_CONFIG`, and `DATAINTEGRATION_SECURE_COOKIE=true`.

### Certificates from Let's Encrypt

Start from `config.ssl-letsencrypt.env` and set `DEPLOYHOST` and `LETSENCRYPT_MAIL`, the address Let's Encrypt sends notices to.
The make targets `letsencrypt-create` and `letsencrypt-renew` request and renew the certificates.
[Scenario: Single Node Cloud Installation](../../installation/scenario-single-node-cloud-installation/index.md) describes a complete installation with Let's Encrypt.

### Own or self-signed certificates

Start from `config.ssl.env` and set `DEPLOYHOST`.
The make target `start-with-selfsigned-ssl` creates a self-signed certificate and starts the orchestration with it.
The certificate and its key are stored in `conf/ssl/<DEPLOYHOST>/`.
The target does not load the initial data, so run `bootstrap` afterwards on a new installation:

```bash
CONFIGFILE=environments/prod.env make start-with-selfsigned-ssl
CONFIGFILE=environments/prod.env make bootstrap
```
