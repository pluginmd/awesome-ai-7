"""Unit tests for catalog schema checks and Markdown sync."""

from __future__ import annotations

import copy
import json
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import catalog  # noqa: E402


def sample_entry(**overrides: object) -> dict:
    entry = {
        "id": "example-project",
        "name": "Example Project",
        "section": "sdks-and-apis",
        "ecosystem": "claude",
        "category": "sdk",
        "url": "https://github.com/example/project",
        "description": "A sufficiently long description of an example catalog entry for tests.",
        "tags": ["example", "tests"],
        "added_date": "2026-12-18",
        "updated_date": "2026-12-18",
        "status": "active",
    }
    entry.update(overrides)
    return entry


def sample_catalog(*entries: dict) -> dict:
    return {"version": 2, "entries": list(entries) or [sample_entry()]}


class SchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        schema = catalog.load_json(catalog.SCHEMA_PATH)
        if not isinstance(schema, dict):
            raise AssertionError("schema must be an object")
        cls.schema = schema

    def errors_for(self, data: dict) -> list[str]:
        return catalog.schema_errors(data, self.schema)

    def test_sample_entry_passes(self) -> None:
        self.assertEqual(self.errors_for(sample_catalog()), [])

    def test_accepts_v2_section_ecosystem_and_category(self) -> None:
        entry = sample_entry(
            section="local-models",
            ecosystem="open-source",
            category="engine",
        )
        self.assertEqual(self.errors_for(sample_catalog(entry)), [])

    def test_accepts_harness_engineering_section(self) -> None:
        entry = sample_entry(
            section="harness-engineering",
            ecosystem="open-source",
            category="engine",
        )
        self.assertEqual(self.errors_for(sample_catalog(entry)), [])

    def test_accepts_every_catalog_section(self) -> None:
        self.assertEqual(len(catalog.SECTIONS), 16)
        for section, _title, _blurb, _icon in catalog.SECTIONS:
            entry = sample_entry(
                id=section,
                section=section,
                ecosystem="open-source",
                category="repo",
                url=f"https://example.com/{section}",
            )
            self.assertEqual(self.errors_for(sample_catalog(entry)), [], section)

    def test_rejects_unknown_property(self) -> None:
        entry = sample_entry(stars=10)
        errors = self.errors_for(sample_catalog(entry))
        self.assertTrue(any("unexpected property" in error for error in errors), errors)

    def test_rejects_missing_section(self) -> None:
        entry = sample_entry()
        del entry["section"]
        errors = self.errors_for(sample_catalog(entry))
        self.assertTrue(any("section" in error for error in errors), errors)

    def test_rejects_bad_section(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(section="claude")))
        self.assertTrue(any("section" in error for error in errors), errors)

    def test_rejects_bad_category(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(category="library")))
        self.assertTrue(any("category" in error for error in errors), errors)

    def test_rejects_old_catalog_version(self) -> None:
        errors = self.errors_for({"version": 1, "entries": [sample_entry()]})
        self.assertTrue(any("version" in error for error in errors), errors)

    def test_rejects_non_https_url(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(url="http://example.com/item")))
        self.assertTrue(any("url" in error for error in errors), errors)

    def test_rejects_bad_date(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(added_date="2026-13-40")))
        self.assertTrue(any("added_date" in error for error in errors), errors)

    def test_rejects_duplicate_tags(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(tags=["api", "api"])))
        self.assertTrue(any("duplicate item" in error for error in errors), errors)


