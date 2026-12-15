"""Update DI Reference documentation"""

import json
import posixpath
import re
from contextlib import suppress
from pathlib import Path
from shutil import rmtree
from typing import List, Annotated, Self

import click
from cmem.cmempy import config
from cmem.cmempy.api import send_request
from cmem.cmempy.workspace.python import list_packages, list_plugins
from jinja2 import Environment, PackageLoader, select_autoescape, StrictUndefined
from pydantic import (
    BaseModel,
    AfterValidator,
    model_validator,
    Field,
)

jinja_environment = Environment(
    loader=PackageLoader("tools"),
    autoescape=select_autoescape(),
    undefined=StrictUndefined
)

# A fenced block, with or without a language. Squeezed onto one line it is no
# fence, but rumdl --fix still takes it for one and inserts a blank line before
# it - which ends the operator table whose row the description is.
FENCED_BLOCK = re.compile(r"```(?:\w*\n)?(.*?)```", re.DOTALL)


def code_span(match: re.Match) -> str:
    """A fenced block's content as a code span, delimited by two backticks when it holds one."""
    content = re.sub(r"\s+", " ", match.group(1)).strip()
    return f"`` {content} ``" if "`" in content else f"`{content}`"


def normalized_name(name: str) -> str:
    """A package name normalized for comparison, as PEP 503 defines it."""
    return re.sub(r"[-_.]+", "-", name).lower()


class PythonPackageError(Exception):
    """A Python plugin cannot be traced back to an installed package."""


class PythonPackageIndex:
    """Which installed Python package a Python plugin comes from.

    The deployment answers this in two halves. The plugin list names the import
    package of every Python plugin - sometimes the module below it as well,
    `cmem_plugin_validation.validate_entities` - and the package list names the
    installed distributions, `cmem-plugin-validation`. The two are matched by
    their normalized names, dropping one trailing segment at a time until a
    distribution matches.
    """

    def __init__(self, plugins: list[dict], packages: list[dict]) -> None:
        self.distributions = {normalized_name(package["name"]): package for package in packages}
        self.import_packages = {plugin["id"]: plugin["packageName"] for plugin in plugins}

    def resolve(self, plugin_id: str) -> tuple[str, str] | None:
        """The name and version of the package a plugin comes from, or None when it cannot be traced."""
        import_package = self.import_packages.get(plugin_id)
        if import_package is None:
            return None
        segments = import_package.split(".")
        while segments:
            distribution = self.distributions.get(normalized_name(".".join(segments)))
            if distribution:
                return distribution["name"], distribution["version"]
            segments.pop()
        return None


def get_python_package_index() -> PythonPackageIndex:
    """Read the Python plugin and package lists of the deployment."""
    return PythonPackageIndex(plugins=list_plugins()["plugins"], packages=list_packages())


def write_pages_file(path: Path, content: str) -> None:
    """Write a .pages file as a YAML document that passes yamllint: document start marker, final newline."""
    click.echo(f"Create .pages file {path}")
    path.write_text(f"---\n{content}\n", encoding="utf-8")


def stripped_single_line(value: str) -> str:
    return re.sub(r"\s+", " ", FENCED_BLOCK.sub(code_span, value)).strip()

class PluginReference(BaseModel):
    """Reference to a related plugin."""

    id: str
    description: str | None = None


class ActionDescription(BaseModel):
    """Action description"""

    label: str
    description: str
    icon: str | None = None


class PropertyDescription(BaseModel):
    """Property description"""

    name: str
    title: str
    description: Annotated[str, AfterValidator(stripped_single_line)]
    type: str
    parameterType: str
    value: str | None | dict
    advanced: bool
    visibleInDialog: bool
    properties: dict[str, dict] = {}

    def get_pygments_code(self) -> str:
        """Get a markdown pygments code based on the parameterType

        https://pygments.org/docs/lexers/
        """
        codes = {
            "code-json": "json",
            "code-python": "python",
            "code-yaml": "yaml",
            "code-sql": "sql",
            "code-sparql": "sparql",
        }
        return codes.get(self.parameterType, "text")


