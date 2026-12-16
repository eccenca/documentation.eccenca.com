"""Test update DI references"""
import pytest
import yaml

from tools.update_di_reference import (
    PluginDescription,
    PluginReference,
    PythonPackageError,
    PythonPackageIndex,
    assign_python_packages,
    normalized_name,
    RelatedPluginReferenceError,
    get_plugin_descriptions,
    resolve_related_plugin_links,
    create_plugin_markdown,
    create_umbrella_pages,
    build_plugin_paths,
    validate_related_plugin_references,
)


@pytest.mark.integration
def test_get_plugin_descriptions():
    """Test get DI plugin descriptions"""
    descriptions = get_plugin_descriptions()
    assert set(descriptions.keys()) == {"customtask", "dataset", "distancemeasure", "transformer", "aggregator"}
    assert len(descriptions["transformer"]) > 0
    assert len(descriptions["dataset"]) > 0
    for plugin_type, plugins in descriptions.items():
        for plugin in plugins:
            assert isinstance(plugin, PluginDescription)
            assert plugin.pluginType == plugin_type
        titles = [p.title.lower() for p in plugins]
        assert titles == sorted(titles)


def _make_plugin(plugin_id, plugin_type="transformer", main_category="Extract", related=None, description="test plugin"):
    """Build a minimal valid PluginDescription for a test, filling in only what varies."""
    return PluginDescription(
        pluginId=plugin_id,
        title=plugin_id,
        categories=[main_category],
        description=description,
        properties={},
        actions={},
        required=[],
        backendType="scala",
        pluginType=plugin_type,
        relatedPlugins=related or [],
    )


@pytest.mark.parametrize(
    "description, expected",
    [
        # the Excel map transformer: a fence without a language
        (
            "sheets of the form:\n```\nmapFrom,mapTo\n<source string>,<target string>\n```\nand more.",
            "sheets of the form: `mapFrom,mapTo <source string>,<target string>` and more.",
        ),
        # a fence with a language
        ("Run:\n```sparql\nSELECT *\nWHERE { ?s ?p ?o }\n```", "Run: `SELECT * WHERE { ?s ?p ?o }`"),
        # a fence already on one line
        ("Use ```a,b``` here.", "Use `a,b` here."),
        # a backtick inside needs a longer delimiter
        ("Quote:\n```\nx = `y`\n```", "Quote: `` x = `y` ``"),
        # inline code stays as it is
        ("Insert `=\"\"` in a cell.", "Insert `=\"\"` in a cell."),
    ],
)
def test_description_turns_a_fenced_block_into_a_code_span(description, expected):
    # A fence squeezed onto one line is no fence in Markdown, but rumdl --fix
    # still takes it for one and inserts a blank line before it - which ends the
    # operator table the description is a row of.
    assert _make_plugin("excelMap", description=description).description == expected


@pytest.mark.parametrize(
    "current_path, target_path, expected",
    [
        # same type, different category
        ("transformer/Extract/regexExtract.md", "transformer/Replace/regexReplace.md", "../Replace/regexReplace.md"),
        # different type entirely
        ("transformer/Extract/regexExtract.md", "aggregator/average.md", "../../aggregator/average.md"),
        # reverse: shallower page linking to a deeper one
        ("aggregator/average.md", "transformer/Extract/regexExtract.md", "../transformer/Extract/regexExtract.md"),
        # same directory
        ("customtask/sparqlSelectOperator.md", "customtask/sparqlUpdateOperator.md", "sparqlUpdateOperator.md"),
    ],
)
def test_resolve_related_plugin_links_path_shapes(current_path, target_path, expected):
    ref = PluginReference(id="target")
    plugin = _make_plugin("current", related=[ref])
    plugin_paths = {"current": current_path, "target": target_path}
    assert resolve_related_plugin_links(plugin, current_path, plugin_paths) == [(ref, expected)]


def test_resolve_related_plugin_links_empty():
    plugin = _make_plugin("regexExtract", related=[])
    assert resolve_related_plugin_links(plugin, "transformer/Extract/regexExtract.md", {}) == []


def test_resolve_related_plugin_links_single():
    ref = PluginReference(id="regexReplace", description="replaces text")
    plugin = _make_plugin("regexExtract", related=[ref])
    plugin_paths = {"regexExtract": "transformer/Extract/regexExtract.md", "regexReplace": "transformer/Replace/regexReplace.md"}
    resolved = resolve_related_plugin_links(plugin, "transformer/Extract/regexExtract.md", plugin_paths)
    assert resolved == [(ref, "../Replace/regexReplace.md")]