class SemanticTests(unittest.TestCase):
    def test_duplicate_id_and_url(self) -> None:
        first = sample_entry()
        second = sample_entry(id="example-project", url="https://github.com/example/project")
        errors = catalog.semantic_errors(sample_catalog(first, second))
        self.assertTrue(any("duplicate id" in error for error in errors), errors)
        self.assertTrue(any("duplicate URL" in error for error in errors), errors)

    def test_updated_date_before_added_date(self) -> None:
        entry = sample_entry(added_date="2026-12-18", updated_date="2026-12-01")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("earlier than" in error for error in errors), errors)

    def test_repo_url_must_differ_from_url(self) -> None:
        entry = sample_entry(repo_url="https://github.com/example/project")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("repo_url" in error for error in errors), errors)

    def test_rejects_awesome_list_url(self) -> None:
        entry = sample_entry(url="https://github.com/punkpeye/awesome-mcp-servers")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("awesome-* list" in error for error in errors), errors)

    def test_rejects_awesome_list_repo_url(self) -> None:
        entry = sample_entry(repo_url="https://github.com/hesreallyhim/awesome-claude-code")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("repo_url: meta awesome-* list" in error for error in errors), errors)

    def test_rejects_awesome_list_org_segment(self) -> None:
        entry = sample_entry(url="https://github.com/Awesome-Lists/some-project")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("awesome-* list" in error for error in errors), errors)

    def test_allows_name_that_contains_awesome(self) -> None:
        entry = sample_entry(url="https://github.com/example/my-awesome-tool")
        self.assertEqual(catalog.semantic_errors(sample_catalog(entry)), [])

    def test_changelog_must_cover_entry_dates(self) -> None:
        data = sample_catalog(sample_entry(updated_date="2026-12-19"))
        errors = catalog.changelog_errors(data, "# Changelog\n\n## 2026-12-18\n\n- Seed\n")
        self.assertTrue(any("2026-12-19" in error for error in errors), errors)


def section_icon(section: str) -> str:
    for key, _title, _blurb, icon in catalog.SECTIONS:
        if key == section:
            return icon
    raise AssertionError(f"unknown section {section}")


def section_heading(section: str, title: str) -> str:
    return f"## {section_icon(section)} {title}"


