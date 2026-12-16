---
tags:
    - Configuration
---

# Explore backend

This manual describes how to install and set up the eccenca Explore backend.
It is intended for system administrators, who are responsible for installing, configuring, maintaining and supporting the deployment of the Explore backend.
To use this manual, system administrators should have knowledge about Linux (Ubuntu) and the installation environment on which the Explore backend is deployed.

A deployment serves the Explore backend under the path `/dataplatform/`, and its configuration files, environment variables and URLs still carry this name.

The following subsections describe different configuration topics in detail.
Every subsection is presented with a property key overview and a details section with additional explanations:

- [Explore backend general configuration](application-full.md)
- [OAuth specific configuration](application-oauth-full.md)
- Triple Store specific configuration
    - [Ontotext GraphDB](application-graphdb-full.md)
    - [HTTP](application-http-full.md)
    - [In-Memory](application-inmemory-full.md)
    - [Openlink Virtuoso](application-virtuoso-full.md)
    - [Tentris](../../quad-store-configuration/index.md#tentris-setup)