def test_resolve_related_plugin_links_multiple_preserves_order():
    ref_a = PluginReference(id="regexReplace")
    ref_b = PluginReference(id="regexSelect")
    plugin = _make_plugin("regexExtract", related=[ref_a, ref_b])
    plugin_paths = {
        "regexExtract": "transformer/Extract/regexExtract.md",
        "regexReplace": "transformer/Replace/regexReplace.md",
        "regexSelect": "transformer/Selection/regexSelect.md",
    }
    resolved = resolve_related_plugin_links(plugin, "transformer/Extract/regexExtract.md", plugin_paths)
    assert [ref for ref, _ in resolved] == [ref_a, ref_b]


def test_resolve_related_plugin_links_unresolvable_raises():
    ref = PluginReference(id="deprecatedPlugin")
    plugin = _make_plugin("regexExtract", related=[ref])
    with pytest.raises(RelatedPluginReferenceError, match="deprecatedPlugin"):
        resolve_related_plugin_links(plugin, "transformer/Extract/regexExtract.md", {"regexExtract": "transformer/Extract/regexExtract.md"})


def test_build_plugin_paths():
    plugins = {
        "transformer": [_make_plugin("regexExtract", plugin_type="transformer", main_category="Extract")],
        "dataset": [_make_plugin("sparqlEndpoint", plugin_type="dataset")],
        "customtask": [_make_plugin("deprecatedPlugin", plugin_type="customtask")],
    }
    paths = build_plugin_paths(plugins)
    assert paths == {
        "regexExtract": "transformer/Extract/regexExtract.md",
        "sparqlEndpoint": "dataset/sparqlEndpoint.md",
    }
    assert "deprecatedPlugin" not in paths


def test_validate_related_plugin_references_passes_when_all_resolve():
    plugins = {
        "transformer": [_make_plugin("regexExtract", related=[PluginReference(id="regexReplace")])],
    }
    plugin_paths = {
        "regexExtract": "transformer/Extract/regexExtract.md",
        "regexReplace": "transformer/Replace/regexReplace.md",
    }
    validate_related_plugin_references(plugins, plugin_paths)


def test_validate_related_plugin_references_raises_on_unresolvable():
    plugins = {
        "transformer": [_make_plugin("regexExtract", related=[PluginReference(id="removedPlugin")])],
    }
    plugin_paths = {"regexExtract": "transformer/Extract/regexExtract.md"}
    with pytest.raises(RelatedPluginReferenceError, match="removedPlugin"):
        validate_related_plugin_references(plugins, plugin_paths)


def test_validate_related_plugin_references_skips_deprecated_plugins():
    plugins = {
        "customtask": [_make_plugin("deprecatedPlugin", plugin_type="customtask", related=[PluginReference(id="removedPlugin")])],
    }
    validate_related_plugin_references(plugins, plugin_paths={})


def test_create_plugin_markdown_writes_resolved_links(tmp_path):
    plugin = _make_plugin(
        "sparqlSelectOperator",
        plugin_type="customtask",
        related=[PluginReference(id="sparqlEndpoint", description="a SPARQL endpoint dataset")],
    )
    plugin_paths = {
        "sparqlSelectOperator": "customtask/sparqlSelectOperator.md",
        "sparqlEndpoint": "dataset/sparqlEndpoint.md",
    }

    create_plugin_markdown(plugin, tmp_path, plugin_paths)

    written = (tmp_path / "customtask" / "sparqlSelectOperator.md").read_text()
    assert "[sparqlEndpoint](../dataset/sparqlEndpoint.md)" in written
    assert "**sparqlEndpoint**" not in written
    assert "[sparqlEndpoint](../dataset/sparqlEndpoint.md) — a SPARQL endpoint dataset" in written


@pytest.mark.parametrize(
    "plugin_id, plugin_path, related_id, related_path, expected_link",
    [
        # same type, different category
        ("regexExtract", "transformer/Extract/regexExtract.md", "regexReplace", "transformer/Replace/regexReplace.md", "../Replace/regexReplace.md"),
        # reverse: shallower page linking to a deeper one
        ("average", "aggregator/average.md", "regexExtract", "transformer/Extract/regexExtract.md", "../transformer/Extract/regexExtract.md"),
        # same directory
        ("sparqlSelectOperator", "customtask/sparqlSelectOperator.md", "sparqlUpdateOperator", "customtask/sparqlUpdateOperator.md", "sparqlUpdateOperator.md"),
    ],
)
def test_create_plugin_markdown_link_path_shapes(tmp_path, plugin_id, plugin_path, related_id, related_path, expected_link):
    plugin = _make_plugin(plugin_id, related=[PluginReference(id=related_id)])
    plugin_paths = {plugin_id: plugin_path, related_id: related_path}

    create_plugin_markdown(plugin, tmp_path, plugin_paths)

    written = (tmp_path / plugin_path).read_text()
    assert f"[{related_id}]({expected_link})" in written


