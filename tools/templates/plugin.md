---
title: "{{plugin.title | replace('"', "'") }}"
description: "{{plugin.description | replace('"', "'") }}"
icon: octicons/cross-reference-24
tags:{% for tag in plugin.tags %}
    - {{tag}}{% endfor %}{% if not plugin.tags %} []{% endif %}
---
# {{plugin.title}}
<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

{% if plugin.backendType == "python" -%}
!!! note inline end "Python Plugin"

    This {{ "task" if plugin.pluginType == "customtask" else "operator" }} is part of the
    [{{plugin.package_name}}](https://pypi.org/project/{{plugin.package_name}}/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install {{plugin.package_name}}`

    This documentation is based on plugin version {{plugin.package_version}}.
{%- endif %}

{{ plugin.markdownDocumentation if plugin.markdownDocumentation else plugin.description }}

## Parameter

{{parameters if plugin.properties else "`None`"}}

## Advanced Parameter

{{parameters_advanced if plugin.properties_advanced else "`None`"}}

{%- if related_plugins_resolved %}

## Related Plugins

{% for ref, link in related_plugins_resolved -%}
- [{{ ref.id }}]({{ link }}){% if ref.description %} — {{ ref.description }}{% endif %}
{% endfor %}
{%- endif %}