class PluginDescription(BaseModel):
    """Plugin description."""

    pluginId: str
    title: str
    categories: List[str]
    main_category: str | None = None
    description: Annotated[str, AfterValidator(stripped_single_line)]
    markdownDocumentation: str | None = None
    pluginIcon: str | None = None
    properties: dict[str, PropertyDescription]
    properties_advanced: dict[str, PropertyDescription] = Field(default_factory=dict)
    actions: dict[str, ActionDescription]
    required: list[str]
    distanceMeasureRange: str | None = None
    backendType: str
    is_deprecated: bool | None = None
    tags: list[str] = Field(default_factory=list)
    pluginType: str | None = None
    relatedPlugins: list[PluginReference] = Field(default_factory=list)
    package_name: str | None = None
    package_version: str | None = None

    @model_validator(mode="after")
    def move_advanced_properties(self) -> Self:
        """move advanced properties to advanced_properties"""
        self.properties_advanced = {property.name: property for property in self.properties.values() if property.advanced}
        self.properties = {property.name: property for property in self.properties.values() if not property.advanced}
        return self

    @model_validator(mode="after")
    def create_main_category(self) -> Self:
        """main_category is used for transformer navigation"""
        with suppress(ValueError):
            self.categories.remove("Recommended")
        try:
            self.main_category = self.categories[0]
        except IndexError:
            self.main_category = "Uncategorized"
        return self

    @model_validator(mode="after")
    def check_tags(self) -> Self:
        if self.pluginType == "customtask":
            self.tags.append("WorkflowTask")
        if self.pluginType == "dataset":
            self.tags.append("Dataset")
        if self.pluginType == "distancemeasure":
            self.tags.append("DistanceMeasure")
        if self.pluginType == "transformer":
            self.tags.append("TransformOperator")
        if self.backendType == "python":
            self.tags.append("PythonPlugin")
        return self

    @model_validator(mode="after")
    def set_deprecated(self) -> Self:
        self.is_deprecated = False
        if "deprecated" in self.title:
            self.is_deprecated = True
        if "deprecated" in self.description:
            self.is_deprecated = True
        if "deprecated" in self.categories:
            self.is_deprecated = True
        return self


def get_plugin_descriptions() -> dict[str, list[PluginDescription]]:
    """Return list of plugin descriptions."""
    plugin_types = [
        "org.silkframework.config.CustomTask",
        "org.silkframework.dataset.Dataset",
        "org.silkframework.rule.similarity.DistanceMeasure",
        "org.silkframework.rule.input.Transformer",
        "org.silkframework.rule.similarity.Aggregator"
    ]
    plugins = {}
    for plugin_type in plugin_types:
        type_id = plugin_type.split(".")[-1].lower()
        response = send_request(
            config.get_di_api_endpoint() + f"/core/plugins/{plugin_type}",
            params={"addMarkdownDocumentation": "true"}
        )
        plugins_dict = json.loads(response.decode("utf-8"))
        plugins_of_type = []
        for plugin_dict in plugins_dict.values():
            plugin_dict["pluginType"] = type_id
            plugin = PluginDescription(**plugin_dict)
            plugins_of_type.append(plugin)
        plugins_of_type.sort(key=lambda p: p.title.lower())
        plugins[type_id] = plugins_of_type
    return plugins

def assign_python_packages(plugins: dict[str, list[PluginDescription]], index: PythonPackageIndex) -> None:
    """Record the package name and version of every Python plugin that gets a page.

    Raises on every Python plugin the deployment cannot trace back to an installed
    package, so that a page never claims an install command it cannot name.
    """
    unresolved = []
    for plugins_of_type in plugins.values():
        for plugin in plugins_of_type:
            if plugin.backendType != "python" or plugin.is_deprecated:
                continue
            resolved = index.resolve(plugin.pluginId)
            if resolved is None:
                unresolved.append(plugin.pluginId)
                continue
            plugin.package_name, plugin.package_version = resolved
    if unresolved:
        raise PythonPackageError(
            f"No installed Python package found for {', '.join(sorted(unresolved))}. "
            "The deployment still registers these plugins but no longer provides the package "
            "they come from - reinstall it, or reload the plugin registry, and run again."
        )