def test_create_plugin_markdown_writes_multiple_resolved_links(tmp_path):
    plugin = _make_plugin(
        "regexExtract",
        plugin_type="transformer",
        main_category="Extract",
        related=[PluginReference(id="regexReplace"), PluginReference(id="regexSelect")],
    )
    plugin_paths = {
        "regexExtract": "transformer/Extract/regexExtract.md",
        "regexReplace": "transformer/Replace/regexReplace.md",
        "regexSelect": "transformer/Selection/regexSelect.md",
    }

    create_plugin_markdown(plugin, tmp_path, plugin_paths)

    written = (tmp_path / "transformer" / "Extract" / "regexExtract.md").read_text()
    assert "[regexReplace](../Replace/regexReplace.md)" in written
    assert "[regexSelect](../Selection/regexSelect.md)" in written


def test_create_plugin_markdown_omits_description_when_absent(tmp_path):
    plugin = _make_plugin(
        "sparqlSelectOperator",
        plugin_type="customtask",
        related=[PluginReference(id="sparqlEndpoint")],
    )
    plugin_paths = {
        "sparqlSelectOperator": "customtask/sparqlSelectOperator.md",
        "sparqlEndpoint": "dataset/sparqlEndpoint.md",
    }

    create_plugin_markdown(plugin, tmp_path, plugin_paths)

    written = (tmp_path / "customtask" / "sparqlSelectOperator.md").read_text()
    assert "[sparqlEndpoint](../dataset/sparqlEndpoint.md)" in written
    assert "[sparqlEndpoint](../dataset/sparqlEndpoint.md) —" not in written


def test_create_plugin_markdown_omits_section_when_no_related_plugins(tmp_path):
    plugin = _make_plugin("regexExtract", plugin_type="transformer", main_category="Extract", related=[])
    plugin_paths = {"regexExtract": "transformer/Extract/regexExtract.md"}

    create_plugin_markdown(plugin, tmp_path, plugin_paths)

    written = (tmp_path / "transformer" / "Extract" / "regexExtract.md").read_text()
    assert "Related Plugins" not in written


def test_create_plugin_markdown_renders_empty_list_for_untagged_plugin(tmp_path):
    """Aggregators get no tags from check_tags(); the front matter must stay a
    valid empty list rather than a bare `tags:` key, which YAML parses as null
    and crashes Zensical's tags plugin (expected iterable tags, but received: null)."""
    plugin = _make_plugin("average", plugin_type="aggregator", related=[])
    plugin_paths = {"average": "aggregator/average.md"}
    assert plugin.tags == []

    create_plugin_markdown(plugin, tmp_path, plugin_paths)

    written = (tmp_path / "aggregator" / "average.md").read_text()
    front_matter = written.split("---")[1]
    assert yaml.safe_load(front_matter)["tags"] == []


def test_create_umbrella_pages_writes_pages_files_as_yaml_documents(tmp_path):
    """Test that every generated .pages file starts with the document marker and ends with a newline, as yamllint requires"""
    plugins = {
        "transformer": [_make_plugin("regexExtract")],
        "dataset": [_make_plugin("json", plugin_type="dataset", main_category="File")],
    }
    (tmp_path / "transformer" / "Extract").mkdir(parents=True)
    (tmp_path / "dataset").mkdir()

    create_umbrella_pages(plugins, tmp_path)

    pages_files = sorted(tmp_path.rglob(".pages"))
    assert [p.relative_to(tmp_path).as_posix() for p in pages_files] == [
        ".pages",
        "dataset/.pages",
        "transformer/.pages",
        "transformer/Extract/.pages",
    ]
    for pages_file in pages_files:
        content = pages_file.read_text()
        assert content.startswith("---\n")
        assert content.endswith("\n") and not content.endswith("\n\n")
        assert "nav" in yaml.safe_load(content)


def _make_python_plugin(plugin_id, package_name=None, package_version=None, **kwargs):
    """Build a Python plugin description, with the package already resolved unless a test resolves it itself."""
    plugin = _make_plugin(plugin_id, **kwargs)
    plugin.backendType = "python"
    plugin.package_name = package_name
    plugin.package_version = package_version
    return plugin


_PACKAGES = [
    {"name": "cmem-plugin-validation", "version": "1.3.2"},
    {"name": "cmem-plugin-uuid", "version": "3.1.0"},
    {"name": "PyYAML", "version": "6.0.5"},
]

_PLUGINS = [
    # the import package carries the module below it
    {"id": "cmem_plugin_validation-validate-ValidateEntities", "packageName": "cmem_plugin_validation.validate_entities"},
    # the import package is the distribution, spelled with underscores
    {"id": "cmem_plugin_uuid-plugin_uuid-UUID4", "packageName": "cmem_plugin_uuid"},
]


