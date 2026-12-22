"""Load, validate, and render the awesome-ai catalog.

The catalog file is the source of truth. README.md and the stack-map SVGs
are generated from it. Validation uses a JSON Schema subset implemented in
the standard library: type, enum, const, required, properties,
additionalProperties, items, min/max length, min/max items, uniqueItems,
pattern, format (date, uri), and local $ref.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlparse
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "data" / "catalog.json"
SCHEMA_PATH = ROOT / "data" / "catalog.schema.json"
README_PATH = ROOT / "README.md"
CHANGELOG_PATH = ROOT / "CHANGELOG.md"
DOCS_DIR = ROOT / "docs"

# Section id, heading, one-line blurb, and icon. Order here is the directory order.
SECTIONS: list[tuple[str, str, str, str]] = [
    (
        "local-models",
        "Local Models & Inference",
        "Runtimes and engines for running, serving, and fine-tuning models on your own hardware.",
        "🧠",
    ),
    (
        "mcps",
        "MCPs & Protocol Tools",
        "The Model Context Protocol specification, official SDKs, and servers that expose tools to hosts.",
        "🔌",
    ),
    (
        "coding-agents",
        "Coding Agents & AI IDEs",
        "Terminal and editor products for writing, reviewing, and shipping code with a model.",
        "💻",
    ),
    (
        "harness-engineering",
        "Harness Engineering",
        "Sandboxes, agent loops, computer-use runtimes, and durable execution for agents.",
        "🛠️",
    ),
    (
        "agentic-tooling",
        "Agentic Tooling & Memory",
        "Memory, search, browsers, and tools that agents use while they work.",
        "🧰",
    ),
    (
        "skills-and-plugins",
        "Skills & Plugins",
        "Portable skills, plugin marketplaces, and project instruction files.",
        "🧩",
    ),
    (
        "sdks-and-apis",
        "SDKs & APIs",
        "Client libraries, HTTP APIs, and gateways for calling models.",
        "📦",
    ),
    (
        "agent-frameworks",
        "Agent Frameworks & Orchestration",
        "Libraries for tools, handoffs, workflows, and multi-step orchestration.",
        "🕸️",
    ),
    (
        "rag-and-knowledge",
        "RAG, Vector DBs & Knowledge",
        "Vector databases, retrieval pipelines, and document parsing for grounded answers.",
        "📚",
    ),
    (
        "ontologies-formal-verification",
        "Ontologies & Formal Verification",
        "Ontology engines, semantic knowledge graphs, and theorem provers that give AI systems structured, checkable knowledge.",
        "🧮",
    ),
    (
        "evals-and-observability",
        "Evals & Observability",
        "Tracing, evaluation, scoring, and memory for systems running in production.",
        "📈",
    ),
    (
        "system-design-and-architecture",
        "System Design & AI Architecture",
        "Courses, primers, and infrastructure for designing and serving AI systems.",
        "🏗️",
    ),
    (
        "training-and-fine-tuning",
        "Training, Fine-Tuning & Data",
        "Frameworks and recipes for pre-training, fine-tuning, and post-training models.",
        "🎯",
    ),
    (
        "training-data-and-pipelines",
        "Training Data & Dataset Pipelines",
        "Curation, labeling, synthetic data, and pipelines that prepare training sets.",
        "🗂️",
    ),
    (
        "multimodal-and-generative",
        "Multimodal, Voice & Media",
        "Speech, vision, image, video, music, and 3D generation models and tools.",
        "🎨",
    ),
    (
        "apps-and-workflows",
        "AI Apps, Chat UIs & Workflows",
        "Chat interfaces, app builders, and workflow platforms for using models.",
        "💬",
    ),
]

REPO_SLUG = "will-garrett/awesome-ai"
WORKFLOW_FILE = "validate.yml"
BANNER_JPG = ROOT / "assets" / "banner.jpg"
STACK_MAP_DARK = ROOT / "assets" / "stack-map-dark.svg"
STACK_MAP_LIGHT = ROOT / "assets" / "stack-map-light.svg"
SVG_FONT = (
    "ui-sans-serif, system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif"
)

ECOSYSTEM_LABELS: list[tuple[str, str]] = [
    ("open-source", "Open Source"),
    ("cross-ecosystem", "Cross-Ecosystem"),
    ("claude", "Claude"),
    ("openai", "OpenAI"),
    ("grok-build", "Grok Build"),
]

# Left-to-right stack order used by the generated stack-map SVGs.
# Node ids may be catalog section ids, or the short keys in STACK_NODE_SECTIONS.
STACK_LAYERS: list[tuple[str, str, list[tuple[str, str]]]] = [
    (
        "models",
        "Models & Data",
        [
            ("localModels", "Local Models"),
            ("training", "Training"),
            ("datasets", "Datasets"),
            ("multimodal", "Multimodal"),
        ],
    ),
    (
        "protocols",
        "Protocols & Extensions",
        [
            ("mcps", "MCPs"),
            ("skills", "Skills"),
            ("sdks", "SDKs & APIs"),
        ],
    ),
    (
        "agents",
        "Agents & Coding",
        [
            ("codingAgents", "Coding Agents"),
            ("harness", "Harness"),
            ("agenticTools", "Agentic Tooling"),
            ("frameworks", "Frameworks"),
        ],
    ),
    (
        "production",
        "Knowledge & Production",
        [
            ("rag", "RAG"),
            ("ontologies-formal-verification", "Ontologies & Verification"),
            ("evals", "Evals"),
            ("systemDesign", "System Design"),
            ("apps", "Apps"),
        ],
    ),
]

STACK_NODE_SECTIONS: dict[str, str] = {
    "localModels": "local-models",
    "training": "training-and-fine-tuning",
    "datasets": "training-data-and-pipelines",
    "multimodal": "multimodal-and-generative",
    "codingAgents": "coding-agents",
    "harness": "harness-engineering",
    "agenticTools": "agentic-tooling",
    "frameworks": "agent-frameworks",
    "mcps": "mcps",
    "skills": "skills-and-plugins",
    "sdks": "sdks-and-apis",
    "rag": "rag-and-knowledge",
    "evals": "evals-and-observability",
    "systemDesign": "system-design-and-architecture",
    "apps": "apps-and-workflows",
}

STACK_MAP_THEMES: dict[str, dict[str, object]] = {
    "dark": {
        "bg": ("#07111F", "#0C1A2E", "#10243A"),
        "grid": "#1E3A5F",
        "grid_opacity": "0.45",
        "card": "#0E1C30",
        "card_stroke": "#1E3A5F",
        "row": "#13283F",
        "row_stroke": "#234066",
        "title": "#F8FAFC",
        "label": "#E2E8F0",
        "badge_bg": "#1E3A5F",
        "badge_fg": "#7DD3FC",
        "chevron": "#60A5FA",
        "accents": ("#5EEAD4", "#60A5FA", "#A78BFA", "#7DD3FC"),
        "bar": ("#5EEAD4", "#60A5FA", "#A78BFA"),
    },
    "light": {
        "bg": ("#F8FBFF", "#EEF4FB", "#E6EEF8"),
        "grid": "#C5D4E8",
        "grid_opacity": "0.7",
        "card": "#FFFFFF",
        "card_stroke": "#C5D4E8",
        "row": "#EEF4FB",
        "row_stroke": "#D5E2F0",
        "title": "#0F172A",
        "label": "#1E293B",
        "badge_bg": "#DBEAFE",
        "badge_fg": "#1D4ED8",
        "chevron": "#2563EB",
        "accents": ("#0F766E", "#2563EB", "#7C3AED", "#1D4ED8"),
        "bar": ("#0F766E", "#2563EB", "#7C3AED"),
    },
}

ANNOTATIONS = {"$schema", "$id", "title", "description", "$comment"}
SCHEMA_KEYWORDS = ANNOTATIONS | {
    "$ref",
    "$defs",
    "type",
    "enum",
    "const",
    "required",
    "properties",
    "additionalProperties",
    "items",
    "minLength",
    "maxLength",
    "minItems",
    "maxItems",
    "uniqueItems",
    "pattern",
    "format",
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CHANGELOG_HEADING_RE = re.compile(r"^## (\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE)


class SchemaError(Exception):
    """The schema document uses a keyword this validator does not implement."""


def load_json(path: Path) -> object:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def _pointer(path: str) -> str:
    return path or "$"


def _resolve_ref(ref: str, root_schema: dict) -> dict:
    if not ref.startswith("#/"):
        raise SchemaError(f"only local $ref pointers are supported, got {ref}")
    node: object = root_schema
    for raw_part in ref[2:].split("/"):
        part = raw_part.replace("~1", "/").replace("~0", "~")
        if not isinstance(node, dict) or part not in node:
            raise SchemaError(f"unresolvable $ref {ref}")
        node = node[part]
    if not isinstance(node, dict):
        raise SchemaError(f"$ref {ref} did not resolve to an object schema")
    return node


def _type_ok(instance: object, expected: str) -> bool:
    if expected == "object":
        return isinstance(instance, dict)
    if expected == "array":
        return isinstance(instance, list)
    if expected == "string":
        return isinstance(instance, str)
    if expected == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if expected == "boolean":
        return isinstance(instance, bool)
    if expected == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    if expected == "null":
        return instance is None
    raise SchemaError(f"unsupported type keyword {expected!r}")


def _format_ok(instance: str, fmt: str) -> bool:
    if fmt == "date":
        if DATE_RE.fullmatch(instance) is None:
            return False
        try:
            date.fromisoformat(instance)
        except ValueError:
            return False
        return True
    if fmt == "uri":
        parsed = urlparse(instance)
        return parsed.scheme == "https" and bool(parsed.netloc)
    raise SchemaError(f"unsupported format keyword {fmt!r}")


def schema_errors(instance: object, schema: dict, root_schema: dict | None = None, path: str = "") -> list[str]:
    """Return human-readable errors. An empty list means the instance is valid."""
    root = schema if root_schema is None else root_schema
    unknown = set(schema) - SCHEMA_KEYWORDS
    if unknown:
        raise SchemaError(
            "schema contains keywords this validator does not implement: "
            + ", ".join(sorted(unknown))
        )
    if "$ref" in schema:
        extras = set(schema) - {"$ref"} - ANNOTATIONS
        if extras:
            raise SchemaError(f"$ref at {path or '$'} is combined with {sorted(extras)}")
        return schema_errors(instance, _resolve_ref(schema["$ref"], root), root, path)

    errors: list[str] = []
    where = _pointer(path)

    if "type" in schema and not _type_ok(instance, schema["type"]):
        errors.append(f"{where}: expected {schema['type']}, got {type(instance).__name__}")
        return errors

    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{where}: {instance!r} is not one of {schema['enum']}")

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{where}: expected {schema['const']!r}, got {instance!r}")

    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{where}: shorter than {schema['minLength']} characters")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{where}: longer than {schema['maxLength']} characters")
        # JSON Schema patterns are not implicitly anchored to the whole string.
        # Patterns in this repo include ^ and $ when they need a full match.
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            errors.append(f"{where}: does not match {schema['pattern']}")
        if "format" in schema and not _format_ok(instance, schema["format"]):
            errors.append(f"{where}: is not a valid {schema['format']}")

    if isinstance(instance, dict):
        properties: dict = schema.get("properties", {})
        required = schema.get("required", [])
        for key in required:
            if key not in instance:
                errors.append(f"{where}: missing required property {key!r}")
        additional = schema.get("additionalProperties", True)
        for key, value in instance.items():
            child = f"{path}.{key}" if path else key
            if key in properties:
                errors.extend(schema_errors(value, properties[key], root, child))
            elif additional is False:
                errors.append(f"{where}: unexpected property {key!r}")
            elif isinstance(additional, dict):
                errors.extend(schema_errors(value, additional, root, child))

    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{where}: fewer than {schema['minItems']} items")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{where}: more than {schema['maxItems']} items")
        if schema.get("uniqueItems"):
            seen: list[str] = []
            for item in instance:
                marker = json.dumps(item, sort_keys=True, ensure_ascii=False)
                if marker in seen:
                    errors.append(f"{where}: duplicate item {item!r}")
                    break
                seen.append(marker)
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(instance):
                errors.extend(schema_errors(item, item_schema, root, f"{path}[{index}]"))

    return errors


def _parse_date(value: str) -> date | None:
    if DATE_RE.fullmatch(value) is None:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def semantic_errors(data: object) -> list[str]:
    """Catalog rules that sit beside the JSON Schema."""
    if not isinstance(data, dict):
        return ["$: catalog must be a JSON object"]
    entries = data.get("entries")
    if not isinstance(entries, list):
        return ["$.entries: expected an array"]

    errors: list[str] = []
    seen_ids: dict[str, int] = {}
    seen_urls: dict[str, str] = {}

    for index, entry in enumerate(entries):
        where = f"$.entries[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{where}: expected an object")
            continue
        entry_id = entry.get("id")
        if isinstance(entry_id, str):
            if entry_id in seen_ids:
                errors.append(
                    f"{where}.id: duplicate id {entry_id!r} (also at $.entries[{seen_ids[entry_id]}])"
                )
            else:
                seen_ids[entry_id] = index

        url = entry.get("url")
        if isinstance(url, str):
            normalized = url.rstrip("/")
            if normalized in seen_urls:
                errors.append(
                    f"{where}.url: duplicate URL {url} (also used by {seen_urls[normalized]})"
                )
            else:
                seen_urls[normalized] = str(entry_id)
            if any(char.isspace() for char in url) or ")" in url:
                errors.append(f"{where}.url: URL cannot contain whitespace or ')'")
            if _is_meta_awesome_list(url):
                errors.append(f"{where}.url: meta awesome-* list URLs are not allowed ({url})")

        repo_url = entry.get("repo_url")
        if isinstance(repo_url, str) and isinstance(url, str) and repo_url.rstrip("/") == url.rstrip("/"):
            errors.append(f"{where}.repo_url: omit repo_url when it repeats url")
        if isinstance(repo_url, str) and _is_meta_awesome_list(repo_url):
            errors.append(
                f"{where}.repo_url: meta awesome-* list URLs are not allowed ({repo_url})"
            )

        name = entry.get("name")
        if isinstance(name, str) and ("[" in name or "]" in name or name != name.strip()):
            errors.append(f"{where}.name: must be trimmed and must not contain brackets")

        description = entry.get("description")
        if isinstance(description, str):
            if description != description.strip() or "\n" in description or "\r" in description:
                errors.append(f"{where}.description: must be a single trimmed line")

        added = entry.get("added_date")
        updated = entry.get("updated_date")
        if isinstance(added, str) and isinstance(updated, str):
            added_date = _parse_date(added)
            updated_date = _parse_date(updated)
            if added_date and updated_date and updated_date < added_date:
                errors.append(f"{where}: updated_date {updated} is earlier than added_date {added}")

    return errors


def changelog_errors(data: object, changelog_text: str) -> list[str]:
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        return []
    headings = set(CHANGELOG_HEADING_RE.findall(changelog_text))
    missing: set[str] = set()
    for entry in data["entries"]:
        if not isinstance(entry, dict):
            continue
        for field in ("added_date", "updated_date"):
            value = entry.get(field)
            if isinstance(value, str) and value not in headings:
                missing.add(value)
    if not missing:
        return []
    dates = ", ".join(sorted(missing))
    return [
        "CHANGELOG.md: missing heading(s) for catalog date(s) "
        f"{dates}. Add a section '## YYYY-MM-DD' for each added_date and updated_date."
    ]


def _is_meta_awesome_list(url: str) -> bool:
    """True when a URL path segment names an awesome-* list.

    A segment such as ``awesome-mcp-servers`` is a list-of-lists. A name that
    merely contains the word, such as ``my-awesome-tool``, is left alone.
    """
    path = unquote(urlparse(url).path)
    return any(segment.lower().startswith("awesome-") for segment in path.split("/") if segment)


def _status_badge(status: str) -> str:
    if status == "active":
        return ""
    return f" [{status}]"


def format_entry(entry: dict) -> str:
    repo = ""
    if entry.get("repo_url"):
        repo = f" ([repo]({entry['repo_url']}))"
    tags = ", ".join(f"`{tag}`" for tag in entry["tags"])
    badge = _status_badge(entry["status"])
    return f"- **[{entry['name']}]({entry['url']})**{repo}{badge} - {entry['description']} ({tags})"


def _by_section(entries: list[dict]) -> dict[str, list[dict]]:
    """Group entries by section, preserving catalog order within each section."""
    grouped: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        grouped[entry["section"]].append(entry)
    return grouped


def _shields_escape(value: str) -> str:
    return value.replace("-", "--").replace("_", "__").replace(" ", "%20")


def _latest_catalog_date(entries: list[dict]) -> str:
    dates = [
        value
        for entry in entries
        for value in (entry.get("added_date"), entry.get("updated_date"))
        if isinstance(value, str) and DATE_RE.fullmatch(value)
    ]
    return max(dates) if dates else ""


def _progress_bar(count: int, total: int, width: int = 12) -> str:
    if total <= 0 or width <= 0:
        return "░" * max(width, 0)
    filled = round((count / total) * width)
    if count > 0 and filled == 0:
        filled = 1
    filled = min(width, max(0, filled))
    return ("█" * filled) + ("░" * (width - filled))


def _present_sections(grouped: dict[str, list[dict]]) -> list[tuple[str, str, str, str]]:
    known = {key for key, _title, _blurb, _icon in SECTIONS}
    present = [
        (key, title, blurb, icon) for key, title, blurb, icon in SECTIONS if grouped.get(key)
    ]
    # A section value outside the known set still renders, after the known ones,
    # so a catalog edit cannot disappear from the page.
    for key in grouped:
        if key not in known:
            present.append((key, key, "", "•"))
    return present


def _hero_lines(entries: list[dict], section_count: int) -> list[str]:
    latest = _latest_catalog_date(entries)
    workflow_badge = (
        "https://img.shields.io/github/actions/workflow/status/"
        f"{REPO_SLUG}/{WORKFLOW_FILE}?branch=master&style=flat-square"
    )
    workflow_page = f"https://github.com/{REPO_SLUG}/actions/workflows/{WORKFLOW_FILE}"
    entries_badge = (
        "https://img.shields.io/badge/"
        f"{_shields_escape(f'{len(entries)} entries')}-2563EB?style=flat-square"
    )
    sections_badge = (
        "https://img.shields.io/badge/"
        f"{_shields_escape(f'{section_count} sections')}-0F766E?style=flat-square"
    )
    updated_badge = (
        "https://img.shields.io/badge/"
        f"updated-{_shields_escape(latest)}-334155?style=flat-square"
        if latest
        else "https://img.shields.io/badge/updated-unknown-334155?style=flat-square"
    )
    return [
        '<a id="top"></a>',
        "",
        '<div align="center">',
        "",
        '<img alt="Awesome AI" src="assets/banner.jpg" width="100%">',
        "",
        "[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)",
        f"[![Entries]({entries_badge})](#explore)",
        f"[![Sections]({sections_badge})](#explore)",
        f"[![Validate]({workflow_badge})]({workflow_page})",
        f"[![Updated]({updated_badge})](#breakdown)",
        "",
        "A curated directory of AI engineering tools, organized by what they are for. Each link goes to the project itself.",
        "",
        "[Explore](#explore) · [Stack map](#architecture) · [Breakdown](#breakdown) · [Contributing](CONTRIBUTING.md)",
        "",
        "</div>",
        "",
    ]


def _explore_lines(present: list[tuple[str, str, str, str]], grouped: dict[str, list[dict]]) -> list[str]:
    lines = [
        '<a id="explore"></a>',
        "",
        "## 🧭 Explore by Category",
        "",
        "| Category | Entries | Focus |",
        "| --- | ---: | --- |",
    ]
    for key, title, blurb, icon in present:
        focus = blurb or title
        lines.append(f"| {icon} [{title}](#{key}) | {len(grouped[key])} | {focus} |")
    lines.extend(["", '<p align="right"><a href="#top">↑ Back to top</a></p>', ""])
    return lines


def _xml_text(value: str) -> str:
    return xml_escape(value, {'"': "&quot;", "'": "&apos;"})


def _stack_section_id(node_id: str) -> str:
    known = {key for key, _title, _blurb, _icon in SECTIONS}
    if node_id in known:
        return node_id
    return STACK_NODE_SECTIONS.get(node_id, node_id)


def _stack_map_layers(grouped: dict[str, list[dict]]) -> list[tuple[str, str, list[tuple[str, int]]]]:
    """Resolve STACK_LAYERS into labeled rows with live catalog counts."""
    known = {key for key, _title, _blurb, _icon in SECTIONS}
    mapped: set[str] = set()
    layers: list[tuple[str, str, list[tuple[str, int]]]] = []
    for layer_id, layer_title, nodes in STACK_LAYERS:
        rows: list[tuple[str, int]] = []
        for node_id, label in nodes:
            section = _stack_section_id(node_id)
            mapped.add(section)
            rows.append((label, len(grouped.get(section, []))))
        layers.append((layer_id, layer_title, rows))

    extras: list[tuple[str, int]] = []
    for key, title, _blurb, _icon in SECTIONS:
        if key not in mapped:
            extras.append((title, len(grouped.get(key, []))))
            mapped.add(key)
    for key in grouped:
        if key not in known and key not in mapped:
            extras.append((key, len(grouped[key])))
            mapped.add(key)
    if extras:
        if layers:
            layer_id, layer_title, rows = layers[-1]
            layers[-1] = (layer_id, layer_title, rows + extras)
        else:
            layers.append(("catalog", "Catalog", extras))
    return layers


def _stack_map_alt(layers: list[tuple[str, str, list[tuple[str, int]]]]) -> str:
    titles = [title for _layer_id, title, _rows in layers]
    if not titles:
        return "AI Stack Map"
    return "AI Stack Map: " + " to ".join(titles)


def _stack_map_layout(layers: list[tuple[str, str, list[tuple[str, int]]]]) -> dict[str, int]:
    width = 1200
    pad_x = 20
    pad_y = 18
    arrow = 28
    inner = 14
    header_h = 46
    row_h = 38
    row_gap = 8
    columns = max(len(layers), 1)
    card_w = (width - (2 * pad_x) - ((columns - 1) * arrow)) // columns
    max_rows = max((len(rows) for _layer_id, _title, rows in layers), default=1)
    max_rows = max(max_rows, 1)
    card_h = inner + header_h + (max_rows * row_h) + (max(0, max_rows - 1) * row_gap) + inner
    height = (2 * pad_y) + card_h
    return {
        "width": width,
        "height": height,
        "pad_x": pad_x,
        "pad_y": pad_y,
        "arrow": arrow,
        "inner": inner,
        "header_h": header_h,
        "row_h": row_h,
        "row_gap": row_gap,
        "columns": columns,
        "card_w": card_w,
        "card_h": card_h,
        "max_rows": max_rows,
    }


def render_stack_map(data: dict, theme: str) -> str:
    if theme not in STACK_MAP_THEMES:
        raise ValueError(f"unknown stack map theme {theme!r}")
    palette = STACK_MAP_THEMES[theme]
    entries: list[dict] = data["entries"]
    grouped = _by_section(entries)
    layers = _stack_map_layers(grouped)
    layout = _stack_map_layout(layers)
    width = layout["width"]
    height = layout["height"]
    bg0, bg1, bg2 = palette["bg"]  # type: ignore[misc]
    bar0, bar1, bar2 = palette["bar"]  # type: ignore[misc]
    accents: tuple[str, ...] = palette["accents"]  # type: ignore[assignment]
    alt = _stack_map_alt(layers)

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '  <title id="title">AI Stack Map</title>',
        f'  <desc id="desc">{_xml_text(alt)}</desc>',
        "  <defs>",
        '    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">',
        f'      <stop offset="0%" stop-color="{bg0}"/>',
        f'      <stop offset="55%" stop-color="{bg1}"/>',
        f'      <stop offset="100%" stop-color="{bg2}"/>',
        "    </linearGradient>",
        '    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">',
        f'      <stop offset="0%" stop-color="{bar0}"/>',
        f'      <stop offset="50%" stop-color="{bar1}"/>',
        f'      <stop offset="100%" stop-color="{bar2}"/>',
        "    </linearGradient>",
        '    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">',
        f'      <path d="M40 0H0V40" fill="none" stroke="{palette["grid"]}" stroke-width="1"/>',
        "    </pattern>",
        "  </defs>",
        f'  <rect width="{width}" height="{height}" fill="url(#bg)"/>',
        f'  <rect width="{width}" height="{height}" fill="url(#grid)" opacity="{palette["grid_opacity"]}"/>',
        f'  <rect x="20" y="{height - 10}" width="{width - 40}" height="3" rx="1.5" fill="url(#accent)"/>',
    ]

    card_w = layout["card_w"]
    card_h = layout["card_h"]
    pad_x = layout["pad_x"]
    pad_y = layout["pad_y"]
    arrow = layout["arrow"]
    inner = layout["inner"]
    header_h = layout["header_h"]
    row_h = layout["row_h"]
    row_gap = layout["row_gap"]

    for index, (_layer_id, layer_title, rows) in enumerate(layers):
        x = pad_x + index * (card_w + arrow)
        y = pad_y
        accent = accents[index % len(accents)]
        lines.extend(
            [
                f'  <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="14" fill="{palette["card"]}" stroke="{palette["card_stroke"]}" stroke-width="1.2"/>',
                f'  <rect x="{x}" y="{y}" width="{card_w}" height="4" rx="2" fill="{accent}"/>',
                f'  <circle cx="{x + inner + 6}" cy="{y + 26}" r="4.5" fill="{accent}"/>',
                (
                    f'  <text x="{x + inner + 18}" y="{y + 31}" fill="{palette["title"]}" '
                    f'font-family="{SVG_FONT}" font-size="15" font-weight="700">'
                    f"{_xml_text(layer_title)}</text>"
                ),
            ]
        )
        row_top = y + inner + header_h
        for row_index, (label, count) in enumerate(rows):
            row_y = row_top + row_index * (row_h + row_gap)
            badge = str(count)
            badge_w = max(28, 12 + (len(badge) * 8))
            badge_x = x + card_w - inner - badge_w
            badge_y = row_y + 8
            lines.extend(
                [
                    (
                        f'  <rect x="{x + inner}" y="{row_y}" width="{card_w - (2 * inner)}" '
                        f'height="{row_h}" rx="10" fill="{palette["row"]}" '
                        f'stroke="{palette["row_stroke"]}" stroke-width="1"/>'
                    ),
                    (
                        f'  <text x="{x + inner + 12}" y="{row_y + 25}" fill="{palette["label"]}" '
                        f'font-family="{SVG_FONT}" font-size="13" font-weight="600">'
                        f"{_xml_text(label)}</text>"
                    ),
                    (
                        f'  <rect x="{badge_x}" y="{badge_y}" width="{badge_w}" height="22" rx="11" '
                        f'fill="{palette["badge_bg"]}"/>'
                    ),
                    (
                        f'  <text x="{badge_x + (badge_w / 2):.1f}" y="{badge_y + 16}" '
                        f'text-anchor="middle" fill="{palette["badge_fg"]}" '
                        f'font-family="{SVG_FONT}" font-size="12" font-weight="700">{badge}</text>'
                    ),
                ]
            )
        if index < len(layers) - 1:
            cx = x + card_w + (arrow / 2)
            cy = y + (card_h / 2)
            lines.append(
                f'  <path d="M{cx - 6:.1f} {cy - 8:.1f} L{cx + 5:.1f} {cy:.1f} L{cx - 6:.1f} {cy + 8:.1f}" '
                f'fill="none" stroke="{palette["chevron"]}" stroke-width="2.2" '
                f'stroke-linecap="round" stroke-linejoin="round"/>'
            )

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def _architecture_lines(data: dict) -> list[str]:
    grouped = _by_section(data["entries"])
    layers = _stack_map_layers(grouped)
    alt = _xml_text(_stack_map_alt(layers))
    return [
        '<a id="architecture"></a>',
        "",
        "## 🗺️ AI Stack Map",
        "",
        "The directory follows the stack from models and data through protocols, agents, and production systems.",
        "",
        "<picture>",
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-map-dark.svg">',
        '  <source media="(prefers-color-scheme: light)" srcset="assets/stack-map-light.svg">',
        f'  <img alt="{alt}" src="assets/stack-map-light.svg" width="100%">',
        "</picture>",
        "",
        '<p align="right"><a href="#top">↑ Back to top</a></p>',
        "",
    ]


def _breakdown_lines(entries: list[dict]) -> list[str]:
    total = len(entries)
    counts = {key: 0 for key, _label in ECOSYSTEM_LABELS}
    for entry in entries:
        ecosystem = entry.get("ecosystem")
        if ecosystem in counts:
            counts[ecosystem] += 1
        elif isinstance(ecosystem, str):
            counts[ecosystem] = counts.get(ecosystem, 0) + 1
    lines = [
        '<a id="breakdown"></a>',
        "",
        "## 📊 Catalog Breakdown",
        "",
        "<details open>",
        "<summary>Entries by ecosystem</summary>",
        "",
        "| Ecosystem | Share | Count |",
        "| --- | --- | ---: |",
    ]
    labels = dict(ECOSYSTEM_LABELS)
    ordered = list(ECOSYSTEM_LABELS) + [
        (key, key) for key in counts if key not in labels
    ]
    for key, label in ordered:
        count = counts.get(key, 0)
        percent = (count / total * 100) if total else 0.0
        lines.append(
            f"| {label} | `{_progress_bar(count, total)}` {percent:.0f}% | {count} |"
        )
    lines.extend(
        [
            "",
            "</details>",
            "",
            '<p align="right"><a href="#top">↑ Back to top</a></p>',
            "",
        ]
    )
    return lines


def render_readme(data: dict) -> str:
    entries: list[dict] = data["entries"]
    grouped = _by_section(entries)
    present = _present_sections(grouped)

    lines = _hero_lines(entries, len(present))
    lines.extend(_explore_lines(present, grouped))
    lines.extend(_architecture_lines(data))
    lines.extend(_breakdown_lines(entries))
    for key, title, blurb, icon in present:
        count = len(grouped[key])
        noun = "entry" if count == 1 else "entries"
        lines.append(f'<a id="{key}"></a>')
        lines.append("")
        lines.append(f"## {icon} {title}")
        lines.append("")
        if blurb:
            lines.append(f"*{count} {noun} · {blurb}*")
        else:
            lines.append(f"*{count} {noun}*")
        lines.append("")
        lines.extend(format_entry(entry) for entry in grouped[key])
        lines.append("")
        lines.append('<p align="right"><a href="#top">↑ Back to top</a></p>')
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def generated_documents(data: dict) -> dict[Path, str]:
    return {
        README_PATH: render_readme(data),
        STACK_MAP_DARK: render_stack_map(data, "dark"),
        STACK_MAP_LIGHT: render_stack_map(data, "light"),
    }


def file_text_errors(path: Path, expected: str) -> list[str]:
    if not path.exists():
        return [f"{path.relative_to(ROOT)}: missing generated file; run python scripts/generate.py"]
    actual = path.read_text(encoding="utf-8")
    if "\r" in actual:
        return [f"{path.relative_to(ROOT)}: carriage return found; generated files use LF"]
    if actual != expected:
        return [
            f"{path.relative_to(ROOT)}: out of date; run python scripts/generate.py"
        ]
    return []


def sync_errors(data: dict) -> list[str]:
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        return []
    errors: list[str] = []
    if DOCS_DIR.exists():
        for path in sorted(DOCS_DIR.glob("*.md")):
            errors.append(
                f"docs/{path.name}: unexpected Markdown file; the directory lives in README.md"
            )
    for path, expected in generated_documents(data).items():
        errors.extend(file_text_errors(path, expected))
    return errors


def validate_repository(root: Path | None = None) -> list[str]:
    """Validate the catalog checked into root. Paths are fixed to this repo layout."""
    del root  # The scripts always operate on the repository that contains them.
    errors: list[str] = []
    try:
        schema = load_json(SCHEMA_PATH)
        data = load_json(CATALOG_PATH)
    except FileNotFoundError as exc:
        return [f"missing file: {exc.filename}"]
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]

    if not isinstance(schema, dict):
        return ["data/catalog.schema.json: schema must be a JSON object"]

    try:
        errors.extend(schema_errors(data, schema))
    except SchemaError as exc:
        return [f"data/catalog.schema.json: {exc}"]

    errors.extend(semantic_errors(data))
    if CHANGELOG_PATH.exists():
        changelog = CHANGELOG_PATH.read_text(encoding="utf-8")
        if "\r" in changelog:
            errors.append("CHANGELOG.md: carriage return found; use LF")
        errors.extend(changelog_errors(data, changelog))
    else:
        errors.append("CHANGELOG.md: missing")
    errors.extend(sync_errors(data))
    if not BANNER_JPG.is_file():
        errors.append(f"{BANNER_JPG.relative_to(ROOT)}: missing banner asset")
    elif BANNER_JPG.stat().st_size < 1024:
        errors.append(f"{BANNER_JPG.relative_to(ROOT)}: banner asset looks empty")
    return errors


def write_generated(data: dict) -> list[Path]:
    documents = generated_documents(data)
    written: list[Path] = []
    for path, content in documents.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        written.append(path)
    return written