class RelatedPluginReferenceError(Exception):
    """A relatedPlugins reference points at a plugin with no resolvable page."""


class DuplicatePluginIdError(Exception):
    """A plugin ID is not unique across the walked plugin types."""


def resolve_related_plugin_links(plugin: PluginDescription, current_plugin_path: str, plugin_paths: dict[str, str]) -> list[tuple[PluginReference, str]]:
    """Resolve each related plugin reference to a path relative to the current plugin's own page.

    Raises if any reference points at a plugin with no resolvable page.
    """
    current_dir = posixpath.dirname(current_plugin_path)
    resolved = []
    unresolvable = []
    for ref in plugin.relatedPlugins:
        if ref.id not in plugin_paths:
            unresolvable.append(ref.id)
            continue
        resolved.append((ref, posixpath.relpath(plugin_paths[ref.id], current_dir)))
    if unresolvable:
        raise RelatedPluginReferenceError(
            f"Related plugin(s) {', '.join(unresolvable)} referenced by '{plugin.pluginId}' have no resolvable page"
        )
    return resolved

def create_plugin_markdown(plugin: PluginDescription, base_dir: Path, plugin_paths: dict[str, str]) -> None:
    """Create markdown document from plugin description."""
    if plugin.is_deprecated:
        click.echo(f"Ignore deprecated plugin {plugin.pluginId}")
        return
    click.echo(f"Create reference documentation for {plugin.pluginId}")

    current_plugin_path = plugin_paths[plugin.pluginId]
    related_plugins_resolved = resolve_related_plugin_links(plugin, current_plugin_path, plugin_paths)

    # create content
    plugin_template = jinja_environment.get_template(f"plugin.md")
    parameter_template = jinja_environment.get_template(f"parameter.md")
    parameter_content = ""
    for _ in plugin.properties.values():
        parameter_content += parameter_template.render(property=_) + "\n\n"

    parameter_advanced_content = ""
    for _ in plugin.properties_advanced.values():
        parameter_advanced_content += parameter_template.render(property=_) + "\n\n"

    content = plugin_template.render(
        plugin=plugin,
        parameters=parameter_content.rstrip("\n"),
        parameters_advanced=parameter_advanced_content.rstrip("\n"),
        related_plugins_resolved=related_plugins_resolved,
    )

    file = base_dir / current_plugin_path
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open("w", encoding="utf-8") as f:
        f.write(content)

def create_umbrella_pages(plugins: dict[str, list[PluginDescription]], base_dir: Path) -> None:
    """Create umbrellas markdown documents"""
    reference_base_template = jinja_environment.get_template("references_base.md")
    reference_base_file = base_dir / f"index.md"
    with reference_base_file.open("w", encoding="utf-8") as f:
        click.echo(f"Create the main index.md file: {reference_base_file}")
        f.write(reference_base_template.render())

    # Create the main .pages file
    write_pages_file(
        base_dir / ".pages",
        """nav:
    - "Task and Operator Reference": index.md
    - "Aggregators": aggregator
    - "Custom Workflow Tasks": customtask
    - "Datasets": dataset
    - "Distance Measures": distancemeasure
    - "Transformers": transformer""",
    )

    for type_id, plugins_of_type in plugins.items():
        if type_id == "transformer":
            table_template = jinja_environment.get_template(f"operator_table_with_category.md")
        else:
            table_template = jinja_environment.get_template(f"operator_table.md")

        # Create type-specific index.md file
        index_file = base_dir / f"{type_id}/index.md"
        index_template = jinja_environment.get_template(f"{type_id}_base.md")
        items = table_template.render(plugins=plugins_of_type)
        with index_file.open("w", encoding="utf-8") as f:
            click.echo(f"Create {type_id} index file in {index_file}")
            f.write(index_template.render(items=items))

        # Create the .pages files
        pages_file = base_dir / type_id / ".pages"
        pages_content = "nav:\n    - index.md"
        if type_id == "transformer":
            # transformer get separated per main_category
            categories = list(set([plugin.main_category for plugin in plugins[type_id]]))
            categories.sort()
            for category in categories:
                pages_content += f'\n    - "{category}": {category}'

                sub_pages_file = base_dir / type_id / category / ".pages"
                sub_pages_content = "nav:"
                category_plugins = [plugin for plugin in plugins[type_id] if plugin.main_category == category]
                for plugin in category_plugins:
                    sub_pages_content += f"\n    - \"{plugin.title}\": {plugin.pluginId}.md"
                write_pages_file(sub_pages_file, sub_pages_content)
        else:
            for plugin in plugins_of_type:
                if plugin.is_deprecated:
                    continue
                pages_content += f"\n    - \"{plugin.title}\": {plugin.pluginId}.md"
        write_pages_file(pages_file, pages_content)