class RenderTests(unittest.TestCase):
    def test_render_orders_sections_and_keeps_catalog_order(self) -> None:
        data = sample_catalog(
            sample_entry(
                id="mcp-one",
                name="MCP One",
                section="mcps",
                category="mcp",
                url="https://example.com/mcp",
            ),
            sample_entry(
                id="zeta",
                name="Zeta",
                section="local-models",
                category="engine",
                ecosystem="open-source",
                url="https://example.com/zeta",
            ),
            sample_entry(
                id="alpha",
                name="Alpha",
                section="local-models",
                category="cli",
                ecosystem="open-source",
                url="https://example.com/alpha",
            ),
        )
        first = catalog.render_readme(data)
        second = catalog.render_readme(data)
        self.assertEqual(first, second)
        self.assertLess(
            first.index(section_heading("local-models", "Local Models & Inference")),
            first.index(section_heading("mcps", "MCPs & Protocol Tools")),
        )
        self.assertLess(first.index("Zeta"), first.index("Alpha"))
        self.assertLess(first.index("(#local-models)"), first.index("## 🧠 Local Models & Inference"))
        self.assertIn(
            '<a id="local-models"></a>\n\n## 🧠 Local Models & Inference',
            first,
        )
        self.assertIn("**[Zeta](https://example.com/zeta)**", first)
        self.assertNotIn("scripts/generate.py", first)
        self.assertNotIn("scripts/validate.py", first)
        self.assertNotIn("Maintain the index", first)
        self.assertTrue(first.endswith("\n"))

    def test_render_places_harness_engineering_with_agent_sections(self) -> None:
        data = sample_catalog(
            sample_entry(
                id="coder",
                name="Coder",
                section="coding-agents",
                category="cli",
                url="https://example.com/coder",
            ),
            sample_entry(
                id="skill",
                name="Skill",
                section="skills-and-plugins",
                category="skill",
                url="https://example.com/skill",
            ),
            sample_entry(
                id="framework",
                name="Framework",
                section="agent-frameworks",
                category="framework",
                url="https://example.com/framework",
            ),
            sample_entry(
                id="harness",
                name="Harness",
                section="harness-engineering",
                category="engine",
                ecosystem="open-source",
                url="https://example.com/harness",
            ),
        )
        rendered = catalog.render_readme(data)
        coding = rendered.index(section_heading("coding-agents", "Coding Agents & AI IDEs"))
        harness = rendered.index(section_heading("harness-engineering", "Harness Engineering"))
        skills = rendered.index(section_heading("skills-and-plugins", "Skills & Plugins"))
        frameworks = rendered.index(
            section_heading("agent-frameworks", "Agent Frameworks & Orchestration")
        )
        self.assertLess(coding, harness)
        self.assertLess(harness, skills)
        self.assertLess(skills, frameworks)

    def test_render_uses_sixteen_section_order_and_titles(self) -> None:
        expected = [
            ("local-models", "Local Models & Inference"),
            ("mcps", "MCPs & Protocol Tools"),
            ("coding-agents", "Coding Agents & AI IDEs"),
            ("harness-engineering", "Harness Engineering"),
            ("agentic-tooling", "Agentic Tooling & Memory"),
            ("skills-and-plugins", "Skills & Plugins"),
            ("sdks-and-apis", "SDKs & APIs"),
            ("agent-frameworks", "Agent Frameworks & Orchestration"),
            ("rag-and-knowledge", "RAG, Vector DBs & Knowledge"),
            ("ontologies-formal-verification", "Ontologies & Formal Verification"),
            ("evals-and-observability", "Evals & Observability"),
            ("system-design-and-architecture", "System Design & AI Architecture"),
            ("training-and-fine-tuning", "Training, Fine-Tuning & Data"),
            ("training-data-and-pipelines", "Training Data & Dataset Pipelines"),
            ("multimodal-and-generative", "Multimodal, Voice & Media"),
            ("apps-and-workflows", "AI Apps, Chat UIs & Workflows"),
        ]
        entries = [
            sample_entry(
                id=section,
                name=title,
                section=section,
                category="repo",
                ecosystem="open-source",
                url=f"https://example.com/{section}",
            )
            for section, title in expected
        ]
        rendered = catalog.render_readme(sample_catalog(*entries))
        positions = [
            rendered.index(section_heading(section, title)) for section, title in expected
        ]
        self.assertEqual(positions, sorted(positions))
        for section, title in expected:
            icon = section_icon(section)
            self.assertIn(f"| {icon} [{title}](#{section}) | 1 |", rendered)
            self.assertIn(f'<a id="{section}"></a>\n\n## {icon} {title}', rendered)
        self.assertNotIn("scripts/generate.py", rendered)
        self.assertIn("[Contributing](CONTRIBUTING.md)", rendered)
        self.assertIn(
            '<a id="harness-engineering"></a>\n\n## 🛠️ Harness Engineering',
            rendered,
        )
        self.assertIn("| 🛠️ [Harness Engineering](#harness-engineering) | 1 |", rendered)
        self.assertIn(
            "Sandboxes, agent loops, computer-use runtimes, and durable execution for agents.",
            rendered,
        )
        self.assertNotIn("scripts/generate.py", rendered)

    def test_repository_catalog_passes(self) -> None:
        problems = catalog.validate_repository()
        self.assertEqual(problems, [], "\n".join(problems))

    def test_sync_detects_readme_drift(self) -> None:
        original = catalog.README_PATH.read_text(encoding="utf-8")
        try:
            catalog.README_PATH.write_text(original + "\nextra\n", encoding="utf-8")
            problems = catalog.sync_errors(catalog.load_json(catalog.CATALOG_PATH))
            self.assertTrue(any("README.md" in problem for problem in problems), problems)
        finally:
            catalog.README_PATH.write_text(original, encoding="utf-8")

    def test_sync_rejects_stale_docs(self) -> None:
        catalog.DOCS_DIR.mkdir(exist_ok=True)
        stray = catalog.DOCS_DIR / "claude.md"
        stray.write_text("# stale\n", encoding="utf-8")
        try:
            problems = catalog.sync_errors(catalog.load_json(catalog.CATALOG_PATH))
            self.assertTrue(any("docs/claude.md" in problem for problem in problems), problems)
        finally:
            stray.unlink()
            if not any(catalog.DOCS_DIR.iterdir()):
                catalog.DOCS_DIR.rmdir()

    def test_format_entry_bolds_the_project_link(self) -> None:
        active = catalog.format_entry(sample_entry())
        self.assertTrue(active.startswith("- **[Example Project](https://github.com/example/project)**"))
        self.assertIn("(`example`, `tests`)", active)
        self.assertNotIn("[active]", active)

        beta = catalog.format_entry(
            sample_entry(
                name="Beta Tool",
                url="https://example.com/beta",
                repo_url="https://github.com/example/beta",
                status="beta",
            )
        )
        self.assertIn("**[Beta Tool](https://example.com/beta)**", beta)
        self.assertIn("([repo](https://github.com/example/beta))", beta)
        self.assertIn("[beta]", beta)

    def test_render_includes_visual_directory_chrome(self) -> None:
        data = sample_catalog(
            sample_entry(
                id="local",
                name="Local Runtime",
                section="local-models",
                category="engine",
                ecosystem="open-source",
                url="https://example.com/local",
                added_date="2026-12-18",
                updated_date="2026-12-19",
            ),
            sample_entry(
                id="claude-sdk",
                name="Claude SDK",
                section="sdks-and-apis",
                category="sdk",
                ecosystem="claude",
                url="https://example.com/claude-sdk",
            ),
        )
        rendered = catalog.render_readme(data)
        self.assertTrue(rendered.startswith('<a id="top"></a>\n'))
        self.assertIn('<div align="center">', rendered)
        self.assertIn(
            '<img alt="Awesome AI" src="assets/banner.jpg" width="100%">',
            rendered,
        )
        self.assertTrue(
            rendered.startswith(
                '<a id="top"></a>\n\n'
                '<div align="center">\n\n'
                '<img alt="Awesome AI" src="assets/banner.jpg" width="100%">\n'
            )
        )
        self.assertNotIn("banner-dark.svg", rendered)
        self.assertNotIn("banner-light.svg", rendered)
        self.assertNotIn("<h1>", rendered)
        self.assertIn("<picture>", rendered)
        self.assertIn("https://awesome.re/badge-flat2.svg", rendered)
        self.assertIn("https://awesome.re", rendered)
        self.assertIn("style=flat-square", rendered)
        self.assertIn("2%20entries", rendered)
        self.assertIn("2%20sections", rendered)
        self.assertIn(
            "https://img.shields.io/github/actions/workflow/status/will-garrett/awesome-ai/validate.yml",
            rendered,
        )
        self.assertIn(
            "https://github.com/will-garrett/awesome-ai/actions/workflows/validate.yml",
            rendered,
        )
        self.assertIn("2026--12--19", rendered)
        self.assertIn('<a id="explore"></a>', rendered)
        self.assertIn("## 🧭 Explore by Category", rendered)
        self.assertIn('<a id="architecture"></a>', rendered)
        self.assertIn("## 🗺️ AI Stack Map", rendered)
        self.assertNotIn("```mermaid", rendered)
        self.assertNotIn("flowchart TB", rendered)
        self.assertIn(
            '<source media="(prefers-color-scheme: dark)" srcset="assets/stack-map-dark.svg">',
            rendered,
        )
        self.assertIn(
            '<source media="(prefers-color-scheme: light)" srcset="assets/stack-map-light.svg">',
            rendered,
        )
        self.assertIn(
            '<img alt="AI Stack Map: Models &amp; Data to Protocols &amp; Extensions to Agents &amp; Coding to Knowledge &amp; Production" src="assets/stack-map-light.svg" width="100%">',
            rendered,
        )
        self.assertIn("Models &amp; Data", rendered)
        self.assertIn("Protocols &amp; Extensions", rendered)
        self.assertIn("Agents &amp; Coding", rendered)
        self.assertIn("Knowledge &amp; Production", rendered)
        self.assertIn('<a id="breakdown"></a>', rendered)
        self.assertIn("## 📊 Catalog Breakdown", rendered)
        self.assertIn("Open Source", rendered)
        self.assertIn("Claude", rendered)
        self.assertIn("█", rendered)
        self.assertIn('<p align="right"><a href="#top">↑ Back to top</a></p>', rendered)
        self.assertIn("[Explore](#explore)", rendered)
        self.assertIn("[Stack map](#architecture)", rendered)
        self.assertIn("[Breakdown](#breakdown)", rendered)

    def test_every_section_has_a_distinct_icon(self) -> None:
        icons = [icon for _key, _title, _blurb, icon in catalog.SECTIONS]
        self.assertEqual(len(icons), 16)
        self.assertEqual(len(set(icons)), 16)
        self.assertTrue(all(icon.strip() for icon in icons))

    def test_banner_jpg_asset_exists(self) -> None:
        path = catalog.BANNER_JPG
        self.assertTrue(path.is_file(), path)
        self.assertGreater(path.stat().st_size, 1024)
        header = path.read_bytes()[:3]
        self.assertEqual(header, b"\xff\xd8\xff")

    def test_stack_map_svgs_are_generated_left_to_right(self) -> None:
        data = catalog.load_json(catalog.CATALOG_PATH)
        self.assertIsInstance(data, dict)
        dark = catalog.render_stack_map(data, "dark")
        light = catalog.render_stack_map(data, "light")
        self.assertEqual(dark, catalog.render_stack_map(data, "dark"))
        self.assertEqual(light, catalog.render_stack_map(data, "light"))
        self.assertNotEqual(dark, light)

        dark_root = ET.fromstring(dark)
        light_root = ET.fromstring(light)
        self.assertTrue(dark_root.tag.endswith("svg"))
        self.assertTrue(light_root.tag.endswith("svg"))
        self.assertEqual(dark_root.attrib.get("viewBox", "").split()[0:3], ["0", "0", "1200"])
        self.assertEqual(light_root.attrib.get("viewBox", "").split()[0:3], ["0", "0", "1200"])

        for svg in (dark, light):
            self.assertIn("Models &amp; Data", svg)
            self.assertIn("Protocols &amp; Extensions", svg)
            self.assertIn("Agents &amp; Coding", svg)
            self.assertIn("Knowledge &amp; Production", svg)
            self.assertLess(svg.index("Models &amp; Data"), svg.index("Protocols &amp; Extensions"))
            self.assertLess(
                svg.index("Protocols &amp; Extensions"),
                svg.index("Agents &amp; Coding"),
            )
            self.assertLess(
                svg.index("Agents &amp; Coding"),
                svg.index("Knowledge &amp; Production"),
            )
            self.assertIn("Local Models", svg)
            self.assertIn("SDKs &amp; APIs", svg)
            self.assertIn("Ontologies &amp; Verification", svg)
            self.assertNotIn("@import", svg)
            self.assertNotIn("fonts.googleapis", svg)
            self.assertNotIn("<script", svg.lower())
            self.assertIn("#07111F" if svg is dark else "#F8FBFF", svg)
            self.assertIn(catalog.SVG_FONT, svg)

        grouped = catalog._by_section(data["entries"])
        self.assertIn(f">{len(grouped['local-models'])}</text>", dark)
        self.assertIn(f">{len(grouped['mcps'])}</text>", light)

        for path, expected in (
            (catalog.STACK_MAP_DARK, dark),
            (catalog.STACK_MAP_LIGHT, light),
        ):
            self.assertTrue(path.is_file(), path)
            self.assertEqual(path.read_text(encoding="utf-8"), expected)

    def test_stack_map_grows_when_a_section_is_added(self) -> None:
        data = sample_catalog(sample_entry())
        original_layers = list(catalog.STACK_LAYERS)
        original_sections = list(catalog.SECTIONS)
        baseline = ET.fromstring(catalog.render_stack_map(data, "light"))
        baseline_height = int(baseline.attrib["viewBox"].split()[3])

        catalog.SECTIONS = original_sections + [
            (
                "example-extra-section",
                "Example Extra Section",
                "A placeholder section used to prove the stack map grows.",
                "✨",
            )
        ]
        try:
            svg = catalog.render_stack_map(data, "dark")
            root = ET.fromstring(svg)
            self.assertIn("Example Extra Section", svg)
            self.assertGreater(int(root.attrib["viewBox"].split()[3]), baseline_height)
        finally:
            catalog.SECTIONS = original_sections

        catalog.STACK_LAYERS = original_layers[:-1] + [
            (
                "production",
                "Knowledge & Production",
                original_layers[-1][2] + [("example-extra-section", "Extra")],
            )
        ]
        try:
            taller = catalog.render_stack_map(data, "light")
            taller_root = ET.fromstring(taller)
            self.assertIn("Extra", taller)
            self.assertGreater(int(taller_root.attrib["viewBox"].split()[3]), baseline_height)
        finally:
            catalog.STACK_LAYERS = original_layers

    def test_sync_detects_stack_map_drift(self) -> None:
        original = catalog.STACK_MAP_DARK.read_text(encoding="utf-8")
        try:
            catalog.STACK_MAP_DARK.write_text(original + "\n", encoding="utf-8")
            problems = catalog.sync_errors(catalog.load_json(catalog.CATALOG_PATH))
            self.assertTrue(
                any("stack-map-dark.svg" in problem for problem in problems),
                problems,
            )
        finally:
            catalog.STACK_MAP_DARK.write_text(original, encoding="utf-8")

    def test_generated_readme_stays_human_facing(self) -> None:
        readme = catalog.README_PATH.read_text(encoding="utf-8")
        forbidden = [
            "scripts/generate.py",
            "scripts/validate.py",
            "python3 scripts/",
            "python scripts/",
            "data/catalog.json",
            "Maintain the index",
            "Do not edit",
            "agent instruction",
        ]
        for phrase in forbidden:
            self.assertNotIn(phrase, readme)
        self.assertNotIn("```mermaid", readme)
        self.assertNotIn("flowchart TB", readme)
        self.assertIn('src="assets/banner.jpg"', readme)
        self.assertIn('alt="Awesome AI"', readme)
        self.assertIn('srcset="assets/stack-map-dark.svg"', readme)
        self.assertIn('srcset="assets/stack-map-light.svg"', readme)
        self.assertIn('src="assets/stack-map-light.svg"', readme)
        for key, title, _blurb, icon in catalog.SECTIONS:
            self.assertIn(f'<a id="{key}"></a>', readme)
            self.assertIn(f"## {icon} {title}", readme)
        self.assertTrue(catalog.BANNER_JPG.is_file())
        self.assertTrue(catalog.STACK_MAP_DARK.is_file())
        self.assertTrue(catalog.STACK_MAP_LIGHT.is_file())


class CopySafetyTests(unittest.TestCase):
    def test_schema_round_trip_does_not_mutate_sample(self) -> None:
        data = sample_catalog()
        snapshot = copy.deepcopy(data)
        schema = catalog.load_json(catalog.SCHEMA_PATH)
        self.assertIsInstance(schema, dict)
        catalog.schema_errors(data, schema)
        self.assertEqual(data, snapshot)
        json.dumps(data)


if __name__ == "__main__":
    unittest.main()
