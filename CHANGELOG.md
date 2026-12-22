# Changelog

Dates in this file match `added_date` and `updated_date` values in `data/catalog.json`.
The validator requires a `## YYYY-MM-DD` heading for every catalog date.

## 2026-12-22

### Added

- 18 live-verified entries: Codex Security in Coding Agents & AI IDEs; OpenAI Codex Skills, Anthropic Knowledge Work Plugins, Claude Community Plugins, Jane Street Agent Skills, and Stitch Skills in Skills & Plugins; OpenAI mcpfs, MCP Skills Extension (ext-skills), MCP Desktop Extensions (mcpb), xerj, and Apify MCP Server in MCPs & Protocol Tools; MCP Rust SDK in SDKs & APIs; Microsoft FreeHand and learn-claude-code in Harness Engineering; DeepInfer, Colibri, and Strata in Local Models & Inference; rtk in Agentic Tooling & Memory.

### Changed

- README.md now opens with the Matrix-cyberpunk banner image above the badges.

## 2026-12-21

### Added

- Orkas VideoStudio in Multimodal, Voice & Media.
- 18 live-verified entries: Harness², Freefall, ARTEMIS, and Headroom in Harness Engineering; Ruflo and SoduWork in Agent Frameworks & Orchestration; OpenBot in Coding Agents & AI IDEs; Magpie, OmniRoute, and Claude Code Router in SDKs & APIs; Code Review Graph in MCPs & Protocol Tools; Unslop, Elephant Goldfish Model, and FFmpeg Skill in Skills & Plugins; Vercel Labs UI in Agentic Tooling & Memory; VoiceStudio, HyperFrames, and Sculta in Multimodal, Voice & Media.
- Ontologies & Formal Verification section (`ontologies-formal-verification`) with 24 curated repositories, starting with Open Ontologies. The section covers ontology engines, semantic knowledge graphs, and theorem provers.

### Changed

- README.md now opens with theme-aware banners, badges, a category table, a stack map, and an ecosystem breakdown. The page is still generated from `data/catalog.json`.
- Replaced the Mermaid AI stack map with compact left-to-right light and dark SVGs generated from the catalog.

## 2026-12-18

### Added

- Initial index scaffold: `data/catalog.json` as the source of truth, `data/catalog.schema.json`, a standard-library generator and validator, and a GitHub Actions workflow that runs validation on pull requests and pushes.
- Live catalog of 55 entries from a December 18, 2026 discovery sweep across Claude / Anthropic (17), Grok Build (14), OpenAI (14), and cross-ecosystem projects (10). Each URL returned HTTP 200. Six entries are marked beta.
- Functional-area directory of 100 live-verified projects. Sections: Local Models & Inference (12), MCPs & Protocol Tools (17), Coding Agents & AI IDEs (13), Skills, Plugins & Rules (15), SDKs, APIs & Routers (16), Agent Frameworks & Orchestration (14), and Evals, Observability & Memory (13). Ecosystems: open source (56), OpenAI (14), cross-ecosystem (11), Claude (11), Grok Build (8). Four entries are marked beta.
- `CONTRIBUTING.md` with the steps for editing the catalog. The directory page itself stays free of those notes.
- Harness Engineering section (`harness-engineering`) with 18 live-verified entries: sandboxes, agent loops, browser and computer-use runtimes, durable execution, and harness guides. It sits with Coding Agents and Agent Frameworks. The catalog is 118 entries across eight sections.
- Expanded the directory to 15 sections and 484 live-verified entries. New sections: Agentic Tooling & Memory, RAG, Vector DBs & Knowledge, System Design & AI Architecture, Training, Fine-Tuning & Data, Training Data & Dataset Pipelines, Multimodal, Voice & Media, and AI Apps, Chat UIs & Workflows. The addition covers `affaan-m/ECC`, widely used open-source AI repositories, system design and AI architecture, agentic tooling and memory, RAG and vector databases, training and fine-tuning, training data and dataset pipelines, multimodal voice and media, and AI apps and workflows.

### Changed

- Replaced the earlier 75-entry starter seed with the 55-entry live set. Overlapping projects were kept once, under the live entry. Starter entries that were not in the live sweep were removed. `repo_url` is stored only when it points somewhere other than `url`.
- Restructured the catalog by functional area. Catalog `version` is 2. Each entry requires `section` (`local-models`, `mcps`, `coding-agents`, `skills-and-plugins`, `sdks-and-apis`, `agent-frameworks`, `evals-and-observability`). `ecosystem` now includes `open-source`. `category` is `repo`, `skill`, `plugin`, `mcp`, `sdk`, `api`, `feature`, `cli`, `framework`, or `engine`.
- Replaced the 55-entry ecosystem index with those 100 projects. Meta `awesome-*` lists are gone, and validation rejects a URL whose path has an `awesome-*` segment so list-of-lists cannot land again. `README.md` is the directory, with a table of contents for the seven sections. The per-ecosystem pages under `docs/` were removed.