def build_plugin_paths(plugins: dict[str, list[PluginDescription]]) -> dict[str, str]:
    """Map every non-deprecated plugin's ID to the path its own page will have.

    Deprecated plugins are excluded, since no page is ever generated for them.
    """
    plugin_paths: dict[str, str] = {}
    for plugins_list in plugins.values():
        for plugin in plugins_list:
            if plugin.is_deprecated:
                continue
            if plugin.pluginType == "transformer":
                plugin_paths[plugin.pluginId] = f"{plugin.pluginType}/{plugin.main_category}/{plugin.pluginId}.md"
            else:
                plugin_paths[plugin.pluginId] = f"{plugin.pluginType}/{plugin.pluginId}.md"
    return plugin_paths

def validate_related_plugin_references(plugins: dict[str, list[PluginDescription]], plugin_paths: dict[str, str]) -> None:
    """Raise on every relatedPlugins reference with no resolvable page.

    Deprecated plugins are skipped, since no page is ever generated for
    them and their relatedPlugins is otherwise never inspected.
    """
    errors = []
    for plugins_list in plugins.values():
        for plugin in plugins_list:
            if plugin.is_deprecated:
                continue
            try:
                resolve_related_plugin_links(plugin, plugin_paths[plugin.pluginId], plugin_paths)
            except RelatedPluginReferenceError as error:
                errors.append(str(error))
    if errors:
        raise RelatedPluginReferenceError("\n".join(errors))

@click.command()
@click.option(
    "--output-dir", "-o",
    type=click.Path(exists=False, dir_okay=True, file_okay=False),
    default="docs/build/reference",
    help="Where to save the markdown files",
    show_default=True,
)
def update_di_reference(output_dir):
    """Update DI Reference documentation."""
    basedir = Path(output_dir)
    plugins = get_plugin_descriptions()
    assign_python_packages(plugins, get_python_package_index())

    click.echo(f"Dump plugins descriptions to {(plugins_json := Path('data/plugins.json'))}")
    plugins_dump: dict[str, dict] = {}
    for type_id, plugins_list in plugins.items():
        for plugin in plugins_list:
            if plugin.pluginId in plugins_dump:
                raise DuplicatePluginIdError(f"Duplicate plugin ID: {plugin.pluginId}")
            plugins_dump[plugin.pluginId] = plugin.model_dump()

    plugin_paths = build_plugin_paths(plugins)
    validate_related_plugin_references(plugins, plugin_paths)

    plugins_json.write_text(json.dumps(plugins_dump, indent=2))

    click.echo(f"Creating DI reference documentation in {basedir}")
    # create directory structure
    rmtree(basedir, ignore_errors=True)
    basedir.mkdir(parents=True, exist_ok=True)
    for type_id, plugins_of_type in plugins.items():
        Path(basedir / type_id).mkdir(parents=True, exist_ok=True)
        for plugin in plugins_of_type:
            create_plugin_markdown(plugin, basedir, plugin_paths)
    create_umbrella_pages(plugins=plugins, base_dir=basedir)