def _make_index():
    return PythonPackageIndex(plugins=_PLUGINS, packages=_PACKAGES)


@pytest.mark.parametrize(
    "name, expected",
    [
        ("cmem-plugin-validation", "cmem-plugin-validation"),
        ("cmem_plugin_validation", "cmem-plugin-validation"),
        ("PyYAML", "pyyaml"),
        ("zope.interface", "zope-interface"),
    ],
)
def test_normalized_name_follows_pep_503(name, expected):
    assert normalized_name(name) == expected


def test_python_package_index_resolves_an_import_package_spelled_with_underscores():
    assert _make_index().resolve("cmem_plugin_uuid-plugin_uuid-UUID4") == ("cmem-plugin-uuid", "3.1.0")


def test_python_package_index_drops_the_module_below_the_import_package():
    # listPlugins reports `cmem_plugin_validation.validate_entities` as the package
    # of this plugin; the distribution installed is `cmem-plugin-validation`.
    assert _make_index().resolve("cmem_plugin_validation-validate-ValidateEntities") == ("cmem-plugin-validation", "1.3.2")


def test_python_package_index_resolves_nothing_for_an_unknown_plugin():
    assert _make_index().resolve("cmem_plugin_missing-Task") is None


def test_python_package_index_resolves_nothing_when_the_distribution_is_not_installed():
    index = PythonPackageIndex(plugins=[{"id": "orphan", "packageName": "cmem_plugin_orphan"}], packages=_PACKAGES)
    assert index.resolve("orphan") is None


def test_assign_python_packages_records_name_and_version():
    plugin = _make_python_plugin("cmem_plugin_uuid-plugin_uuid-UUID4")
    assign_python_packages({"transformer": [plugin]}, _make_index())
    assert (plugin.package_name, plugin.package_version) == ("cmem-plugin-uuid", "3.1.0")


def test_assign_python_packages_leaves_scala_plugins_alone():
    plugin = _make_plugin("regexExtract")
    assign_python_packages({"transformer": [plugin]}, _make_index())
    assert plugin.package_name is None


def test_assign_python_packages_skips_deprecated_plugins():
    plugin = _make_python_plugin("cmem_plugin_missing-Task", description="deprecated, do not use")
    assert plugin.is_deprecated
    assign_python_packages({"transformer": [plugin]}, _make_index())


def test_assign_python_packages_raises_for_an_unresolvable_plugin():
    plugin = _make_python_plugin("cmem_plugin_missing-Task")
    with pytest.raises(PythonPackageError, match="cmem_plugin_missing-Task"):
        assign_python_packages({"transformer": [plugin]}, _make_index())


def test_create_plugin_markdown_names_the_python_package(tmp_path):
    plugin = _make_python_plugin(
        "cmem_plugin_validation-validate-ValidateEntities",
        package_name="cmem-plugin-validation",
        package_version="1.3.2",
        plugin_type="customtask",
    )
    plugin_paths = {plugin.pluginId: f"customtask/{plugin.pluginId}.md"}

    create_plugin_markdown(plugin, tmp_path, plugin_paths)

    written = (tmp_path / "customtask" / f"{plugin.pluginId}.md").read_text()
    assert "[cmem-plugin-validation](https://pypi.org/project/cmem-plugin-validation/)" in written
    assert "This documentation is based on plugin version 1.3.2." in written
    assert "`cmemc admin workspace python install cmem-plugin-validation`" in written
    # No second person in the note (style guide 3.1).
    assert "you" not in written


@pytest.mark.parametrize(
    "plugin_type, path, expected",
    [
        # a custom workflow task is a task
        ("customtask", "customtask/plugin.md", "This task is part of the"),
        # a transformer is not - the same note serves both plugin types
        ("transformer", "transformer/Extract/plugin.md", "This operator is part of the"),
    ],
)
def test_create_plugin_markdown_names_the_plugin_after_its_type(tmp_path, plugin_type, path, expected):
    plugin = _make_python_plugin(
        "plugin", package_name="cmem-plugin-uuid", package_version="3.1.0",
        plugin_type=plugin_type, main_category="Extract",
    )

    create_plugin_markdown(plugin, tmp_path, {"plugin": path})

    assert expected in (tmp_path / path).read_text()


def test_create_plugin_markdown_writes_no_python_box_for_a_scala_plugin(tmp_path):
    plugin = _make_plugin("regexExtract", plugin_type="transformer", main_category="Extract")
    create_plugin_markdown(plugin, tmp_path, {"regexExtract": "transformer/Extract/regexExtract.md"})

    written = (tmp_path / "transformer" / "Extract" / "regexExtract.md").read_text()
    assert "Python Plugin" not in written
    assert "pypi.org" not in written
