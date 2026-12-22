<a id="top"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="awesome-ai" src="assets/banner-light.svg" width="100%">
</picture>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Entries](https://img.shields.io/badge/545%20entries-2563EB?style=flat-square)](#explore)
[![Sections](https://img.shields.io/badge/16%20sections-0F766E?style=flat-square)](#explore)
[![Validate](https://img.shields.io/github/actions/workflow/status/will-garrett/awesome-ai/validate.yml?branch=master&style=flat-square)](https://github.com/will-garrett/awesome-ai/actions/workflows/validate.yml)
[![Updated](https://img.shields.io/badge/updated-2026--12--22-334155?style=flat-square)](#breakdown)

A curated directory of AI engineering tools, organized by what they are for. Each link goes to the project itself.

[Explore](#explore) · [Stack map](#architecture) · [Breakdown](#breakdown) · [Contributing](CONTRIBUTING.md)

</div>

<a id="explore"></a>

## 🧭 Explore by Category

| Category | Entries | Focus |
| --- | ---: | --- |
| 🧠 [Local Models & Inference](#local-models) | 36 | Runtimes and engines for running, serving, and fine-tuning models on your own hardware. |
| 🔌 [MCPs & Protocol Tools](#mcps) | 43 | The Model Context Protocol specification, official SDKs, and servers that expose tools to hosts. |
| 💻 [Coding Agents & AI IDEs](#coding-agents) | 37 | Terminal and editor products for writing, reviewing, and shipping code with a model. |
| 🛠️ [Harness Engineering](#harness-engineering) | 46 | Sandboxes, agent loops, computer-use runtimes, and durable execution for agents. |
| 🧰 [Agentic Tooling & Memory](#agentic-tooling) | 30 | Memory, search, browsers, and tools that agents use while they work. |
| 🧩 [Skills & Plugins](#skills-and-plugins) | 53 | Portable skills, plugin marketplaces, and project instruction files. |
| 📦 [SDKs & APIs](#sdks-and-apis) | 40 | Client libraries, HTTP APIs, and gateways for calling models. |
| 🕸️ [Agent Frameworks & Orchestration](#agent-frameworks) | 40 | Libraries for tools, handoffs, workflows, and multi-step orchestration. |
| 📚 [RAG, Vector DBs & Knowledge](#rag-and-knowledge) | 26 | Vector databases, retrieval pipelines, and document parsing for grounded answers. |
| 🧮 [Ontologies & Formal Verification](#ontologies-formal-verification) | 24 | Ontology engines, semantic knowledge graphs, and theorem provers that give AI systems structured, checkable knowledge. |
| 📈 [Evals & Observability](#evals-and-observability) | 33 | Tracing, evaluation, scoring, and memory for systems running in production. |
| 🏗️ [System Design & AI Architecture](#system-design-and-architecture) | 25 | Courses, primers, and infrastructure for designing and serving AI systems. |
| 🎯 [Training, Fine-Tuning & Data](#training-and-fine-tuning) | 25 | Frameworks and recipes for pre-training, fine-tuning, and post-training models. |
| 🗂️ [Training Data & Dataset Pipelines](#training-data-and-pipelines) | 25 | Curation, labeling, synthetic data, and pipelines that prepare training sets. |
| 🎨 [Multimodal, Voice & Media](#multimodal-and-generative) | 32 | Speech, vision, image, video, music, and 3D generation models and tools. |
| 💬 [AI Apps, Chat UIs & Workflows](#apps-and-workflows) | 30 | Chat interfaces, app builders, and workflow platforms for using models. |

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="architecture"></a>

## 🗺️ AI Stack Map

The directory follows the stack from models and data through protocols, agents, and production systems.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-map-light.svg">
  <img alt="AI Stack Map: Models &amp; Data to Protocols &amp; Extensions to Agents &amp; Coding to Knowledge &amp; Production" src="assets/stack-map-light.svg" width="100%">
</picture>

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="breakdown"></a>

## 📊 Catalog Breakdown

<details open>
<summary>Entries by ecosystem</summary>

| Ecosystem | Share | Count |
| --- | --- | ---: |
| Open Source | `█████████░░░` 76% | 416 |
| Cross-Ecosystem | `██░░░░░░░░░░` 13% | 72 |
| Claude | `█░░░░░░░░░░░` 5% | 27 |
| OpenAI | `█░░░░░░░░░░░` 4% | 21 |
| Grok Build | `█░░░░░░░░░░░` 2% | 9 |

</details>

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="local-models"></a>

## 🧠 Local Models & Inference

*36 entries · Runtimes and engines for running, serving, and fine-tuning models on your own hardware.*

- **[Ollama](https://github.com/ollama/ollama)** - Run and serve open-weight LLMs locally with a simple CLI and REST API. (`ollama`, `local`, `inference`)
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** - C/C++ inference engine for GGUF models on CPU and GPU, with an OpenAI-compatible server. (`llama-cpp`, `gguf`, `inference`)
- **[vLLM](https://github.com/vllm-project/vllm)** - High-throughput LLM serving engine with PagedAttention and an OpenAI-compatible API. (`vllm`, `serving`, `inference`)
- **[SGLang](https://github.com/sgl-project/sglang)** - Fast serving framework for LLMs and multimodal models with RadixAttention prefix caching. (`sglang`, `serving`, `inference`)
- **[MLX](https://github.com/ml-explore/mlx)** - Apple's array framework for machine learning on Apple silicon. (`mlx`, `apple-silicon`)
- **[MLX LM](https://github.com/ml-explore/mlx-lm)** - Run, fine-tune, and quantize LLMs on Apple silicon with MLX. (`mlx`, `apple-silicon`, `fine-tuning`)
- **[Hugging Face Transformers](https://github.com/huggingface/transformers)** - Model-definition library for running and training thousands of open text, vision, and multimodal models. (`huggingface`, `transformers`, `models`)
- **[Unsloth](https://github.com/unslothai/unsloth)** - Faster, lower-memory fine-tuning and RL of open models, plus local inference. (`unsloth`, `fine-tuning`, `local`)
- **[LocalAI](https://github.com/mudler/LocalAI)** - Self-hosted OpenAI-compatible API serving local LLMs, image, audio, and embedding models. (`localai`, `openai-compatible`, `self-hosted`)
- **[LiteRT](https://github.com/google-ai-edge/LiteRT)** - Google's on-device runtime (formerly TensorFlow Lite) for running models on mobile, desktop, and edge. (`litert`, `on-device`, `edge`)
- **[LM Studio CLI (lms)](https://github.com/lmstudio-ai/lms)** - Command-line tool to download, load, and serve local models managed by LM Studio. (`lm-studio`, `cli`, `local`)
- **[llamafile](https://github.com/mozilla-ai/llamafile)** - Distribute and run an LLM as a single executable file across platforms. (`llamafile`, `single-file`, `local`)
- **[DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)** - DeepSeek's open-weight 671B Mixture-of-Experts language model, with weights, evaluation results, and instructions for running it locally. (`open-weights`, `moe`, `deepseek`)
- **[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)** - NVIDIA's toolkit for optimizing and serving LLMs on NVIDIA GPUs with state-of-the-art kernels, quantization, and speculative decoding. (`tensorrt`, `nvidia`, `serving`, `inference`)
- **[LMDeploy](https://github.com/InternLM/lmdeploy)** - Toolkit for compressing, deploying, and serving LLMs with the TurboMind engine and persistent KV cache. (`lmdeploy`, `serving`, `quantization`, `inference`)
- **[KoboldCpp](https://github.com/LostRuins/koboldcpp)** - Single-file, zero-install runner for GGUF models with a built-in KoboldAI-style UI and API. (`koboldcpp`, `gguf`, `local`, `ui`)
- **[TextGen (oobabooga)](https://github.com/oobabooga/textgen)** - Open-source desktop app for local LLMs with text, vision, tool calling, and OpenAI/Anthropic-compatible APIs. (`textgen`, `oobabooga`, `local`, `ui`)
- **[Jan](https://github.com/janhq/jan)** - Open-source, fully offline ChatGPT alternative that runs and manages local models on your computer. (`jan`, `local`, `desktop`, `offline`)
- **[GPT4All](https://github.com/nomic-ai/gpt4all)** - Desktop app and bindings for running local LLMs privately on consumer CPUs and GPUs. (`gpt4all`, `local`, `desktop`, `cpu`)
- **[MLC LLM](https://github.com/mlc-ai/mlc-llm)** - Universal LLM deployment engine built on ML compilation, targeting CUDA, Metal, Vulkan, WebGPU, iOS, and Android. (`mlc`, `compiler`, `webgpu`, `mobile`)
- **[WebLLM](https://github.com/mlc-ai/web-llm)** - High-performance in-browser LLM inference engine using WebGPU with an OpenAI-compatible API. (`webllm`, `webgpu`, `browser`, `javascript`)
- **[Transformers.js](https://github.com/huggingface/transformers.js)** - Run Hugging Face transformer models, including LLMs, directly in the browser or Node.js via ONNX Runtime and WebGPU. (`transformers-js`, `webgpu`, `onnx`, `javascript`)
- **[exo](https://github.com/exo-explore/exo)** - Clusters everyday devices, such as multiple Macs, to run frontier models locally with distributed inference. (`exo`, `distributed`, `cluster`, `apple-silicon`)
- **[distributed-llama](https://github.com/b4rtaz/distributed-llama)** - Connects home devices into a cluster to accelerate LLM inference with tensor parallelism over the network. (`distributed`, `cluster`, `home-lab`, `inference`)
- **[mistral.rs](https://github.com/EricLBuehler/mistral.rs)** - Fast, flexible Rust LLM inference engine with quantization, multimodal support, and an OpenAI-compatible server. (`mistral-rs`, `rust`, `quantization`, `serving`)
- **[Candle](https://github.com/huggingface/candle)** - Minimalist Rust ML framework with CUDA, Metal, and WebAssembly backends used to build serverless and edge inference. (`candle`, `rust`, `wasm`, `edge`)
- **[bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes)** - Accessible k-bit (8-bit and 4-bit) quantization for PyTorch models, widely used for loading LLMs on limited VRAM. (`bitsandbytes`, `quantization`, `pytorch`, `4bit`)
- **[LLM Compressor](https://github.com/vllm-project/llm-compressor)** - Production-oriented LLM compression toolkit (AWQ, GPTQ, FP8, sparsity) producing checkpoints optimized for vLLM. (`quantization`, `awq`, `gptq`, `fp8`, `vllm`)
- **[ExLlamaV3](https://github.com/turboderp-org/exllamav3)** - Optimized quantization (EXL3) and inference library for running LLMs locally on consumer NVIDIA GPUs. (`exllama`, `quantization`, `consumer-gpu`, `inference`)
- **[KTransformers](https://github.com/kvcache-ai/ktransformers)** - Heterogeneous CPU/GPU inference framework that runs very large MoE models on commodity hardware. (`ktransformers`, `moe`, `cpu-offload`, `heterogeneous`)
- **[ExecuTorch](https://github.com/pytorch/executorch)** - PyTorch's on-device runtime for deploying models across mobile, embedded, and edge hardware. (`executorch`, `pytorch`, `mobile`, `edge`)
- **[LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM)** - Google AI Edge framework for deploying and running LLMs efficiently on mobile and edge devices. (`litert`, `google`, `mobile`, `edge`)
- **[whisper.cpp](https://github.com/ggml-org/whisper.cpp)** - High-performance C/C++ port of OpenAI Whisper for local speech recognition on CPU, GPU, Apple Silicon, and mobile. (`whisper-cpp`, `ggml`, `speech`, `local`)
- **[DeepInfer](https://github.com/deepseek-ai/DeepInfer)** - DeepSeek's offline inference framework, described as powering its production services; this release supports only DeepSeek-V4.1-Flash on NVIDIA SM100 GPUs or Ascend 950 NPUs, and omits the KV cache and prefill/decode disaggregation a full service needs. (`deepseek`, `inference`, `offline-inference`, `moe`, `ascend`)
- **[Colibri](https://github.com/JustVugg/colibri)** - Pure-C local engine for very large MoE models on modest hardware (8 GB RAM minimum): keeps hot experts in VRAM/RAM and streams the rest from disk, with optional CUDA, Vulkan, HIP and Metal backends, 13 model engines, a desktop shell and OpenAI-compatible server. (`moe`, `inference`, `pure-c`, `local-models`, `expert-offloading`)
- **[Strata](https://github.com/Niko1221/Strata)** - Local AI app (desktop and terminal) with its own engine for chat, code and images on Windows, Linux and macOS; runs GGUF packs for Qwen, Muse-Glimmer, Hy4-Flash and others on NVIDIA, AMD, Intel Arc and Apple Silicon, with OpenAI/Anthropic-compatible APIs. (`local-models`, `inference`, `desktop-app`, `gpu`, `gguf`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="mcps"></a>

## 🔌 MCPs & Protocol Tools

*43 entries · The Model Context Protocol specification, official SDKs, and servers that expose tools to hosts.*

- **[Model Context Protocol Specification](https://github.com/modelcontextprotocol/modelcontextprotocol)** - Specification, schema, and docs for the Model Context Protocol. (`mcp`, `specification`, `protocol`)
- **[MCP Reference Servers](https://github.com/modelcontextprotocol/servers)** - Official reference MCP servers such as Fetch, Filesystem, Git, Memory, and Time. (`mcp`, `servers`, `reference`)
- **[MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)** - Official TypeScript SDK for building MCP servers and clients. (`mcp`, `sdk`, `typescript`)
- **[MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)** - Official Python SDK for building MCP servers and clients over stdio, Streamable HTTP, or SSE. (`mcp`, `sdk`, `python`)
- **[MCP Apps](https://github.com/modelcontextprotocol/ext-apps)** - MCP extension letting servers deliver interactive HTML UI resources to hosts in sandboxed iframes. (`mcp`, `apps`, `ui`)
- **[MCP Inspector](https://github.com/modelcontextprotocol/inspector)** - Visual testing tool for inspecting and debugging MCP servers. (`mcp`, `inspector`, `debugging`)
- **[MCP Registry](https://github.com/modelcontextprotocol/registry)** - Official registry service for discovering published MCP servers. (`mcp`, `registry`, `discovery`)
- **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** - MCP server that gives agents browser automation through Playwright's accessibility snapshots. (`mcp`, `browser`, `playwright`)
- **[GitHub MCP Server](https://github.com/github/github-mcp-server)** - GitHub's official MCP server for repos, issues, pull requests, and Actions. (`mcp`, `github`)
- **[Context7](https://github.com/upstash/context7)** - MCP server that pulls up-to-date, version-specific library docs into an agent's context. (`mcp`, `documentation`, `context`)
- **[FastMCP](https://github.com/PrefectHQ/fastmcp)** - Pythonic framework for building MCP servers and clients quickly. (`mcp`, `python`, `framework`)
- **[Sentry MCP](https://github.com/getsentry/toolkit)** - Sentry's agentic tooling, including its MCP server for querying errors and issues. (`mcp`, `sentry`, `observability`)
- **[Supabase MCP](https://github.com/supabase/mcp)** - Official MCP server for managing Supabase projects, databases, and edge functions. (`mcp`, `supabase`, `database`)
- **[Cloudflare MCP Server](https://github.com/cloudflare/mcp-server-cloudflare)** - Cloudflare's MCP servers for managing Workers, DNS, and other Cloudflare resources. (`mcp`, `cloudflare`)
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** - MCP server letting agents inspect, debug, and profile pages in Chrome DevTools. (`mcp`, `chrome`, `devtools`)
- **[OpenAI Apps SDK Examples](https://github.com/openai/openai-apps-sdk-examples)** - Example MCP servers and widget UIs for building ChatGPT apps with the Apps SDK. (`openai`, `apps-sdk`, `mcp`)
- **[Claude MCP Connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector)** - Lets the Claude Messages API call tools on remote MCP servers directly, without building an MCP client. (`anthropic`, `mcp`, `api`)
- **[codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp)** - Local code-intelligence MCP server that indexes code, docs, and infrastructure into a persistent knowledge graph for fast structural queries by coding agents. (`mcp`, `code-intelligence`, `knowledge-graph`, `coding-agents`)
- **[AG-UI Protocol](https://github.com/ag-ui-protocol/ag-ui)** - Open, event-based Agent-User Interaction protocol and SDKs for connecting agent backends to frontend applications with streaming, shared state, and human-in-the-loop. (`ag-ui`, `protocol`, `agent-interop`, `frontend`)
- **[A2A Python SDK](https://github.com/a2aproject/a2a-python)** - Official Python SDK for building Agent2Agent (A2A) protocol clients and servers for interoperable agent-to-agent communication. (`a2a`, `protocol`, `agent-interop`, `python`)
- **[MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox)** - Google's open-source MCP server for databases that exposes safe, preconfigured SQL tools with connection pooling, auth, and observability. (`mcp`, `database`, `sql`, `google`)
- **[Framelink Figma MCP](https://github.com/GLips/Figma-Context-MCP)** - MCP server that gives AI coding agents simplified Figma layout and design data to drive accurate design-to-code implementation. (`mcp`, `figma`, `design-to-code`, `frontend`)
- **[mcp-use](https://github.com/mcp-use/mcp-use)** - Full-stack MCP framework for building MCP servers, clients, agents, and MCP Apps for ChatGPT and Claude. (`mcp`, `framework`, `mcp-apps`, `agents`)
- **[AWS MCP Servers](https://github.com/awslabs/mcp)** - Collection of official open-source AWS MCP servers for documentation, infrastructure, serverless, containers, databases, and cost tooling. (`mcp`, `aws`, `cloud`, `official`)
- **[mcp-go](https://github.com/mark3labs/mcp-go)** - Popular community Go implementation of the Model Context Protocol for building MCP servers and clients. (`mcp`, `sdk`, `go`)
- **[MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP)** - MCP server and CLI (formerly XcodeBuildMCP) giving agents tools to build, run, test, and debug iOS and macOS projects. (`mcp`, `ios`, `macos`, `xcode`, `devtools`)
- **[MCP Go SDK](https://github.com/modelcontextprotocol/go-sdk)** - Official Go SDK for Model Context Protocol servers and clients, maintained in collaboration with Google. (`mcp`, `sdk`, `go`, `official`)
- **[MCP-UI](https://github.com/MCP-UI-Org/mcp-ui)** - Protocol extension and SDK for delivering interactive UI components from MCP servers to hosts. (`mcp`, `ui`, `mcp-apps`, `sdk`)
- **[IBM ContextForge MCP Gateway](https://github.com/IBM/mcp-context-forge)** - IBM's AI gateway, registry, and proxy that federates MCP, A2A, and REST/gRPC services behind one endpoint with discovery, auth, and observability. (`mcp`, `gateway`, `registry`, `a2a`, `security`)
- **[MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)** - Official C# SDK for Model Context Protocol servers and clients, maintained in collaboration with Microsoft. (`mcp`, `sdk`, `csharp`, `dotnet`)
- **[MCPO](https://github.com/open-webui/mcpo)** - Secure MCP-to-OpenAPI proxy that exposes MCP tools as standard REST endpoints with auto-generated docs. (`mcp`, `proxy`, `openapi`, `rest`)
- **[DBHub](https://github.com/bytebase/dbhub)** - Token-efficient database MCP server supporting Postgres, MySQL, SQL Server, Oracle, MariaDB, SQLite, and ClickHouse. (`mcp`, `database`, `sql`)
- **[Microsoft MCP Server Catalog](https://github.com/microsoft/mcp)** - Catalog of official Microsoft MCP server implementations for Azure and Microsoft data and developer services. (`mcp`, `microsoft`, `azure`, `official`)
- **[Grafana MCP Server](https://github.com/grafana/mcp-grafana)** - Official MCP server for Grafana that lets agents query dashboards, datasources, alerts, and incidents. (`mcp`, `grafana`, `observability`)
- **[Supergateway](https://github.com/supercorp-ai/supergateway)** - MCP gateway, proxy, and bridge that runs stdio MCP servers over Streamable HTTP, SSE, or WebSockets and lets stdio clients reach remote servers. (`mcp`, `gateway`, `proxy`, `transport`)
- **[ToolHive](https://github.com/stacklok/toolhive)** - Platform for running and managing MCP servers in isolated containers with a registry, CLI, and Kubernetes operator. (`mcp`, `containers`, `kubernetes`, `security`)
- **[Kubernetes MCP Server](https://github.com/containers/kubernetes-mcp-server)** - Native MCP server for Kubernetes and OpenShift that exposes cluster resources and operations to AI agents. (`mcp`, `kubernetes`, `openshift`, `devops`)
- **[Code Review Graph](https://github.com/tirth8205/code-review-graph)** - Local-first code intelligence graph exposed via MCP and CLI that builds a persistent codebase map for targeted AI code reading. (`mcp`, `code-intelligence`, `code-review`, `local-first`)
- **[OpenAI mcpfs](https://github.com/openai/mcpfs)** - OpenAI Rust developer demo that mounts one or more MCP servers as a read-only filesystem (Linux FUSE locally, or virtio-fs for a VM guest), so resources and skills are read with Unix tools and each tool runs as a shell command. Marked not production ready. (`openai`, `mcp`, `fuse`, `virtio-fs`, `rust`)
- **[MCP Skills Extension (ext-skills)](https://github.com/modelcontextprotocol/ext-skills)** - Spec repo for the MCP Skills extension (io.modelcontextprotocol/skills, SEP-2640, Beta): how servers expose Agent Skills as MCP resources under skill:// URIs, plus the Skills Over MCP Working Group's decision log and rationale. Spec only, no server code. (`mcp`, `skills`, `specification`, `protocol`)
- **[MCP Desktop Extensions (mcpb)](https://github.com/modelcontextprotocol/mcpb)** - MCP Bundles (MCPB, formerly DXT/Desktop Extensions): zip archives of a local MCP server plus manifest.json for one-click install. Holds the manifest spec, the `mcpb` CLI (@anthropic-ai/mcpb), loader code used by Claude desktop, and example bundles. (`mcp`, `mcpb`, `extensions`, `packaging`)
- **[xerj](https://github.com/xerj-org/xerj)** - Single-binary Rust search engine with an Elasticsearch-compatible API: `xerj autoindex` indexes code, docs, logs, JSONL/CSV, PDFs and SQLite for BM25, vector and hybrid search, with agent memory (/_memory), MCP access, and the built-in XERJ Query-1.5 facts model. (`rust`, `search`, `bm25`, `vector-search`, `elasticsearch`)
- **[Apify MCP Server](https://github.com/apify/apify-mcp-server)** - Apify's MCP server (hosted at mcp.apify.com with OAuth, or local stdio via npm @apify/actors-mcp-server) that lets agents search Apify Store, inspect and run its Actors for scraping, web search, maps, e-commerce and social data, and read structured results. (`mcp`, `web-scraping`, `data-extraction`, `apify`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="coding-agents"></a>

## 💻 Coding Agents & AI IDEs

*37 entries · Terminal and editor products for writing, reviewing, and shipping code with a model.*

- **[Claude Code](https://github.com/anthropics/claude-code)** - Anthropic's agentic coding tool for the terminal, IDE, and web, with skills, plugins, hooks, MCP, and subagents. (`anthropic`, `claude-code`, `coding-agent`)
- **[Grok Build](https://github.com/xai-org/grok-build)** - Open-source Rust coding agent harness and terminal UI for Grok Build, with interactive, headless, and ACP editor modes. (`grok-build`, `cli`, `rust`)
- **[OpenAI Codex CLI](https://github.com/openai/codex)** - OpenAI's open-source coding agent that runs in the terminal, with skills, plugins, and MCP support. (`openai`, `codex`, `coding-agent`)
- **[Aider](https://github.com/Aider-AI/aider)** - Terminal pair-programming agent that edits code in a local git repo with many LLM providers. (`aider`, `coding-agent`, `git`)
- **[Cline](https://github.com/cline/cline)** - Autonomous coding agent for the IDE and CLI that plans and executes multi-step tasks with approval. (`cline`, `coding-agent`, `ide`)
- **[OpenHands](https://github.com/OpenHands/OpenHands)** - Open platform for AI software-development agents that edit code, run commands, and browse the web. (`openhands`, `coding-agent`)
- **[Roo Code](https://github.com/RooCodeInc/Roo-Code)** - Editor-based coding agent with specialized modes for planning, coding, and debugging. (`roo-code`, `coding-agent`, `ide`)
- **[Goose](https://github.com/aaif-goose/goose)** - Open-source extensible AI agent that installs, executes, edits, and tests code, with MCP extensions. (`goose`, `coding-agent`, `mcp`)
- **[Claude Code Action](https://github.com/anthropics/claude-code-action)** - GitHub Action that runs Claude Code in CI to respond to @claude mentions, review PRs, and implement changes. (`anthropic`, `github-actions`, `ci`)
- **[Codex Action](https://github.com/openai/codex-action)** - GitHub Action for running Codex in CI workflows. (`openai`, `codex`, `github-actions`)
- **[OpenCode](https://github.com/anomalyco/opencode)** - Open-source terminal coding agent that works with many model providers. (`opencode`, `coding-agent`, `terminal`)
- **[Gemini CLI](https://github.com/google-gemini/gemini-cli)** - Google's open-source terminal AI agent powered by Gemini. (`gemini`, `cli`, `coding-agent`)
- **[Crush](https://github.com/charmbracelet/crush)** - Terminal coding agent from Charm that connects any model to your tools and codebase. (`crush`, `coding-agent`, `terminal`)
- **[Qwen Code](https://github.com/QwenLM/qwen-code)** - Open-source AI coding agent from Qwen for terminal, IDE, desktop, browser, and chat, with MCP, subagents, skills, and multi-model support. (`coding-agent`, `qwen`, `cli`, `mcp`)
- **[CC Switch](https://github.com/farion1231/cc-switch)** - Cross-platform desktop manager that switches API providers and manages MCP servers, skills, and prompts across Claude Code, Codex, Grok Build, and more. (`config`, `provider-switching`, `mcp`, `skills`)
- **[Open Interpreter](https://github.com/openinterpreter/openinterpreter)** - Terminal coding agent, rebuilt as a Rust fork of OpenAI Codex, optimized for low-cost open models with switchable harness emulation. (`coding-agent`, `cli`, `open-models`, `rust`)
- **[Plandex](https://github.com/plandex-ai/plandex)** - Terminal AI coding agent for large, multi-step tasks across many files, with tree-sitter project maps and a cumulative diff review sandbox. (`coding-agent`, `cli`, `large-codebases`, `planning`)
- **[Kimi Code CLI](https://github.com/MoonshotAI/kimi-code)** - Moonshot AI's terminal coding agent that reads and edits code, runs shell commands, and searches files, succeeding the archived Python kimi-cli. (`coding-agent`, `cli`, `kimi`, `terminal`)
- **[Mistral Vibe](https://github.com/mistralai/mistral-vibe)** - Mistral's open-source terminal coding agent that reads code, edits files, and runs commands while asking before risky actions. (`coding-agent`, `cli`, `mistral`, `terminal`)
- **[Codewhale](https://github.com/codewhale-hq/Codewhale)** - Open-source Rust coding agent for the terminal and desktop that works with any model and can split one task across several agents. (`coding-agent`, `cli`, `rust`, `multi-agent`)
- **[Oh My Pi (omp)](https://github.com/can1357/oh-my-pi)** - Coding agent forked from Pi with the IDE wired in, bundling 60+ providers, 31 built-in tools, and LSP and DAP operations. (`coding-agent`, `cli`, `lsp`, `ide`)
- **[Zed](https://github.com/zed-industries/zed)** - High-performance, multiplayer open-source code editor from the creators of Atom and Tree-sitter, with built-in AI agent and edit-prediction features. (`ide`, `editor`, `rust`, `ai-native`)
- **[Kilo Code](https://github.com/Kilo-Org/kilocode)** - Open-source agentic coding platform that runs in VS Code, JetBrains IDEs, and the CLI with a choice of 500+ models. (`coding-agent`, `ide`, `vscode`, `jetbrains`)
- **[avante.nvim](https://github.com/avante-corp/avante.nvim)** - Neovim plugin that brings Cursor-style AI editing, chat, and agent workflows into Neovim. (`neovim`, `editor-plugin`, `coding-agent`, `ide`)
- **[ThinkRail](https://github.com/JetBrains/thinkrail)** - JetBrains' open-source agentic IDE built around the Pi coding agent, with spec-driven development, isolated workspaces, and a spec graph of project knowledge. (`ide`, `jetbrains`, `spec-driven`, `coding-agent`)
- **[SWE-agent](https://github.com/SWE-agent/SWE-agent)** - Princeton and Stanford's autonomous software engineering agent that takes a GitHub issue and tries to fix it with the LM of your choice. (`autonomous-agent`, `swe-bench`, `software-engineering`, `research`)
- **[Trae Agent](https://github.com/bytedance/trae-agent)** - ByteDance's modular, research-friendly LLM agent for general software engineering tasks, controllable from a CLI across multiple model providers. (`autonomous-agent`, `software-engineering`, `research`, `cli`)
- **[PR-Agent](https://github.com/The-PR-Agent/pr-agent)** - The original open-source AI pull request reviewer, offering automated PR descriptions, reviews, and suggestions across Git platforms. (`code-review`, `pull-requests`, `bot`, `automation`)
- **[Open Code Review](https://github.com/alibaba/open-code-review)** - Alibaba's battle-tested AI code review CLI that combines deterministic pipelines with a tool-using LLM agent to produce line-level review comments on Git diffs. (`code-review`, `cli`, `alibaba`, `static-analysis`)
- **[Claude Code Security Review](https://github.com/anthropics/claude-code-security-review)** - Anthropic's GitHub Action that uses Claude to review code changes for security vulnerabilities. (`security`, `code-review`, `github-actions`, `anthropic`)
- **[Repomix](https://github.com/yamadashy/repomix)** - Packs an entire repository into a single AI-friendly file so coding agents and LLMs can ingest a codebase as context. (`repo-mapping`, `context`, `codebase-indexing`, `cli`)
- **[Serena](https://github.com/oraios/serena)** - MCP toolkit that gives coding agents IDE-like semantic code retrieval, symbol navigation, and editing capabilities. (`mcp`, `codebase-indexing`, `semantic-retrieval`, `coding-agent`)
- **[CodeGraph](https://github.com/colbymchenry/codegraph)** - Pre-indexed, local code knowledge graph that auto-syncs on changes and gives Claude Code, Codex, Cursor, and other agents semantic code intelligence. (`codebase-indexing`, `knowledge-graph`, `mcp`, `local-first`)
- **[herdr](https://github.com/herdrdev/herdr)** - Terminal runtime for coding agents that keeps agent sessions alive in a background server, spans local and SSH machines, and flags agents that are blocked waiting on you. (`orchestration`, `terminal`, `sessions`, `coding-agents`)
- **[Gas Town](https://github.com/gastownhall/gastown)** - Multi-agent orchestration workspace for Claude Code, Copilot, and other coding agents with persistent work tracking across parallel workers. (`orchestration`, `multi-agent`, `worktrees`, `coding-agents`)
- **[OpenBot](https://github.com/openbot-hub/openbot)** - Local-first multi-agent workspace that runs Codex, Claude Code, Gemini, and Grok together as a coordinated team on your computer. (`coding-agents`, `multi-agent`, `local-first`, `cli`)
- **[Codex Security](https://github.com/openai/codex-security)** - OpenAI's open-source application-security harness: the `cs` CLI, a TypeScript SDK, a Codex plugin with 25 security skills (scanning, threat modeling, validation, fixes), and a GitHub Action, for finding, validating, and fixing vulnerabilities. (`openai`, `codex`, `security`, `cli`, `vulnerability-scanning`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="harness-engineering"></a>

## 🛠️ Harness Engineering

*46 entries · Sandboxes, agent loops, computer-use runtimes, and durable execution for agents.*

- **[E2B](https://github.com/e2b-dev/e2b)** - Open-source SDK and platform for spinning up secure, isolated sandboxes where AI agents run code and tools. (`sandbox`, `code-execution`, `firecracker`, `agents`)
- **[Microsandbox](https://github.com/superradcompany/microsandbox)** - Local-first microVM runtime for running untrusted agent-generated code in lightweight, isolated sandboxes. (`sandbox`, `microvm`, `local-first`, `code-execution`)
- **[Kubernetes Agent Sandbox](https://github.com/kubernetes-sigs/agent-sandbox)** - Kubernetes SIG project for managing isolated, stateful sandbox workloads for AI agent runtimes and reinforcement learning. (`sandbox`, `kubernetes`, `isolation`, `runtime`)
- **[Google AX (Agent Executor)](https://github.com/google/ax)** [beta] - Google's declarative orchestrator that sandboxes agentic tasks with workspaces and runs them at cluster scale. (`sandbox`, `orchestration`, `runtime`, `google`)
- **[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)** - Radically simple ~100-line agent harness from the SWE-agent team that solves GitHub issues and runs shell tasks, scoring 74%+ on SWE-bench Verified. (`harness`, `agent-loop`, `swe-bench`, `coding-agent`)
- **[Pi](https://github.com/earendil-works/pi)** - Minimal, extensible agent harness and coding agent CLI with a unified LLM API, agent loop, TUI, and packages for extensions, skills, and prompts. (`harness`, `agent-loop`, `coding-agent`, `extensions`)
- **[Deep Agents](https://github.com/langchain-ai/deepagents)** - LangChain's batteries-included, model-agnostic agent harness with sub-agents, pluggable filesystems and sandboxes, context management, and memory. (`harness`, `sub-agents`, `context-management`, `langgraph`)
- **[Harbor](https://github.com/harbor-framework/harbor)** - Evaluation and optimization harness from the Terminal-Bench creators that runs agents like Claude Code, Codex CLI, and OpenHands across thousands of sandboxed environments. (`harness`, `terminal-bench`, `evaluation`, `sandboxes`)
- **[Browser Use](https://github.com/browser-use/browser-use)** - Open-source browser harness that lets LLMs perceive and operate real Chrome sessions, with stealth infrastructure for bot-resistant automation. (`browser`, `computer-use`, `automation`, `agents`)
- **[Stagehand](https://github.com/browserbase/stagehand)** - Browserbase's SDK for AI-driven browser automation that combines natural-language actions with code for reliable web interaction and extraction. (`browser`, `automation`, `sdk`, `browserbase`)
- **[Cua](https://github.com/trycua/cua)** - Open-source computer-use stack with cross-OS desktop drivers, sandboxed VMs, and benchmarks for training and evaluating computer-use agents. (`computer-use`, `sandbox`, `desktop`, `benchmarks`)
- **[Steel Browser](https://github.com/steel-dev/steel-browser)** - Self-hostable, batteries-included browser sandbox API for AI agents with session management, proxies, and live view. (`browser`, `sandbox`, `sessions`, `self-hosted`)
- **[Temporal](https://github.com/temporalio/temporal)** - Durable execution platform whose workflows make long-running agent loops crash-proof, with official integrations for agent SDKs. (`durable-execution`, `workflows`, `reliability`, `runtime`)
- **[Restate](https://github.com/restatedev/restate)** - Durable execution runtime that journals every LLM and tool step so agents resume exactly where they left off after failures. (`durable-execution`, `journaling`, `reliability`, `agents`)
- **[Cloudflare Agents SDK](https://github.com/cloudflare/agents)** - SDK for building stateful agents on Cloudflare Durable Objects, with scheduling, state sync, and durable execution fibers. (`durable-execution`, `agents`, `cloudflare`, `stateful`)
- **[Claude Autonomous Coding Harness](https://github.com/anthropics/claude-quickstarts/tree/main/autonomous-coding)** - Anthropic's reference two-agent harness (initializer plus coding agent) for long-running autonomous coding across multiple sessions with the Claude Agent SDK. (`harness`, `long-running`, `claude-agent-sdk`, `reference`)
- **[Anthropic: Effective Harnesses for Long-Running Agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)** - Anthropic engineering guide on designing harnesses that keep agents making incremental progress across context windows and sessions. (`guide`, `harness-engineering`, `long-running`, `context`)
- **[OpenAI: Harness Engineering](https://openai.com/index/harness-engineering/)** - OpenAI's canonical post on harness engineering: building an agent-first repo with AGENTS.md maps, custom linters, and feedback loops so Codex agents ship reliably. (`guide`, `harness-engineering`, `codex`, `agent-first`)
- **[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness)** [beta] - DeepSeek's open-source agent harness built on an everything-is-a-plugin architecture powered by Cordis, with a local Web UI. (`harness`, `plugins`, `deepseek`, `cordis`)
- **[Orca](https://github.com/stablyai/orca)** - Open-source agent IDE that runs fleets of bots on your own Claude Code, Codex, or Grok subscriptions across local and remote machines. (`orchestration`, `agent-ide`, `parallel-agents`, `worktrees`)
- **[T3 Code](https://github.com/pingdotgg/t3code)** - Open-source control plane that runs coding agents on your machine and exposes them through desktop, web, and phone interfaces. (`control-plane`, `coding-agents`, `acp`, `remote`)
- **[autoresearch](https://github.com/karpathy/autoresearch)** - Karpathy's autonomous research loop where AI agents run experiments on single-GPU nanochat training and keep what improves the result. (`autonomous-research`, `agent-loop`, `training`)
- **[Firecracker](https://github.com/firecracker-microvm/firecracker)** - AWS's open-source microVM monitor that boots hardware-isolated VMs in milliseconds, the isolation technology underneath E2B and many agent code-execution sandboxes. (`microvm`, `sandbox`, `isolation`, `kvm`)
- **[gVisor](https://github.com/gvisor/gvisor)** - Google's user-space application kernel that intercepts container syscalls to sandbox untrusted workloads, widely used as a runtime for executing agent-generated code. (`sandbox`, `isolation`, `containers`, `runtime`)
- **[Kata Containers](https://github.com/kata-containers/kata-containers)** - OCI-compatible container runtime that runs each container inside a lightweight VM, giving agent sandboxes VM-grade isolation with a container workflow. (`microvm`, `containers`, `isolation`, `oci`)
- **[OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** - Self-hostable sandbox platform (AAIF project) with a unified API over Docker, Kubernetes, and fast Firecracker microVMs for running agent code, commands, browsers, and desktops. (`sandbox`, `microvm`, `kubernetes`, `code-execution`)
- **[CubeSandbox](https://github.com/TencentCloud/CubeSandbox)** - Tencent Cloud's RustVMM/KVM sandbox service for AI agents that is E2B SDK-compatible and creates hardware-isolated sandboxes in under 60 ms. (`sandbox`, `microvm`, `e2b-compatible`, `isolation`)
- **[AIO Sandbox](https://github.com/agent-infra/sandbox)** - All-in-one agent sandbox that bundles a browser, shell, file system, Jupyter, MCP servers, and VS Code Server in a single Docker container. (`sandbox`, `code-interpreter`, `browser`, `docker`)
- **[OpenShell](https://github.com/ai-openshell/openshell)** - CNCF runtime, originally from NVIDIA, that runs fleets of autonomous agents under declarative policies controlling which files, network endpoints, and credentials each agent can reach. (`runtime`, `sandbox`, `policy`, `isolation`)
- **[Anthropic Sandbox Runtime](https://github.com/anthropics/sandbox-runtime)** [beta] - Anthropic's `srt` tool, built for Claude Code, that enforces filesystem and network restrictions on agents, MCP servers, and shell commands using OS primitives without a container. (`sandbox`, `isolation`, `tool-execution`, `claude-code`)
- **[BoxLite](https://github.com/boxlite-ai/boxlite)** - Embeddable, daemonless microVM library that gives agents persistent, hardware-isolated OCI environments with controlled egress and host-side secret injection. (`microvm`, `sandbox`, `embeddable`, `oci`)
- **[Hyperlight](https://github.com/hyperlight-dev/hyperlight)** - Embeddable micro-VM manager for executing untrusted code, such as agent-generated functions and tool plugins, with very low latency and minimal overhead. (`microvm`, `isolation`, `untrusted-code`, `embeddable`)
- **[Wasmer](https://github.com/wasmerio/wasmer)** - Fast WebAssembly runtime positioned as lightweight sandboxes for apps and AI agents, running Python, JavaScript, and Bash with controlled file, network, and environment access. (`wasm`, `sandbox`, `isolation`, `runtime`)
- **[SWE-ReX](https://github.com/SWE-agent/SWE-ReX)** - SWE-agent team's runtime interface for sandboxed shell sessions across local Docker, Modal, and remote machines, powering massively parallel agent execution and evaluation. (`sandbox`, `shell`, `parallel-execution`, `runtime`)
- **[E2B Code Interpreter](https://github.com/e2b-dev/code-interpreter)** - Python and JS/TS SDK for running AI-generated code in stateful, isolated E2B sandbox sessions with a code-interpreter interface. (`code-interpreter`, `sandbox`, `sdk`, `code-execution`)
- **[Symphony](https://github.com/openai/symphony)** [beta] - OpenAI's spec and Elixir reference implementation that turns project-board work into isolated, autonomous coding-agent runs with proof of work, positioned as the next step after harness engineering. (`orchestration`, `coding-agent`, `isolated-runs`, `workflow`)
- **[Emdash](https://github.com/generalaction/emdash)** - Open-source desktop app for running coding agents such as Claude Code, Codex, and OpenCode in parallel, each isolated in its own Git worktree and branch, locally or over SSH. (`worktree`, `parallel-agents`, `orchestration`, `desktop`)
- **[Claude Squad](https://github.com/smtg-ai/claude-squad)** - Terminal app that manages multiple Claude Code, Codex, Gemini, and other agents at once, giving each task its own isolated git workspace for background work and review. (`worktree`, `parallel-agents`, `terminal`, `orchestration`)
- **[Paradev (formerly Superset)](https://github.com/ParadevAI/Paradev)** - Open-source workspace and Conductor alternative that runs parallel coding agents, each in its own worktree, branch, and terminal, locally, in the cloud, or on remote machines, and is drivable via CLI, MCP, and skills. (`worktree`, `parallel-agents`, `orchestration`, `workspace`)
- **[Xum (formerly Mux)](https://github.com/coder/xum)** - Coder's desktop multiplexer for isolated, parallel agentic development, running agents in local, Git worktree, or SSH workspaces with a central view of git divergence across models. (`worktree`, `parallel-agents`, `multiplexer`, `isolation`)
- **[Harness²](https://github.com/google-research/harness2)** - Google Research framework for recursive agent harnessing in open-world environments, with benchmark guides and harness primitives. (`harness`, `google-research`, `agents`, `benchmarks`)
- **[Freefall](https://github.com/walidboulanouar/freefall)** - Open-source voice and screen computer-use agent for macOS that works with any model as a local alternative to OpenAI Skydive. (`computer-use`, `macos`, `voice`, `screen-agent`)
- **[ARTEMIS](https://github.com/google/artemis)** - Google harness that turns natural-language instructions into reliable end-to-end Android automation workflows and captures. (`android`, `automation`, `google`, `harness`)
- **[Headroom](https://github.com/headroomlabs-ai/headroom)** - Context compression layer that shrinks tool outputs, logs, files, and RAG chunks before they reach the LLM to cut agent token usage. (`context-compression`, `tokens`, `coding-agents`, `rag`)
- **[Microsoft FreeHand](https://github.com/microsoft/FreeHand)** - Alpha Microsoft agent harness giving a frontier model a ~200-word runtime description, one `bash` tool, and control of its own context; CLI, web UI and desktop app. No sandbox: commands run with your permissions; weaker models do better with traditional harnesses. (`microsoft`, `harness`, `bash`, `minimalist-agent`)
- **[learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)** - 17-lesson course on agent harness engineering modeled on Claude Code: each chapter (agent loop, tool use, permissions, hooks, todos, subagents, skill loading, compaction, memory, tasks, cron, teams, MCP) adds one mechanism in Python code.py, ending in an integrated harness. (`claude-code`, `harness`, `education`, `tutorial`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="agentic-tooling"></a>

## 🧰 Agentic Tooling & Memory

*30 entries · Memory, search, browsers, and tools that agents use while they work.*

- **[Claude-Mem](https://github.com/thedotmack/claude-mem)** - Persistent memory for coding agents that captures what happens during sessions, compresses it, and injects relevant context into later sessions. (`memory`, `context`, `claude-code`)
- **[Firecrawl](https://github.com/firecrawl/firecrawl)** - Knowledge infrastructure that lets agents search, read, and act on the web, returning clean content through an API, SDKs, and MCP. (`web-scraping`, `crawling`, `mcp`, `agent-data`)
- **[Agent Reach](https://github.com/Panniantong/Agent-Reach)** - Gives AI agents search and read access to X, Reddit, YouTube, GitHub, Bilibili, and other platforms they cannot reach on their own. (`web-access`, `search`, `agent-infrastructure`)
- **[Supermemory](https://github.com/supermemoryai/supermemory)** - Fast, scalable memory and context engine with a Memory API for AI apps that can run fully locally. (`memory`, `context-engine`, `long-term-memory`)
- **[Hindsight](https://github.com/hindsightai/hindsight)** - Agent memory system that learns from experience, organizing facts and reflections so agents improve over time. (`memory`, `learning`, `agents`)
- **[OpenViking](https://github.com/volcengine/OpenViking)** - Self-evolving context database for AI agents that unifies agent memory, knowledge RAG, and skills. (`context-database`, `memory`, `rag`, `skills`)
- **[Zep](https://github.com/getzep/zep)** - Official Zep repository with examples and integrations for Zep's temporal knowledge-graph agent memory, built on Graphiti. (`memory`, `knowledge-graph`, `temporal`, `examples`)
- **[Memvid](https://github.com/memvid/memvid)** - Serverless, single-file memory layer for AI agents that replaces complex RAG pipelines with portable long-term memory. (`memory`, `single-file`, `retrieval`)
- **[MemOS](https://github.com/MemTensor/MemOS)** - Self-evolving memory operating system for LLMs and agents with hybrid retrieval and cross-task skill reuse. (`memory`, `memory-os`, `hybrid-retrieval`)
- **[Honcho](https://github.com/plastic-labs/honcho)** - Memory library for building stateful agents that model users and personalize interactions over time. (`memory`, `stateful-agents`, `personalization`)
- **[Basic Memory](https://github.com/basicmachines-co/basic-memory)** - Local-first knowledge base that stores AI memory as Markdown so assistants like Claude remember projects across conversations via MCP. (`memory`, `markdown`, `mcp`, `local-first`)
- **[Skyvern](https://github.com/Skyvern-AI/skyvern)** - Automates browser-based workflows with LLMs and computer vision, handling sites without brittle scripted selectors. (`browser-automation`, `computer-vision`, `workflows`)
- **[OSWorld](https://github.com/xlang-ai/OSWorld)** - NeurIPS 2024 benchmark and real computer environments for evaluating multimodal agents on open-ended desktop tasks. (`benchmark`, `computer-use`, `gui-agents`, `evaluation`)
- **[OmniParser](https://github.com/microsoft/OmniParser)** - Screen parsing tool from Microsoft that turns UI screenshots into structured elements for pure-vision GUI agents. (`screen-parsing`, `gui-agents`, `computer-use`, `vision`)
- **[Agent S](https://github.com/simular-ai/Agent-S)** - Open-source computer-use agent framework that plans and acts across desktop GUIs using experience-augmented reasoning. (`computer-use`, `gui-agents`, `desktop`)
- **[Agent Desktop](https://github.com/vercel-labs/agent-desktop)** - Vercel Labs CLI that gives AI agents computer-use control over the desktop. (`computer-use`, `cli`, `desktop-automation`)
- **[Browser Harness](https://github.com/browser-use/browser-harness)** - Lets coding agents like Claude Code, Codex, or Cursor drive your real, logged-in Chrome browser. (`browser-automation`, `chrome`, `coding-agents`)
- **[Lightpanda](https://github.com/lightpanda-io/browser)** - Headless browser built for AI agents and automation, offering a lightweight alternative to Chromium for agent browsing and scraping. (`headless-browser`, `automation`, `scraping`)
- **[Crawl4AI](https://github.com/unclecode/crawl4ai)** - Apache-2.0, self-hostable open-source web crawler that produces clean, LLM-ready Markdown for AI agents and RAG. (`web-crawling`, `scraping`, `markdown`, `rag`)
- **[Jina Reader](https://github.com/jina-ai/reader)** - Converts any URL into LLM-friendly input by prefixing it with https://r.jina.ai/. (`reader`, `web-to-markdown`, `scraping`)
- **[Tavily MCP Server](https://github.com/tavily-ai/tavily-mcp)** - Production-ready MCP server giving agents Tavily's real-time web search, extraction, mapping, and crawling. (`mcp`, `web-search`, `extraction`)
- **[Exa MCP Server](https://github.com/exa-labs/exa-mcp-server)** - Official Exa MCP server that gives agents neural web search and crawling tools. (`mcp`, `web-search`, `crawling`)
- **[SearXNG](https://github.com/searxng/searxng)** - Free, self-hostable, privacy-respecting metasearch engine commonly wired into agents as a search backend. (`metasearch`, `search`, `self-hosted`, `privacy`)
- **[Pipecat](https://github.com/pipecat-ai/pipecat)** - Open-source framework for building voice agents, multimodal apps, and realtime AI pipelines. (`voice-agents`, `realtime`, `multimodal`, `pipelines`)
- **[LiveKit Agents](https://github.com/livekit/agents)** - Framework for building realtime voice AI agents with speech, video, and telephony over LiveKit's WebRTC infrastructure. (`voice-agents`, `realtime`, `webrtc`)
- **[Ultravox](https://github.com/fixie-ai/ultravox)** - Fast multimodal speech-language model that understands audio directly for low-latency, real-time voice agents. (`voice`, `speech-llm`, `multimodal`, `realtime`)
- **[Composio](https://github.com/ComposioHQ/composio)** - Agent tool platform providing 1000+ toolkits with tool search, authentication, context management, and a sandboxed workbench. (`tool-use`, `integrations`, `auth`, `mcp`)
- **[Arcade MCP](https://github.com/ArcadeAI/arcade-mcp)** - MCP server framework and tool-development library from Arcade for building custom, authenticated tools for agents. (`mcp`, `tool-use`, `auth`)
- **[Vercel Labs UI](https://github.com/vercel-labs/ui)** - Library of composable behaviors enabling AI agents to build, inspect, and drive next-generation interactive user interfaces. (`vercel`, `ui`, `agentic-ui`, `sdk`)
- **[rtk](https://github.com/rtk-ai/rtk)** - Rust CLI that hooks into 18 coding agents (Claude Code, Cursor, Copilot, etc.) to rewrite shell commands and compress their output; claims up to 90% less command output, not total tokens or cost. Full edition adds a pipeline engine; a separate proxy daemon is BUSL-1.1. (`rust`, `cli`, `token-optimization`, `hooks`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="skills-and-plugins"></a>

## 🧩 Skills & Plugins

*53 entries · Portable skills, plugin marketplaces, and project instruction files.*

- **[Anthropic Agent Skills](https://github.com/anthropics/skills)** - Anthropic's public Agent Skills, including document skills (docx, pdf, pptx, xlsx), each a folder with a SKILL.md. (`anthropic`, `skills`, `agent-skills`)
- **[Claude Code Official Plugins](https://github.com/anthropics/claude-plugins-official)** - Anthropic-maintained marketplace of Claude Code plugins, installed with /plugin install. (`anthropic`, `claude-code`, `plugins`)
- **[Grok Build Plugin Marketplace](https://github.com/xai-org/plugin-marketplace)** - Official marketplace cataloging Grok Build plugins that bundle skills, commands, agents, hooks, MCP servers, and LSP configs. (`grok-build`, `plugins`, `marketplace`)
- **[Grok Build Community Plugins](https://github.com/cursor/community-plugins)** - Source for the Grok Build Directory, the directory of plugins submitted by the Grok Build (formerly Cursor) community. (`grok-build`, `plugins`, `community`)
- **[OpenAI Plugins](https://github.com/openai/plugins)** - OpenAI's official plugin repository and default Codex plugin marketplace, bundling skills, app integrations, and MCP configs. (`openai`, `codex`, `plugins`)
- **[OpenAI Community Plugins](https://github.com/openai/community-plugins)** - Public, Git-backed marketplace of Codex plugins packaged with manifests, setup guides, tests, and licenses. (`openai`, `codex`, `plugins`)
- **[Agent Skills Specification](https://github.com/agentskills/agentskills)** - Open standard for portable agent skills (a folder with SKILL.md), adopted by Claude, Codex, and Grok Build. (`agent-skills`, `standard`)
- **[AGENTS.md](https://github.com/agentsmd/agents.md)** - Open Markdown format for giving coding agents project instructions, supported by Codex, Grok Build, Claude Code, and others. (`agents-md`, `standard`, `rules`)
- **[Superpowers](https://github.com/obra/superpowers)** - Agentic skills framework and development methodology (brainstorming, planning, TDD, debugging) for coding agents. (`skills`, `methodology`, `coding-agent`)
- **[Hugging Face Skills](https://github.com/huggingface/skills)** - Agent skills that give agents access to the Hugging Face ecosystem, such as datasets, training, and model publishing. (`huggingface`, `skills`)
- **[Trail of Bits Skills](https://github.com/trailofbits/skills)** - Security research, vulnerability detection, and audit workflow skills for coding agents. (`security`, `skills`, `audit`)
- **[Vercel Agent Skills](https://github.com/vercel-labs/agent-skills)** - Vercel's official collection of agent skills for React, Next.js, and web projects. (`vercel`, `skills`, `react`)
- **[Cloudflare Skills](https://github.com/cloudflare/skills)** - Skills for teaching agents how to build on Cloudflare Workers and related products. (`cloudflare`, `skills`)
- **[Grok Build Skills & Plugins](https://docs.grok.com/build/features/skills-plugins-marketplaces)** - Official docs on Grok Build skills, plugin formats, and git-hosted marketplaces. (`grok-build`, `skills`, `plugins`)
- **[Grok Build Project Rules](https://docs.grok.com/build/features/project-rules)** - Docs on configuring Grok Build with AGENTS.md, .grok/rules/, and .cursor/rules/*.mdc rule files. (`grok-build`, `rules`, `agents-md`)
- **[ECC (Everything Claude Code)](https://github.com/affaan-m/ECC)** - Agent harness performance system with 72 agents, 329 skills, hooks, rules, continuous-learning instincts, a memory vault, and AgentShield security scanning for Claude Code, Codex, and more. (`ecc`, `claude-code`, `skills`, `agents`, `hooks`, `memory`)
- **[Matt Pocock's Skills](https://github.com/mattpocock/skills)** - Small, composable agent skills for real engineering work, designed to be adapted rather than to take over the development process. (`skills`, `engineering`, `agents`)
- **[Addy Osmani's Agent Skills](https://github.com/addyosmani/agent-skills)** - Production-grade engineering skills that encode senior-engineer workflows and quality gates across define, plan, build, verify, review, and ship. (`skills`, `engineering`, `quality-gates`)
- **[gstack](https://github.com/garrytan/gstack)** - Garry Tan's skill stack for shipping agent-written code: review, browser QA, a destructive-command guard, and PRs that carry their own evidence. (`skills`, `code-review`, `qa`, `claude-code`, `codex`)
- **[Ponytail](https://github.com/DietrichGebert/ponytail)** - Agent skill that pushes coding agents toward the smallest change that works, cutting code, time, and tokens while keeping risky logic tested. (`skills`, `minimalism`, `tokens`, `claude-code`)
- **[Taste Skill](https://github.com/Leonxlnx/taste-skill)** - Design-taste skills that help coding agents lay out, write, and browser-check websites, portfolios, and dashboards instead of generic UI. (`skills`, `design`, `frontend`, `anti-slop`)
- **[Impeccable](https://github.com/pbakaus/impeccable)** - Design-vocabulary skills that steer coding agents away from generic output, with critique and audit commands to check the result. (`skills`, `design`, `anti-slop`)
- **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** - Agent skill that supplies design intelligence for building professional UI/UX across multiple platforms and frameworks. (`skills`, `design`, `ui-ux`)
- **[Karpathy-Inspired Claude Code Guidelines](https://github.com/multica-ai/andrej-karpathy-skills)** - A single CLAUDE.md guideline file that curbs common LLM coding pitfalls, derived from Andrej Karpathy's observations on coding with LLMs. (`claude-md`, `guidelines`, `claude-code`)
- **[GitHub Spec Kit](https://github.com/github/spec-kit)** - Open-source toolkit that gives AI coding agents spec-driven development processes, reusable templates, and documented outcomes. (`spec-driven`, `sdd`, `process`, `copilot`)
- **[The Agency (Agency Agents)](https://github.com/msitarzewski/agency-agents)** - Roster of specialized AI agent personas with defined processes and deliverables, installable into Claude Code, Cursor, Codex, Gemini, and more. (`agents`, `personas`, `subagents`)
- **[Claude HUD](https://github.com/jarrodwatts/claude-hud)** - Claude Code plugin that keeps context usage, rate limits, active tools, running agents, and todo progress visible below the input. (`plugin`, `claude-code`, `statusline`, `observability`)
- **[Fabric](https://github.com/danielmiessler/Fabric)** - Open-source prompt-pattern framework that packages crowdsourced prompts as reusable, composable patterns you can run from the CLI or pipe into any workflow. (`prompt-patterns`, `prompts`, `cli`, `framework`)
- **[Vercel Skills CLI](https://github.com/vercel-labs/skills)** - Vercel's `npx skills` CLI to install and update Agent Skills across Claude Code, Codex, Cursor and 70+ agents. Safety: install by full owner/repo from vendor docs, not skills.sh lists; avoid -y; disabling telemetry also skips audits; suspect skills bundling node_modules. (`skill-installer`, `agent-skills`, `cli`, `vercel`)
- **[OpenSkills](https://github.com/numman-ali/openskills)** - Universal skills loader that installs Anthropic-style SKILL.md skills into any AI coding agent and syncs them into an AGENTS.md manifest. (`skill-installer`, `agent-skills`, `agents-md`, `cli`)
- **[BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD)** - Agile AI-driven development method delivered as installable agents, workflows, and slash commands that carry a project from brainstorming and PRD through implementation. (`workflow`, `agents`, `slash-commands`, `methodology`)
- **[OpenSpec](https://github.com/Fission-AI/OpenSpec)** - Spec-driven development toolkit that gives AI coding assistants proposal, apply, and archive commands backed by versioned specs and change deltas. (`spec-driven`, `workflow`, `slash-commands`, `planning`)
- **[Claude Task Master](https://github.com/eyaltoledano/claude-task-master)** - AI-powered task-management system, available as a CLI and MCP server, that parses PRDs into dependency-ordered tasks for Cursor, Claude Code, and other coding agents. (`task-management`, `workflow`, `mcp`, `prd`)
- **[wshobson/agents](https://github.com/wshobson/agents)** - Large plugin marketplace of agents, skills, and commands written once in Markdown and generated with validation for Claude Code, Codex CLI, Cursor, OpenCode, and Copilot. (`plugins`, `subagents`, `marketplace`, `commands`)
- **[Claude Code Templates](https://github.com/davila7/claude-code-templates)** - Open-source registry and CLI for browsing and installing Claude Code agents, slash commands, skills, hooks, MCP configs, and settings templates. (`registry`, `cli`, `hooks`, `slash-commands`)
- **[Google Agent Skills](https://github.com/google/skills)** - Google's official Agent Skills that ground coding agents in Google products and technologies such as Google Cloud. (`google`, `agent-skills`, `official`, `cloud`)
- **[Microsoft Skills](https://github.com/microsoft/skills)** - Microsoft's skills, MCP servers, custom agents, and AGENTS.md guidance that ground coding agents in Microsoft SDKs and Azure services. (`microsoft`, `agent-skills`, `agents-md`, `azure`)
- **[Obsidian Skills](https://github.com/obsidianmd/obsidian-skills)** - Official Obsidian agent skills that teach agents to work with Obsidian vaults and open formats such as Markdown, Bases, and JSON Canvas. (`obsidian`, `agent-skills`, `markdown`, `knowledge-base`)
- **[Marketing Skills](https://github.com/coreyhaines31/marketingskills)** - Marketing skill pack for Claude Code and other agents covering conversion optimization, copywriting, SEO, analytics, and growth engineering. (`marketing`, `agent-skills`, `seo`, `copywriting`)
- **[Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills)** - Large library of validated scientific Agent Skills plus scientific database integrations spanning biology, chemistry, medicine, and data analysis. (`science`, `agent-skills`, `research`, `bioinformatics`)
- **[Humanizer](https://github.com/blader/humanizer)** - Agent skill that detects and removes telltale signs of AI-generated writing so edited text reads as natural, human-written prose. (`writing`, `agent-skills`, `editing`, `style`)
- **[Caveman](https://github.com/JuliusBrussee/caveman)** - Token-saving skill and local proxy for coding agents that produces shorter answers and compresses tool output while keeping the originals recoverable. (`token-efficiency`, `agent-skills`, `proxy`, `context`)
- **[Context Mode](https://github.com/mksglu/context-mode)** - Local plugin and hooks kit that sandboxes large tool outputs and indexes them with SQLite FTS5 so coding agents keep bulky results out of the context window. (`hooks`, `plugin`, `context-engineering`, `sqlite`)
- **[NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)** - Security scanner that inspects Agent Skills and MCP skills for vulnerabilities, malicious patterns, prompt injection, data exfiltration, and supply-chain risks before installation. (`security`, `scanner`, `agent-skills`, `supply-chain`)
- **[Grok Build Plugin for Claude Code](https://github.com/xai-org/grok-build-plugin-cc)** - Official xAI Claude Code plugin that delegates code reviews, rescue tasks, and session transfer to the Grok Build CLI. (`grok-build`, `plugin`, `claude-code`, `code-review`)
- **[Unslop](https://github.com/heydamir/unslop)** - Claude skill that refactors generic, vibecoded AI-generated interfaces into intentional, well-crafted UI designs. (`claude`, `skill`, `ui`, `design`)
- **[Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model)** - Google open-source plugin for designing and reviewing software collaboratively with AI coding agents. (`google`, `plugin`, `design`, `code-review`)
- **[FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill)** - Local video editor skill and MCP server exposing 41 FFmpeg tools with a machine-readable contract for Claude Code and coding agents. (`claude-code`, `skill`, `mcp`, `ffmpeg`, `video`)
- **[OpenAI Codex Skills](https://github.com/openai/skills)** [deprecated] - Deprecated Codex skills catalog, superseded by openai/plugins. Still holds 44 SKILL.md skills: 5 in skills/.system (skill-creator, skill-installer, imagegen...) and 39 in skills/.curated (Figma, Playwright, deploy, security, Notion...); .experimental is empty. (`openai`, `codex`, `skills`, `deprecated`)
- **[Anthropic Knowledge Work Plugins](https://github.com/anthropics/knowledge-work-plugins)** - Anthropic plugin marketplace for Claude Cowork/Code: 17 role plugins (sales, finance, legal, data, engineering, HR, small-business...) plus 5 in partner-built/, bundling skills, slash commands and MCP connectors; marketplace.json lists 123 plugins, many external. (`anthropic`, `claude`, `plugins`, `cowork`, `marketplace`)
- **[Claude Community Plugins](https://github.com/anthropics/claude-plugins-community)** [deprecated] - Deprecated read-only mirror of Claude's community plugin marketplace: marketplace.json lists 2,272 plugins synced nightly from Anthropic's review; only 6 plugin folders are in the repo. README says it will be archived and deleted; use claude.ai/plugins. (`anthropic`, `claude-code`, `plugins`, `marketplace`, `deprecated`)
- **[Jane Street Agent Skills](https://github.com/janestreet/agent_skills)** - Jane Street's agent skills repo, which currently holds exactly one skill: socratic-tutor, a strict personal tutor that runs a diagnostic, tracks 4-10 subskills on a 0-5 skill map, asks one question at a time, interleaves spaced review, and ends with a final assessment. (`agent-skills`, `tutoring`, `socratic-method`, `education`)
- **[Stitch Skills](https://github.com/google-labs-code/stitch-skills)** - 16 Agent Skills for Google Stitch in three skill-only plugins: stitch-design (generate designs, extract HTML/DESIGN.md), stitch-build (React, shadcn/ui, React Native, Remotion) and stitch-utilities (design-md, prompts, stitch-loop). Requires the Stitch MCP server. (`google-labs`, `agent-skills`, `mcp`, `ui-design`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="sdks-and-apis"></a>

## 📦 SDKs & APIs

*40 entries · Client libraries, HTTP APIs, and gateways for calling models.*

- **[Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python)** - Official Python client library for the Claude API. (`anthropic`, `sdk`, `python`)
- **[Anthropic TypeScript SDK](https://github.com/anthropics/anthropic-sdk-typescript)** - Official TypeScript/JavaScript client library for the Claude API. (`anthropic`, `sdk`, `typescript`)
- **[Anthropic Rust SDK](https://github.com/anthropics/anthropic-sdk-rust)** [beta] - Official Rust client for the Claude API, in public beta since December 16, 2026, with streaming, structured outputs, and OpenTelemetry tracing. (`anthropic`, `sdk`, `rust`)
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Official Python library for the OpenAI API with sync and async clients. (`openai`, `sdk`, `python`)
- **[OpenAI Node SDK](https://github.com/openai/openai-node)** - Official JavaScript/TypeScript library for the OpenAI API. (`openai`, `sdk`, `typescript`)
- **[Vercel AI SDK](https://github.com/vercel/ai)** - Provider-agnostic TypeScript toolkit for building AI apps and agents across OpenAI, Anthropic, and other providers. (`ai-sdk`, `typescript`, `multi-provider`)
- **[LiteLLM](https://github.com/BerriAI/litellm)** - SDK and proxy exposing 100+ LLM providers through one OpenAI-compatible interface. (`litellm`, `gateway`, `proxy`)
- **[Portkey AI Gateway](https://github.com/Portkey-AI/gateway)** - Fast AI gateway routing to 200+ LLMs with fallbacks, retries, caching, and guardrails. (`gateway`, `router`, `multi-provider`)
- **[xAI Python SDK](https://github.com/xai-org/xai-sdk-python)** - Official xAI Python SDK for Grok models, including chat, tools, and structured outputs. (`xai`, `grok`, `sdk`, `python`)
- **[Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview)** [beta] - Anthropic-hosted agent harness (beta) with managed sandboxes, sessions, built-in tools, and MCP support. (`anthropic`, `managed-agents`)
- **[Grok Build TypeScript SDK](https://docs.grok.com/build/agents-window/sdk/typescript)** - TypeScript SDK for creating and managing local and cloud Grok Build agents programmatically. (`grok-build`, `sdk`, `typescript`)
- **[Grok Build Cloud Agents API](https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints)** [beta] - REST API (public beta) to create cloud agents, enqueue runs, and manage automations. (`grok-build`, `api`, `cloud-agents`)
- **[OpenAI Agents API](https://developers.openai.com/api/docs/guides/agents-api/overview)** [beta] - Public-beta managed Codex harness API for durable cloud agent sessions with sandboxed execution and MCP tools. (`openai`, `agents-api`)
- **[OpenAI Responses API](https://developers.openai.com/api/reference/responses/overview/)** - OpenAI's primary API for generating model responses with built-in tools, state, and streaming. (`openai`, `responses-api`)
- **[OpenAI Decisions API](https://developers.openai.com/api/docs/guides/decisions)** - API that answers typed predicate, choice, and score questions over text, image, or JSON input. (`openai`, `decisions-api`, `classification`)
- **[GPT-Live API](https://developers.openai.com/api/docs/guides/live)** - Full-duplex realtime sessions; GPT-Live-1.2 (December 18, 2026) adds live video input over WebRTC. (`openai`, `realtime`, `voice`, `video`)
- **[Bifrost](https://github.com/maximhq/bifrost)** - High-performance open-source AI gateway that fronts LLMs, MCP servers, and agents behind one OpenAI-compatible API with failover, load balancing, and semantic caching. (`gateway`, `proxy`, `routing`, `caching`)
- **[New API](https://github.com/QuantumNous/new-api)** - Self-hosted LLM gateway offering OpenAI-, Claude-, and Gemini-compatible APIs with model routing, access control, usage tracking, and cost accounting. (`gateway`, `self-hosted`, `routing`, `cost-management`)
- **[RouteLLM](https://github.com/lm-sys/RouteLLM)** - Framework from LMSYS for serving and evaluating learned LLM routers that cut cost by sending easy queries to cheaper models. (`routing`, `cost-optimization`, `gateway`)
- **[vLLM Semantic Router](https://github.com/vllm-project/semantic-router)** - Open, programmable decision layer that routes requests across models and compute based on semantic signals. (`routing`, `semantic`, `gateway`)
- **[Envoy AI Gateway (Agent Router)](https://github.com/theagentrouter/agent-router)** - Envoy Gateway-based control plane for unified, governed access to generative AI services across providers. (`gateway`, `envoy`, `kubernetes`, `routing`)
- **[agentgateway](https://github.com/agentgateway/agentgateway)** - Rust-based agentic proxy purpose-built for securing and routing traffic to AI agents, LLM providers, and MCP servers. (`proxy`, `mcp`, `agents`, `rust`)
- **[Plano](https://github.com/katanemo/plano)** - AI-native proxy and data plane for agentic apps with smart LLM routing, observability, orchestration, and guardrails. (`proxy`, `routing`, `agents`, `observability`)
- **[Instructor](https://github.com/567-labs/instructor)** - Popular library for extracting validated, typed structured outputs from LLMs using Pydantic models, with retries and streaming. (`structured-output`, `pydantic`, `validation`)
- **[Outlines](https://github.com/dottxt-ai/outlines)** - Structured generation library that constrains LLM decoding to JSON schemas, regexes, and grammars for guaranteed-valid outputs. (`structured-output`, `constrained-decoding`, `json-schema`)
- **[Guidance](https://github.com/guidance-ai/guidance)** - Guidance language for controlling LLM generation with interleaved templates, regex constraints, and token-level steering. (`constrained-decoding`, `prompting`, `structured-output`)
- **[llguidance](https://github.com/guidance-ai/llguidance)** - Super-fast grammar-constrained decoding engine that powers structured outputs in Guidance and other inference stacks. (`constrained-decoding`, `grammar`, `structured-output`, `rust`)
- **[XGrammar](https://github.com/mlc-ai/xgrammar)** - Fast, portable structured-generation engine for grammar-constrained decoding used by major LLM serving frameworks. (`constrained-decoding`, `grammar`, `structured-output`, `inference`)
- **[BAML](https://github.com/BoundaryML/baml)** - Domain-specific language for defining type-safe LLM functions and structured outputs with generated clients for multiple languages. (`structured-output`, `dsl`, `type-safe`, `prompting`)
- **[LMQL](https://github.com/eth-sri/lmql)** - Query language for constraint-guided, efficient LLM programming that combines prompting with output constraints. (`constrained-decoding`, `dsl`, `prompting`)
- **[Mirascope](https://github.com/Mirascope/mirascope)** - Lightweight, Pythonic 'anti-framework' toolkit for calling multiple LLM providers with typed prompts, structured outputs, and tools. (`sdk`, `multi-provider`, `python`, `structured-output`)
- **[Rig](https://github.com/0xPlaygrounds/rig)** - Modular Rust library for building LLM applications and agents with a unified provider interface, tools, and vector-store integrations. (`rust`, `sdk`, `multi-provider`, `agents`)
- **[Genkit](https://github.com/genkit-ai/genkit)** - Google's open-source framework for building agentic apps in JavaScript, Go, Dart, and Python with a unified model plugin API and dev UI. (`framework`, `multi-provider`, `google`, `agents`)
- **[any-llm](https://github.com/mozilla-ai/any-llm)** - Mozilla.ai library that talks to any LLM provider through a single, consistent Python interface. (`sdk`, `multi-provider`, `python`)
- **[LLM](https://github.com/simonw/llm)** - Simon Willison's CLI and Python library for accessing many LLMs through plugins, with prompt logging and embeddings support. (`cli`, `multi-provider`, `plugins`, `python`)
- **[GPTCache](https://github.com/zilliztech/GPTCache)** - Semantic cache for LLM calls that stores and reuses similar responses to cut latency and cost, with LangChain and LlamaIndex integrations. (`caching`, `semantic`, `cost-optimization`)
- **[Magpie](https://github.com/yetone/magpie)** - Local router that pools existing Claude, ChatGPT, Copilot, GLM, and Kimi coding plans so any agent can draw from them. (`router`, `proxy`, `coding-agents`, `multi-provider`)
- **[OmniRoute](https://github.com/cheaper-inference/OmniRoute)** - Unified OpenAI-compatible inference router spanning hundreds of providers and free-tier models with smart routing and fallback. (`router`, `openai-compatible`, `inference`, `multi-provider`)
- **[Claude Code Router](https://github.com/musistudio/claude-code-router)** - Local control plane for Claude Code and AI agents to route across models, fuse capabilities, and orchestrate tools locally. (`claude-code`, `router`, `local`, `control-plane`)
- **[MCP Rust SDK](https://github.com/modelcontextprotocol/rust-sdk)** - Official Rust MCP SDK (RMCP) built on tokio: the `rmcp` core crate plus `rmcp-macros` for tool implementations, implementing spec 2026-07-28 while staying compatible with 2025-11-25, for building MCP servers and clients. (`mcp`, `rust`, `sdk`, `protocol`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="agent-frameworks"></a>

## 🕸️ Agent Frameworks & Orchestration

*40 entries · Libraries for tools, handoffs, workflows, and multi-step orchestration.*

- **[Claude Agent SDK (Python)](https://github.com/anthropics/claude-agent-sdk-python)** - Python SDK for building agents on the Claude Code agent loop, with custom tools, hooks, MCP, and sessions. (`anthropic`, `agent-sdk`, `python`)
- **[Claude Agent SDK (TypeScript)](https://github.com/anthropics/claude-agent-sdk-typescript)** - TypeScript SDK for building agents with the Claude Code harness. (`anthropic`, `agent-sdk`, `typescript`)
- **[OpenAI Agents SDK (Python)](https://github.com/openai/openai-agents-python)** - Lightweight framework for multi-agent workflows with agents, handoffs, guardrails, sessions, and tracing. (`openai`, `agents-sdk`, `python`)
- **[OpenAI Agents SDK (TypeScript)](https://github.com/openai/openai-agents-js)** - TypeScript Agents SDK for multi-agent, sandbox, and realtime voice agents. (`openai`, `agents-sdk`, `typescript`)
- **[LangGraph](https://github.com/langchain-ai/langgraph)** - Low-level orchestration framework for stateful, long-running agents as graphs. (`langgraph`, `orchestration`)
- **[LangChain](https://github.com/langchain-ai/langchain)** - Framework for building LLM apps and agents with models, tools, retrieval, and middleware. (`langchain`, `framework`)
- **[PydanticAI](https://github.com/pydantic/pydantic-ai)** - Type-safe Python agent framework from the Pydantic team with structured outputs and tool calling. (`pydantic`, `agents`, `python`)
- **[CrewAI](https://github.com/crewAIInc/crewAI)** - Framework for orchestrating role-playing autonomous agents that collaborate on tasks. (`crewai`, `multi-agent`)
- **[Mastra](https://github.com/mastra-ai/mastra)** - TypeScript framework for agents, workflows, memory, and evals. (`mastra`, `typescript`, `agents`)
- **[AutoGen](https://github.com/microsoft/autogen)** - Microsoft framework for programming multi-agent conversational applications. (`autogen`, `multi-agent`)
- **[smolagents](https://github.com/huggingface/smolagents)** - Minimal Hugging Face library for agents that act by writing and executing Python code. (`smolagents`, `code-agents`)
- **[Google Agent Development Kit](https://github.com/google/adk-python)** - Google's code-first Python toolkit for building, evaluating, and deploying agents. (`google`, `adk`, `agents`)
- **[Strands Agents](https://github.com/strands-agents/harness-sdk)** - Open-source SDK for production AI agents in Python and TypeScript, model- and cloud-agnostic. (`strands`, `agents`, `sdk`)
- **[LlamaIndex](https://github.com/run-llama/llama_index)** - Framework for building agents and RAG pipelines over private and enterprise data. (`llamaindex`, `rag`, `agents`)
- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** - Nous Research's self-improving agent with a built-in learning loop that creates skills from experience, searches past conversations, and runs anywhere. (`agent`, `self-improving`, `memory`, `nous-research`)
- **[OpenClaw](https://github.com/openclaw/openclaw)** - Open-source personal AI assistant that runs on your own hardware and meets you in WhatsApp, Slack, Telegram, Discord, and 20+ other channels. (`assistant`, `self-hosted`, `messaging`, `plugins`)
- **[Paperclip](https://github.com/paperclipai/paperclip)** - Open-source orchestration app for teams of AI agents, with org charts, goals, budgets, governance, and cost tracking in one dashboard. (`orchestration`, `multi-agent`, `governance`)
- **[AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)** - Platform for building and running teams of AI agents for research, content, sales, and recurring operations, self-hostable or managed. (`agents`, `automation`, `workflow`)
- **[Microsoft Agent Framework](https://github.com/microsoft/agent-framework)** - Microsoft's production 1.0 framework, the successor to Semantic Kernel and AutoGen, for building agents and graph-based multi-agent workflows in Python and .NET. (`multi-agent`, `workflows`, `python`, `dotnet`)
- **[Agno](https://github.com/agno-agi/agno)** - High-performance Python framework and platform (formerly Phidata) for building, running, and managing multi-agent systems with memory, knowledge, and tools. (`multi-agent`, `python`, `memory`, `platform`)
- **[MetaGPT](https://github.com/FoundationAgents/MetaGPT)** - Multi-agent framework that assigns software-company roles to LLM agents and coordinates them through standardized operating procedures. (`multi-agent`, `role-playing`, `software-engineering`)
- **[CAMEL](https://github.com/camel-ai/camel)** - Pioneering research-driven multi-agent framework for role-playing communication, agent societies, and studying scaling laws of agents. (`multi-agent`, `role-playing`, `research`)
- **[AgentScope](https://github.com/agentscope-ai/agentscope)** - Agent-oriented programming framework from Alibaba for building, running, and observing transparent multi-agent applications, with distributed execution support. (`multi-agent`, `python`, `distributed`)
- **[ChatDev](https://github.com/OpenBMB/ChatDev)** - Multi-agent collaboration platform (ChatDev 2.0) that orchestrates LLM agents through configurable workflows for software development and general tasks. (`multi-agent`, `workflows`, `software-engineering`)
- **[OWL](https://github.com/camel-ai/owl)** - CAMEL-based multi-agent framework that trains and orchestrates agent workforces for real-world task automation. (`multi-agent`, `workforce`, `task-automation`)
- **[DeerFlow](https://github.com/bytedance/deer-flow)** - ByteDance's open-source long-horizon SuperAgent that orchestrates sub-agents with sandboxes, memory, skills, and tools for research and coding tasks lasting minutes to hours. (`multi-agent`, `subagents`, `long-horizon`, `research`)
- **[AG2](https://github.com/ag2ai/ag2)** - Community-maintained continuation of the original AutoGen project, focused on conversational multi-agent collaboration. (`multi-agent`, `conversational`, `autogen`)
- **[VoltAgent](https://github.com/VoltAgent/voltagent)** - Open-source TypeScript agent framework and engineering platform with workflows, memory, MCP support, and built-in observability. (`typescript`, `workflows`, `mcp`, `observability`)
- **[Google ADK for Go](https://github.com/google/adk-go)** - Google's code-first Go toolkit for building, evaluating, and deploying multi-agent systems, complementing the Python ADK. (`go`, `multi-agent`, `google`)
- **[Eino](https://github.com/cloudwego/eino)** - CloudWeGo's Go framework for LLM applications with component orchestration, graph composition, and agent patterns. (`go`, `orchestration`, `graphs`)
- **[Koog](https://github.com/JetBrains/koog)** - JetBrains' Kotlin/JVM framework for building predictable, fault-tolerant AI agents with graph-based strategies. (`kotlin`, `jvm`, `graphs`)
- **[Google ADK for TypeScript](https://github.com/google/adk-js)** - Google's code-first TypeScript toolkit for building, evaluating, and deploying multi-agent systems, complementing the Python ADK. (`typescript`, `multi-agent`, `google`)
- **[Apache Burr](https://github.com/apache/burr)** - State-machine framework for building, tracking, and persisting decision-making and agent applications as state machines. (`state-machine`, `stateful-agents`, `python`)
- **[Agent2Agent (A2A) Protocol](https://github.com/a2aproject/A2A)** - Open protocol and specifications from the Linux Foundation project for interoperability and communication between independent agentic applications. (`protocol`, `interoperability`, `multi-agent`)
- **[Trigger.dev](https://github.com/triggerdotdev/trigger.dev)** - Open-source platform for building and deploying durable background tasks and long-running AI agents in TypeScript. (`durable-execution`, `typescript`, `background-jobs`)
- **[Inngest](https://github.com/inngest/inngest)** - Durable workflow orchestration platform that runs stateful step functions and AI agent workflows with retries and event-driven triggers. (`durable-execution`, `workflows`, `event-driven`)
- **[Hatchet](https://github.com/hatchet-dev/hatchet)** - Distributed orchestration engine for background tasks, AI agents, and durable workflows built on Postgres. (`durable-execution`, `orchestration`, `postgres`)
- **[DBOS Transact (Python)](https://github.com/dbos-inc/dbos-transact-py)** - Lightweight durable-execution library that makes Python programs and agent workflows crash-proof using Postgres-backed checkpoints. (`durable-execution`, `python`, `postgres`, `library`)
- **[Ruflo](https://github.com/ruvnet/ruflo)** - Multi-agent harness and orchestration runtime for deploying collaborative agent swarms and coordinating autonomous workflows. (`multi-agent`, `swarms`, `orchestration`, `harness`)
- **[SoduWork](https://github.com/mdiri-ai/SoduWork)** - Self-hosted, multi-harness, multi-agent engine built for engineering teams running collaborative AI agents. (`multi-agent`, `self-hosted`, `teams`, `orchestration`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="rag-and-knowledge"></a>

## 📚 RAG, Vector DBs & Knowledge

*26 entries · Vector databases, retrieval pipelines, and document parsing for grounded answers.*

- **[MarkItDown](https://github.com/microsoft/markitdown)** - Lightweight Python utility from Microsoft that converts Office documents, PDFs, HTML, and other files into Markdown for LLM pipelines. (`markdown`, `document-conversion`, `rag`)
- **[Qdrant](https://github.com/qdrant/qdrant)** - High-performance Rust vector database and search engine with filtering, quantization, and hybrid sparse-dense retrieval. (`vector-database`, `hybrid-search`, `rust`, `retrieval`)
- **[Milvus](https://github.com/milvus-io/milvus)** - Cloud-native distributed vector database built for billion-scale approximate nearest neighbor search. (`vector-database`, `distributed`, `ann`, `scalability`)
- **[Weaviate](https://github.com/weaviate/weaviate)** - Open-source vector database that stores objects alongside vectors and supports hybrid keyword-vector search and built-in vectorization. (`vector-database`, `hybrid-search`, `rag`)
- **[Chroma](https://github.com/chroma-core/chroma)** - Developer-friendly open-source search infrastructure and embedding database for building AI retrieval applications. (`vector-database`, `embeddings`, `retrieval`, `python`)
- **[LanceDB](https://github.com/lancedb/lancedb)** - Embedded, serverless multimodal retrieval library built on the Lance columnar format for vector, full-text, and hybrid search. (`vector-database`, `embedded`, `multimodal`, `lance`)
- **[pgvector](https://github.com/pgvector/pgvector)** - Postgres extension that adds vector similarity search with HNSW and IVFFlat indexes, making Postgres a capable vector store. (`vector-database`, `postgres`, `hnsw`, `extension`)
- **[Vespa](https://github.com/vespa-engine/vespa)** - AI search and serving platform combining vector, lexical, and structured search with tensor ranking at scale. (`hybrid-search`, `vector-search`, `ranking`, `search-engine`)
- **[FAISS](https://github.com/facebookresearch/faiss)** - Meta's foundational library for efficient similarity search and clustering of dense vectors, with CPU and GPU indexes. (`vector-search`, `ann`, `gpu`, `library`)
- **[Haystack](https://github.com/deepset-ai/haystack)** - deepset's modular orchestration framework for building production RAG pipelines, retrieval, and context-engineered LLM applications. (`rag`, `pipelines`, `orchestration`, `framework`)
- **[RAGFlow](https://github.com/infiniflow/ragflow)** - Leading open-source RAG engine that fuses deep document understanding with retrieval and agent workflows into context infrastructure. (`rag`, `document-understanding`, `agents`, `engine`)
- **[LightRAG](https://github.com/HKUDS/LightRAG)** - Simple, fast graph-enhanced RAG framework (EMNLP 2025) that combines knowledge graphs with vector retrieval. (`rag`, `knowledge-graph`, `graph-rag`, `retrieval`)
- **[GraphRAG](https://github.com/microsoft/graphrag)** - Microsoft's modular graph-based RAG system that extracts entity knowledge graphs and community summaries from document corpora. (`rag`, `knowledge-graph`, `graph-rag`, `microsoft`)
- **[Kotaemon](https://github.com/Cinnamon/kotaemon)** - Open-source, customizable RAG UI for chatting with documents, with hybrid retrieval, citations, and multi-user support. (`rag`, `document-chat`, `ui`, `citations`)
- **[txtai](https://github.com/neuml/txtai)** - All-in-one AI framework for semantic search, embeddings databases, and LLM orchestration workflows. (`semantic-search`, `embeddings`, `rag`, `orchestration`)
- **[AnythingLLM](https://github.com/Mintplex-Labs/anything-llm)** - Local-first, all-in-one AI application with built-in document ingestion, vector storage, and RAG workspaces. (`rag`, `local-first`, `document-chat`, `self-hosted`)
- **[Onyx](https://github.com/onyx-dot-app/onyx)** - Open-source enterprise AI search and chat platform (formerly Danswer) that connects to workplace knowledge sources for RAG. (`enterprise-search`, `rag`, `knowledge-base`, `connectors`)
- **[Cognee](https://github.com/topoteretes/cognee)** - Open-source memory engine that builds knowledge graphs and vector indexes from data to give AI agents persistent, structured knowledge. (`knowledge-graph`, `memory`, `rag`, `agents`)
- **[Docling](https://github.com/docling-project/docling)** - IBM-originated toolkit that parses PDFs, Office files, and more into structured, LLM-ready documents with layout and table understanding. (`document-parsing`, `pdf`, `ocr`, `markdown`)
- **[Marker](https://github.com/datalab-to/marker)** - Fast, accurate converter that turns PDFs and other documents into Markdown, JSON, and HTML for LLM ingestion. (`pdf`, `document-parsing`, `markdown`, `ocr`)
- **[Unstructured](https://github.com/Unstructured-IO/unstructured)** - Open-source ETL library for ingesting and transforming PDFs, HTML, Office docs, and images into clean elements for RAG pipelines. (`document-parsing`, `etl`, `chunking`, `rag`)
- **[MinerU](https://github.com/opendatalab/MinerU)** - High-accuracy document extraction tool that converts complex PDFs and Office documents into LLM-ready Markdown and JSON. (`pdf`, `document-parsing`, `ocr`, `markdown`)
- **[PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)** - Widely used multilingual OCR and document AI toolkit that converts PDFs and images into structured, LLM-ready data. (`ocr`, `document-ai`, `pdf`, `multilingual`)
- **[FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding)** - BAAI's retrieval toolkit behind the BGE embedding, reranker, and sparse retrieval models used across RAG pipelines. (`embeddings`, `reranking`, `bge`, `retrieval`)
- **[Sentence Transformers](https://github.com/huggingface/sentence-transformers)** - Standard Python library for computing, training, and fine-tuning text and multimodal embeddings, plus retrieval and reranking models. (`embeddings`, `reranking`, `retrieval`, `python`)
- **[Rerankers](https://github.com/AnswerDotAI/rerankers)** - Lightweight, low-dependency unified API for using common reranking and cross-encoder models in retrieval pipelines. (`reranking`, `cross-encoder`, `retrieval`, `rag`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="ontologies-formal-verification"></a>

## 🧮 Ontologies & Formal Verification

*24 entries · Ontology engines, semantic knowledge graphs, and theorem provers that give AI systems structured, checkable knowledge.*

- **[Open Ontologies](https://github.com/fabio-rovai/open-ontologies)** - Rust ontology engine and MCP server for OWL, RDFS, and SHACL reasoning that plans production ontology changes with blast-radius reports, builds entailment-preserving RAG slices, and emits Lean 4 derivation certificates. (`ontology`, `mcp`, `shacl`, `lean`, `rust`)
- **[NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology)** - NVIDIA library that drafts a governed business ontology from schemas, metadata, and query history, then serves it to agent harnesses through MCP, CLI, and API for more accurate text-to-SQL analytics. (`ontology`, `semantic-layer`, `text-to-sql`, `mcp`, `nvidia`)
- **[LinkML](https://github.com/linkml/linkml)** - Linked data modeling language for authoring schemas in YAML and generating JSON Schema, OWL, SHACL, SQL, and Pydantic models, widely used to define structured knowledge for data and AI pipelines. (`ontology`, `schema`, `linked-data`, `modeling`)
- **[OntoGPT](https://github.com/monarch-initiative/ontogpt)** - LLM-based extraction toolkit, including the SPIRES method, that pulls ontology-grounded structured knowledge from text using LinkML schemas and ontology term grounding. (`ontology`, `extraction`, `llm`, `linkml`)
- **[Ontology Access Kit (OAK)](https://github.com/INCATools/ontology-access-kit)** - Python library and command-line tool for looking up, searching, mapping, and reasoning over ontologies through a common interface to OLS, BioPortal, SPARQL, OBO, and OWL sources. (`ontology`, `python`, `cli`, `semantic-web`)
- **[Protégé](https://github.com/protegeproject/protege)** - Stanford's widely used open-source desktop editor for building and maintaining OWL ontologies, with reasoner integration and a plugin architecture. (`ontology`, `owl`, `editor`, `semantic-web`)
- **[RDFLib](https://github.com/RDFLib/rdflib)** - Python library for working with RDF: parsing and serializing Turtle, JSON-LD, and other formats, building graphs, and querying them with SPARQL. (`rdf`, `sparql`, `python`, `semantic-web`)
- **[pySHACL](https://github.com/RDFLib/pySHACL)** - Python validator for SHACL Shapes Constraint Language documents, built on RDFLib, for checking RDF graphs and knowledge graphs against declared shapes. (`shacl`, `validation`, `rdf`, `python`)
- **[Oxigraph](https://github.com/oxigraph/oxigraph)** - Rust graph database implementing the SPARQL query language and storing RDF triples, usable as a server, a command-line tool, or an embedded library with Python and JavaScript bindings. (`rdf`, `sparql`, `graph-database`, `rust`)
- **[Apache Jena](https://github.com/apache/jena)** - Apache Java framework for Semantic Web and Linked Data applications, with RDF APIs, SPARQL, OWL and RDFS inference, SHACL validation, and the Fuseki SPARQL server. (`rdf`, `sparql`, `java`, `semantic-web`)
- **[TypeDB](https://github.com/typedb/typedb)** - Strongly typed database with a polymorphic entity-relation-attribute model and type-theoretic reasoning, queried with TypeQL, suited to structured knowledge for applications and agents. (`typed-database`, `knowledge-graph`, `reasoning`, `typeql`)
- **[TerminusDB](https://github.com/terminusdb/terminusdb)** - Document-oriented knowledge graph database with Git-style version control: branch, merge, diff, and time-travel over schema-constrained JSON documents. (`knowledge-graph`, `version-control`, `database`, `schema`)
- **[Lean 4](https://github.com/leanprover/lean4)** - Programming language and interactive theorem prover whose small trusted kernel checks proofs, now a leading target for AI theorem proving and formally verified code. (`lean`, `theorem-prover`, `formal-verification`, `proof-assistant`)
- **[Mathlib](https://github.com/leanprover-community/mathlib4)** - Community-maintained mathematics library for Lean 4, the standard formal library used by AI theorem provers and autoformalization benchmarks. (`lean`, `mathlib`, `formal-mathematics`, `theorem-proving`)
- **[LeanDojo](https://github.com/lean-dojo/LeanDojo)** - Toolkit for extracting training data from Lean and interacting with Lean programmatically, used to build and evaluate machine-learning theorem provers. (`lean`, `theorem-proving`, `machine-learning`, `datasets`)
- **[Lean Copilot](https://github.com/lean-dojo/LeanCopilot)** - Framework for running LLMs as copilots inside Lean, suggesting proof steps, selecting premises, and searching for proofs natively in the Lean editor workflow. (`lean`, `llm`, `theorem-proving`, `copilot`)
- **[Lean LSP MCP](https://github.com/oOo0oOo/lean-lsp-mcp)** - MCP server that exposes Lean 4 language-server features, such as proof goals, diagnostics, hover, and search, so AI agents can read and write Lean proofs interactively. (`lean`, `mcp`, `theorem-proving`, `lsp`)
- **[PyPantograph](https://github.com/stanford-centaur/PyPantograph)** - Machine-to-machine interface to Lean 4 with Python bindings, giving automated provers fine-grained control over tactic execution, proof states, and metavariables. (`lean`, `theorem-proving`, `python`, `automation`)
- **[Z3 Theorem Prover](https://github.com/Z3Prover/z3)** - Microsoft Research SMT solver used to check satisfiability of logical formulas, underpinning program verification, constraint solving, and neuro-symbolic LLM reasoning. (`smt`, `solver`, `formal-verification`, `logic`)
- **[Dafny](https://github.com/dafny-lang/dafny)** - Verification-aware programming language that checks preconditions, postconditions, and invariants with automated SMT proofs and compiles to C#, Java, JavaScript, Go, and Python. (`formal-verification`, `programming-language`, `smt`, `dafny`)
- **[Verus](https://github.com/verus-lang/verus)** - SMT-based tool for verifying Rust code, letting developers write specifications and proofs alongside systems code and check them statically. (`formal-verification`, `rust`, `smt`, `proofs`)
- **[Kani Rust Verifier](https://github.com/model-checking/kani)** - Bit-precise model checker for Rust that uses bounded model checking to prove the absence of panics, overflows, and assertion failures, or to find counterexamples. (`formal-verification`, `rust`, `model-checking`, `aws`)
- **[TLA+](https://github.com/tlaplus/tlaplus)** - Tools for the TLA+ specification language, including the TLC model checker and TLA+ Toolbox, for specifying and checking the design of concurrent and distributed systems. (`tla-plus`, `model-checking`, `specification`, `distributed-systems`)
- **[Scallop](https://github.com/scallop-lang/scallop)** - Neuro-symbolic programming language and framework that combines declarative Datalog-style logic rules with differentiable, probabilistic reasoning and deep learning. (`neuro-symbolic`, `datalog`, `probabilistic-reasoning`, `deep-learning`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="evals-and-observability"></a>

## 📈 Evals & Observability

*33 entries · Tracing, evaluation, scoring, and memory for systems running in production.*

- **[Promptfoo](https://github.com/promptfoo/promptfoo)** - CLI and library for testing and red-teaming LLM prompts, agents, and RAG pipelines. (`evals`, `red-teaming`)
- **[Langfuse](https://github.com/langfuse/langfuse)** - Open-source LLM engineering platform for tracing, evals, prompt management, and metrics. (`observability`, `tracing`, `evals`)
- **[Arize Phoenix](https://github.com/Arize-ai/phoenix)** - Open-source AI observability and evaluation platform built on OpenTelemetry. (`observability`, `evals`, `opentelemetry`)
- **[Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)** - UK AI Security Institute's framework for evaluating LLMs and agents. (`evals`, `safety`)
- **[Mem0](https://github.com/mem0ai/mem0)** - Memory layer that gives agents persistent, personalized long-term memory. (`memory`, `agents`)
- **[Letta](https://github.com/letta-ai/letta)** - Platform for building stateful agents with long-term memory. (`memory`, `stateful-agents`)
- **[DeepEval](https://github.com/confident-ai/deepeval)** - Pytest-style evaluation framework for LLM apps, agents, and RAG. (`evals`, `testing`)
- **[W&B Weave](https://github.com/wandb/weave)** - Toolkit for tracing, evaluating, and iterating on LLM applications. (`observability`, `evals`)
- **[OpenLLMetry](https://github.com/traceloop/openllmetry)** - OpenTelemetry-based observability for LLM apps across providers and frameworks. (`observability`, `opentelemetry`)
- **[Ragas](https://github.com/vibrantlabsai/ragas)** - Evaluation library for RAG pipelines and LLM applications. (`evals`, `rag`)
- **[OpenAI Evals](https://github.com/openai/evals)** - Framework from OpenAI for evaluating LLMs and building eval registries. (`openai`, `evals`)
- **[Opik](https://github.com/comet-ml/opik)** - Open-source platform for tracing, evaluating, and monitoring LLM apps and agents. (`observability`, `evals`)
- **[Graphiti](https://github.com/getzep/graphiti)** - Framework for building temporally-aware knowledge graphs as agent memory. (`memory`, `knowledge-graph`)
- **[Graphify](https://github.com/Graphify-Labs/graphify)** - Turns a codebase and its docs, schemas, configs, and PDFs into a queryable knowledge graph that gives coding agents reusable context. (`knowledge-graph`, `code-context`, `code-search`)
- **[Snyk Agent Scan](https://github.com/snyk/agent-scan)** - Security scanner that discovers agent components on a machine and checks agents, MCP servers, and skills for prompt injection and vulnerabilities. (`security`, `scanner`, `mcp`, `skills`)
- **[EleutherAI LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness)** - De facto standard framework for few-shot evaluation of language models across hundreds of academic benchmarks. (`evals`, `benchmarks`, `harness`)
- **[LightEval](https://github.com/huggingface/lighteval)** - Hugging Face's all-in-one LLM evaluation toolkit supporting multiple inference backends and leaderboard-style benchmarks. (`evals`, `benchmarks`, `huggingface`)
- **[HELM](https://github.com/stanford-crfm/helm)** - Stanford CRFM's holistic evaluation framework measuring models across accuracy, robustness, fairness, and efficiency scenarios. (`evals`, `benchmarks`, `holistic`)
- **[OpenCompass](https://github.com/open-compass/opencompass)** - Comprehensive LLM evaluation platform supporting a wide range of open and API models across 100+ datasets. (`evals`, `benchmarks`, `harness`)
- **[EvalPlus](https://github.com/evalplus/evalplus)** - Rigorous code-generation evaluation that augments HumanEval and MBPP with many more test cases to catch incorrect solutions. (`evals`, `code-generation`, `benchmarks`)
- **[OpenAI Simple Evals](https://github.com/openai/simple-evals)** - OpenAI's lightweight reference implementations of common benchmark evals used in its model release reports. (`evals`, `benchmarks`, `openai`)
- **[SWE-bench](https://github.com/SWE-bench/SWE-bench)** - Landmark benchmark evaluating whether language models and coding agents can resolve real-world GitHub issues. (`benchmarks`, `coding-agents`, `evals`)
- **[τ-bench (tau2-bench)](https://github.com/sierra-research/tau2-bench)** - Benchmark for tool-using agents interacting with simulated users in real-world domains such as airline and retail. (`benchmarks`, `agents`, `tool-use`)
- **[Terminal-Bench](https://github.com/harbor-framework/terminal-bench)** - Benchmark that measures how well agents perform realistic, hard tasks inside a terminal environment. (`benchmarks`, `agents`, `terminal`)
- **[Helicone](https://github.com/Helicone/helicone)** - Open-source LLM observability platform for monitoring, logging, evaluating, and experimenting with model calls via a proxy or SDK. (`observability`, `monitoring`, `evals`)
- **[OpenLIT](https://github.com/openlit/openlit)** - OpenTelemetry-native observability for AI agents and LLM apps with built-in evals and guardrails. (`observability`, `opentelemetry`, `guardrails`)
- **[Laminar](https://github.com/lmnr-ai/lmnr)** - Open-source observability platform purpose-built for tracing, evaluating, and debugging AI agents. (`observability`, `tracing`, `agents`)
- **[LangWatch](https://github.com/langwatch/langwatch)** - Open-source agent observability and evaluation platform for tracing, testing, and monitoring AI agents in production. (`observability`, `tracing`, `evals`)
- **[Garak](https://github.com/NVIDIA/garak)** - NVIDIA's LLM vulnerability scanner that probes models for jailbreaks, prompt injection, data leakage, and other weaknesses. (`red-teaming`, `security`, `vulnerability-scanning`)
- **[PyRIT](https://github.com/microsoft/PyRIT)** - Microsoft's open-source AI red-teaming framework for automated and adaptive adversarial testing of generative AI systems. (`red-teaming`, `security`, `microsoft`)
- **[NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** - NVIDIA library for adding programmable input, output, dialog, and execution rails to LLM applications. (`guardrails`, `safety`, `security`)
- **[Guardrails AI](https://github.com/guardrails-ai/guardrails)** - Framework for validating and structuring LLM outputs with composable validators for safety, format, and quality. (`guardrails`, `validation`, `safety`)
- **[PurpleLlama](https://github.com/meta-llama/PurpleLlama)** - Meta's set of LLM security tools, including Llama Guard safety classifiers, Prompt Guard injection detection, and CyberSecEval. (`guardrails`, `prompt-injection`, `security`, `red-teaming`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="system-design-and-architecture"></a>

## 🏗️ System Design & AI Architecture

*25 entries · Courses, primers, and infrastructure for designing and serving AI systems.*

- **[System Design Primer](https://github.com/donnemartin/system-design-primer)** - The canonical large-scale system design primer, with concepts, trade-offs, worked interview solutions, and Anki flashcards. (`system-design`, `distributed-systems`, `interview-prep`, `primer`)
- **[System Design (Karan Pratap Singh)](https://github.com/karanpratapsingh/system-design)** - A structured, freely readable system design course covering fundamentals, networking, scaling patterns, and real-world case studies. (`system-design`, `course`, `distributed-systems`, `scaling`)
- **[System Design 101](https://github.com/ByteByteGoHq/system-design-101)** - ByteByteGo's visual explainers that break down complex systems, protocols, and architecture patterns in simple terms. (`system-design`, `visual-explainers`, `architecture`, `interview-prep`)
- **[Build Your Own X](https://github.com/codecrafters-io/build-your-own-x)** - Step-by-step tutorials for recreating databases, distributed systems, web servers, and other core technologies from scratch. (`system-design`, `from-scratch`, `tutorials`, `distributed-systems`)
- **[Talent Plan](https://github.com/pingcap/talent-plan)** - PingCAP's open courses on distributed systems and distributed databases, including hands-on TinyKV and TinySQL projects inspired by MIT 6.824. (`distributed-systems`, `distributed-databases`, `course`, `raft`)
- **[Designing Machine Learning Systems (resources)](https://github.com/chiphuyen/dmls-book)** - Chapter summaries, references, and resources for Chip Huyen's Designing Machine Learning Systems, the standard text on production ML system design. (`ml-systems`, `book`, `production-ml`, `architecture`)
- **[Machine Learning Systems (Harvard CS249r)](https://github.com/harvard-edge/cs249r_book)** - Harvard's open textbook series on ML systems engineering, covering foundations, scaling, agentic AI, and physical AI. (`ml-systems`, `textbook`, `harvard`, `scaling`)
- **[Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch)** - Sebastian Raschka's step-by-step PyTorch implementation of a GPT-style LLM, from tokenization through pretraining and fine-tuning. (`llm`, `from-scratch`, `pytorch`, `education`)
- **[LLM Course](https://github.com/mlabonne/llm-course)** - Maxime Labonne's LLM course with roadmaps and Colab notebooks spanning fundamentals, fine-tuning, quantization, and deployment. (`llm`, `course`, `fine-tuning`, `roadmaps`)
- **[Made With ML](https://github.com/GokuMohandas/Made-With-ML)** - A production-focused MLOps course on designing, developing, deploying, and iterating on machine learning applications. (`mlops`, `production-ml`, `course`, `deployment`)
- **[nanochat](https://github.com/karpathy/nanochat)** - Karpathy's minimal, end-to-end ChatGPT-style pipeline covering tokenization, pretraining, fine-tuning, evaluation, and a web UI. (`llm`, `from-scratch`, `training`, `education`)
- **[Megatron-LM](https://github.com/NVIDIA/Megatron-LM)** - NVIDIA's framework for large-scale distributed pre-training and post-training with tensor, pipeline, and data parallelism. (`distributed-training`, `parallelism`, `nvidia`, `llm`)
- **[DeepSpeed](https://github.com/deepspeedai/DeepSpeed)** - Microsoft's deep learning optimization library for distributed training and inference, known for ZeRO memory optimization. (`distributed-training`, `zero`, `inference`, `optimization`)
- **[FlashAttention](https://github.com/Dao-AILab/flash-attention)** - Fast, memory-efficient exact attention kernels that underpin modern LLM training and inference performance. (`attention`, `gpu-kernels`, `performance`, `training`)
- **[Ray](https://github.com/ray-project/ray)** - A unified distributed compute engine for scaling AI workloads, with libraries for training, tuning, serving, and data processing. (`distributed-compute`, `orchestration`, `serving`, `training`)
- **[SkyPilot](https://github.com/skypilot-org/skypilot)** - Runs AI workloads across clouds, Kubernetes, and on-prem clusters with cost-aware scheduling and managed jobs. (`compute`, `multi-cloud`, `kubernetes`, `orchestration`)
- **[dstack](https://github.com/dstackai/dstack)** - A unified orchestration layer for heterogeneous AI compute across clouds and Kubernetes for development, training, and inference. (`compute`, `orchestration`, `gpu`, `kubernetes`)
- **[Kubeflow](https://github.com/kubeflow/kubeflow)** - The cloud-native AI platform for building, training, tuning, and serving ML pipelines on Kubernetes. (`mlops`, `kubernetes`, `pipelines`, `cloud-native`)
- **[KServe](https://github.com/kserve/kserve)** - A standardized Kubernetes-native inference platform for generative and predictive AI with autoscaling and multi-framework support. (`serving`, `inference`, `kubernetes`, `autoscaling`)
- **[BentoML](https://github.com/bentoml/BentoML)** - A framework for packaging and serving AI models and LLM apps as scalable inference APIs with adaptive batching and job queues. (`serving`, `inference`, `model-serving`, `deployment`)
- **[Triton Inference Server](https://github.com/triton-inference-server/server)** - NVIDIA's production inference server for deploying models across frameworks on cloud and edge, with dynamic batching and concurrent execution. (`serving`, `inference`, `nvidia`, `production`)
- **[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo)** - NVIDIA's datacenter-scale distributed inference serving framework with disaggregated serving and KV-aware routing. (`serving`, `distributed-inference`, `kv-cache`, `datacenter`)
- **[llm-d](https://github.com/llm-d/llm-d)** - A Kubernetes-native distributed inference stack delivering high-performance LLM serving on modern accelerators. (`serving`, `kubernetes`, `distributed-inference`, `llm`)
- **[LMCache](https://github.com/LMCache/LMCache)** - A KV cache layer that stores and reuses LLM key-value caches across requests and instances to cut latency and serving cost. (`kv-cache`, `serving`, `inference`, `performance`)
- **[Mooncake](https://github.com/kvcache-ai/Mooncake)** - Moonshot AI's KVCache-centric disaggregated serving architecture, powering the Kimi LLM service. (`kv-cache`, `disaggregated-serving`, `llm`, `architecture`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="training-and-fine-tuning"></a>

## 🎯 Training, Fine-Tuning & Data

*25 entries · Frameworks and recipes for pre-training, fine-tuning, and post-training models.*

- **[Axolotl](https://github.com/axolotl-ai-cloud/axolotl)** - YAML-configured framework for fine-tuning, LoRA/QLoRA, and preference/RL post-training of open LLMs across single and multi-GPU setups. (`fine-tuning`, `lora`, `post-training`, `axolotl`)
- **[LLaMA-Factory](https://github.com/hiyouga/LlamaFactory)** - Unified fine-tuning toolkit for 100+ LLMs and VLMs supporting full, LoRA, and QLoRA training with a no-code web UI. (`fine-tuning`, `lora`, `vlm`, `llama-factory`)
- **[ms-swift](https://github.com/modelscope/ms-swift)** - ModelScope framework for continued pre-training, SFT, DPO, and GRPO of 600+ LLMs and 300+ multimodal models with full or parameter-efficient tuning. (`fine-tuning`, `post-training`, `multimodal`, `grpo`)
- **[TRL](https://github.com/huggingface/trl)** - Hugging Face library for post-training transformers with SFT, DPO, GRPO, and other reinforcement-learning and preference-optimization methods. (`post-training`, `rlhf`, `dpo`, `grpo`)
- **[torchtune](https://github.com/meta-pytorch/torchtune)** - PyTorch-native post-training library with hackable, config-driven recipes for fine-tuning, LoRA, QAT, and preference tuning. (`post-training`, `pytorch`, `fine-tuning`, `lora`)
- **[PEFT](https://github.com/huggingface/peft)** - Hugging Face library of parameter-efficient fine-tuning methods such as LoRA, QLoRA, and adapters for large models. (`peft`, `lora`, `fine-tuning`, `adapters`)
- **[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)** - Scalable RLHF and agentic RL framework built on Ray, vLLM, and DeepSpeed supporting PPO, REINFORCE++, and related algorithms. (`rlhf`, `reinforcement-learning`, `ray`, `distributed`)
- **[verl (HybridFlow)](https://github.com/verl-project/verl)** - Flexible, efficient RL post-training framework implementing HybridFlow and widely used for GRPO and PPO at scale. (`rlhf`, `grpo`, `post-training`, `distributed`)
- **[Open Instruct](https://github.com/allenai/open-instruct)** - AllenAI's open post-training codebase for instruction tuning, preference tuning, and RL used to build the Tulu models. (`post-training`, `instruction-tuning`, `rlhf`, `allenai`)
- **[Accelerate](https://github.com/huggingface/accelerate)** - PyTorch launcher that runs the same training code across devices and distributed setups, with easy-to-configure FSDP and DeepSpeed support. (`distributed`, `fsdp`, `pytorch`, `mixed-precision`)
- **[torchtitan](https://github.com/pytorch/torchtitan)** - PyTorch-native platform for large-scale pre-training of generative models using composable FSDP2, tensor, pipeline, and context parallelism. (`pretraining`, `distributed`, `fsdp`, `pytorch`)
- **[Colossal-AI](https://github.com/hpcaitech/ColossalAI)** - Distributed training system that makes large-model training cheaper and faster with data, tensor, pipeline, and sequence parallelism plus low-precision optimizers. (`distributed`, `parallelism`, `training`, `optimization`)
- **[GPT-NeoX](https://github.com/EleutherAI/gpt-neox)** - EleutherAI's model-parallel autoregressive transformer training library built on Megatron and DeepSpeed, used to train the Pythia suite. (`pretraining`, `distributed`, `open-models`, `eleutherai`)
- **[nanoGPT](https://github.com/karpathy/nanoGPT)** - Minimal, readable repository for training and fine-tuning medium-sized GPT models, widely used to learn LLM training. (`educational`, `from-scratch`, `gpt`, `pretraining`)
- **[llm.c](https://github.com/karpathy/llm.c)** - LLM training implemented in simple, raw C/CUDA with no heavy frameworks, useful for understanding training at the kernel level. (`educational`, `cuda`, `from-scratch`, `pretraining`)
- **[modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt)** - Community speedrun repository that iteratively optimizes nanoGPT training through architecture, optimizer, and kernel improvements. (`speedrun`, `optimization`, `pretraining`, `educational`)
- **[LitGPT](https://github.com/Lightning-AI/litgpt)** - Lightning AI collection of 20+ high-performance LLM implementations with recipes to pretrain, fine-tune, and deploy at scale. (`pretraining`, `fine-tuning`, `recipes`, `lightning`)
- **[OLMo](https://github.com/allenai/OLMo)** - AllenAI's fully open language model codebase covering modeling, training, evaluation, and inference for the OLMo family. (`open-models`, `pretraining`, `reproducible`, `allenai`)
- **[Distilabel](https://github.com/argilla-io/distilabel)** - Framework for building synthetic data and AI feedback pipelines based on verified research papers. (`synthetic-data`, `ai-feedback`, `datasets`, `pipelines`)
- **[DataTrove](https://github.com/huggingface/datatrove)** - Platform-agnostic library of composable processing blocks for large-scale text data extraction, filtering, deduplication, and curation. (`data-curation`, `deduplication`, `pretraining-data`, `pipelines`)
- **[NeMo Curator](https://github.com/NVIDIA-NeMo/Curator)** - GPU-accelerated toolkit for scalable preprocessing, filtering, and curation of LLM training data across text, image, video, and audio. (`data-curation`, `gpu`, `datasets`, `nvidia`)
- **[Synthetic Data Kit](https://github.com/meta-llama/synthetic-data-kit)** - Meta's CLI tool for generating high-quality synthetic fine-tuning datasets such as QA pairs from documents. (`synthetic-data`, `fine-tuning`, `datasets`, `cli`)
- **[Liger Kernel](https://github.com/linkedin/Liger-Kernel)** - Efficient Triton kernels for LLM training that reduce memory use and increase throughput as drop-in replacements. (`kernels`, `triton`, `efficiency`, `training`)
- **[Triton](https://github.com/triton-lang/triton)** - Language and compiler for writing efficient GPU kernels in Python, underpinning many custom training and attention kernels. (`gpu`, `kernels`, `compiler`, `cuda`)
- **[Transformer Engine](https://github.com/NVIDIA/TransformerEngine)** - NVIDIA library that accelerates Transformer training and inference with optimized kernels and FP8/FP4 low-precision support on recent GPUs. (`kernels`, `fp8`, `efficiency`, `nvidia`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="training-data-and-pipelines"></a>

## 🗂️ Training Data & Dataset Pipelines

*25 entries · Curation, labeling, synthetic data, and pipelines that prepare training sets.*

- **[Bespoke Curator](https://github.com/bespokelabsai/curator)** - Python library for building synthetic data curation pipelines for post-training, with structured outputs, caching, async batch inference, and integrations for fine-tuning curated datasets. (`synthetic-data`, `post-training`, `data-curation`, `batch-inference`)
- **[Data-Juicer](https://github.com/datajuicer/data-juicer)** - Composable data processing system for foundation models that cleans, synthesizes, deduplicates, and analyzes text and multimodal data from laptop scale to large clusters. (`data-processing`, `deduplication`, `multimodal`, `data-curation`)
- **[DataFlow](https://github.com/OpenDCAI/DataFlow)** - LLM-driven data preparation framework with reusable operators, visual low-code pipelines, and a WebUI for turning raw data into high-quality LLM training datasets. (`data-preparation`, `synthetic-data`, `pipelines`, `low-code`)
- **[Data Prep Kit](https://github.com/data-prep-kit/data-prep-kit)** - IBM-originated toolkit of scalable transforms for cleansing, transforming, and enriching unstructured language, code, and image data for pre-training and fine-tuning. (`data-preparation`, `unstructured-data`, `fine-tuning`, `ray`)
- **[Augmentoolkit](https://github.com/e-p-armstrong/augmentoolkit)** - Pipeline that converts uploaded documents into domain-expert training datasets and custom LLMs, optionally running fully offline with open-source models. (`documents`, `synthetic-data`, `domain-adaptation`, `fine-tuning`)
- **[NVIDIA NeMo Data Designer](https://github.com/NVIDIA-NeMo/DataDesigner)** - NVIDIA framework for generating high-quality synthetic datasets from scratch or from seed data such as existing enterprise records. (`synthetic-data`, `seed-data`, `nvidia`, `dataset-generation`)
- **[Kiln](https://github.com/Kiln-AI/Kiln)** - Local-first desktop app and Python library where teams rate outputs, generate synthetic data, manage datasets, run evals, and fine-tune 60+ models against the same task dataset. (`synthetic-data`, `fine-tuning`, `human-feedback`, `dataset-management`)
- **[Argilla Synthetic Data Generator](https://github.com/argilla-io/synthetic-data-generator)** - Tool that builds task-specific datasets from natural-language descriptions, producing labeled and preference data ready for review in Argilla. (`synthetic-data`, `dataset-generation`, `natural-language`)
- **[SDG Hub](https://github.com/Red-Hat-AI-Innovation-Team/sdg_hub)** - Red Hat synthetic data generation toolkit, successor to InstructLab's SDG component, for creating instruction and knowledge data from custom enterprise documents. (`synthetic-data`, `instructlab`, `enterprise-data`, `knowledge`)
- **[Argilla](https://github.com/argilla-io/argilla)** - Collaboration platform for AI engineers and domain experts to collect human feedback, review AI suggestions, and curate high-quality SFT and preference datasets. (`annotation`, `human-feedback`, `preference-data`, `rlhf`)
- **[Label Studio](https://github.com/HumanSignal/label-studio)** - Widely used multi-type data labeling and annotation tool supporting text, audio, image, and LLM response ranking with standardized export formats. (`annotation`, `labeling`, `human-in-the-loop`, `rlhf`)
- **[doccano](https://github.com/doccano/doccano)** - Open-source annotation tool for text classification, sequence labeling, and sequence-to-sequence tasks used to build supervised NLP and LLM datasets. (`annotation`, `labeling`, `nlp`, `text`)
- **[FiftyOne](https://github.com/voxel51/fiftyone)** - Dataset curation and visualization toolkit for finding label mistakes, duplicates, and edge cases in image, video, and multimodal datasets. (`dataset-curation`, `multimodal`, `data-quality`, `visualization`)
- **[Adala](https://github.com/HumanSignal/Adala)** - HumanSignal framework for autonomous data labeling agents that learn labeling skills from ground-truth examples and apply them at scale. (`auto-labeling`, `agents`, `annotation`, `data-labeling`)
- **[Microsoft Presidio](https://github.com/data-privacy-stack/presidio)** - Framework for detecting, redacting, masking, and anonymizing PII in text, images, and structured data before user data enters training pipelines. (`pii`, `privacy`, `redaction`, `anonymization`)
- **[text-dedup](https://github.com/ChenghaoMou/text-dedup)** - All-in-one text deduplication toolkit implementing exact, MinHash, SimHash, and suffix-array methods for cleaning training corpora. (`deduplication`, `data-cleaning`, `minhash`, `corpus`)
- **[Cleanlab](https://github.com/cleanlab/cleanlab)** - Data-centric AI library that automatically finds label errors, outliers, and low-quality examples in real-world datasets and LLM outputs. (`data-quality`, `label-errors`, `data-centric`, `filtering`)
- **[Snorkel](https://github.com/snorkel-team/snorkel)** - Weak supervision system for programmatically labeling large amounts of training data using labeling functions instead of manual annotation. (`weak-supervision`, `labeling`, `programmatic-labeling`, `training-data`)
- **[Hugging Face Datasets](https://github.com/huggingface/datasets)** - Standard library for loading, processing, filtering, and sharing training datasets efficiently, including memory-mapped and streaming access to large corpora. (`datasets`, `data-processing`, `hugging-face`, `streaming`)
- **[Lance](https://github.com/lance-format/lance)** - Open lakehouse format for multimodal AI data offering fast random access, vector indexing, and versioning for large training and retrieval datasets. (`data-format`, `multimodal`, `lakehouse`, `storage`)
- **[Dolma Toolkit](https://github.com/allenai/dolma)** - AllenAI toolkit for building, cleaning, tagging, deduplicating, and inspecting large language model training corpora, used to create the Dolma dataset. (`corpus`, `data-processing`, `deduplication`, `pretraining-data`)
- **[dlt](https://github.com/dlt-hub/dlt)** - Python data load tool that extracts data from APIs, databases, and files and loads it into warehouses or lakes with schema evolution, useful for ingesting user and product data. (`data-ingestion`, `etl`, `pipelines`, `user-data`)
- **[Alignment Handbook](https://github.com/huggingface/alignment-handbook)** - Hugging Face collection of robust, reproducible recipes for continued pre-training, supervised fine-tuning, and preference alignment such as DPO and ORPO. (`recipes`, `alignment`, `dpo`, `roadmap`, `post-training`)
- **[Llama Cookbook](https://github.com/meta-llama/llama-cookbook)** - Meta's official guide and recipes for building with Llama, including fine-tuning on custom datasets, synthetic data generation, RAG, and end-to-end use cases. (`recipes`, `fine-tuning`, `llama`, `roadmap`)
- **[LLM Datasets (Maxime Labonne)](https://github.com/mlabonne/llm-datasets)** - Guide to what makes a good post-training dataset plus curated instruction, preference, and reasoning datasets and the tools used to build them. (`roadmap`, `post-training`, `datasets`, `preference-data`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="multimodal-and-generative"></a>

## 🎨 Multimodal, Voice & Media

*32 entries · Speech, vision, image, video, music, and 3D generation models and tools.*

- **[Whisper](https://github.com/openai/whisper)** - OpenAI's open-source general-purpose speech recognition model for multilingual transcription, translation, and language identification. (`speech-to-text`, `asr`, `audio`)
- **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** - Modular node-graph engine and GUI for diffusion models, generating images, video, 3D, and audio with fine control over every parameter. (`diffusion`, `node-graph`, `image-generation`)
- **[Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui)** - Gradio web interface for Stable Diffusion with txt2img, img2img, inpainting, outpainting, and upscaling. (`diffusion`, `web-ui`, `image-generation`)
- **[Diffusers](https://github.com/huggingface/diffusers)** - Hugging Face library of state-of-the-art diffusion pipelines for image, video, and audio generation and training in PyTorch. (`diffusion`, `image-generation`, `video-generation`)
- **[FLUX](https://github.com/black-forest-labs/flux)** - Official inference code for Black Forest Labs FLUX.1 open-weight text-to-image models. (`flux`, `text-to-image`, `image-generation`)
- **[InvokeAI](https://github.com/invoke-ai/InvokeAI)** - Professional creative studio for image and video generation with a canvas editor, node workflows, and model management. (`image-generation`, `video-generation`, `creative-tools`)
- **[Stable Diffusion WebUI Forge](https://github.com/lllyasviel/stable-diffusion-webui-forge)** - Optimized fork of AUTOMATIC1111 WebUI with faster inference and lower VRAM use for modern diffusion models. (`stable-diffusion`, `webui`, `image-generation`)
- **[Wan2.1](https://github.com/Wan-Video/Wan2.1)** - Open large-scale video generation suite from Alibaba for text-to-video, image-to-video, editing, and more. (`video-generation`, `text-to-video`, `open-weights`)
- **[HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo)** - Tencent open-source systematic framework for large-scale text-to-video generation. (`video-generation`, `text-to-video`, `open-weights`)
- **[CogVideoX](https://github.com/zai-org/CogVideo)** - Zhipu text-to-video and image-to-video diffusion transformer models (CogVideoX) with inference and fine-tuning code. (`video-generation`, `text-to-video`, `diffusion-transformer`)
- **[LTX-Video](https://github.com/Lightricks/LTX-Video)** - Lightricks real-time capable diffusion transformer for fast video generation. (`video-generation`, `real-time`, `diffusion-transformer`)
- **[Orkas VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio)** - Local-first video production toolkit for coding agents. Its CLI and stdio MCP server inspect and edit local media, render editable timelines, and export checked MP4 files. (`video-editing`, `mcp`, `cli`, `local-first`)
- **[FramePack](https://github.com/lllyasviel/FramePack)** - Next-frame prediction packing that makes long video diffusion practical on consumer GPUs. (`video-generation`, `low-vram`, `diffusion`)
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** - Reimplementation of Whisper using CTranslate2 for up to 4x faster transcription with lower memory use. (`speech-to-text`, `whisper`, `transcription`)
- **[Chatterbox](https://github.com/resemble-ai/chatterbox)** [deprecated] - Retired Resemble AI open-source TTS archive (MIT, zero-shot voice cloning). README notes as of August 2026 it is retired research and no longer maintained or supported. (`text-to-speech`, `voice-cloning`, `voice`, `deprecated`)
- **[Fish Speech](https://github.com/fishaudio/fish-speech)** - Multilingual open-source TTS system with expressive voice cloning. (`text-to-speech`, `voice-cloning`, `multilingual`)
- **[F5-TTS](https://github.com/SWivid/F5-TTS)** - Flow-matching text-to-speech model with faithful zero-shot voice cloning. (`text-to-speech`, `voice-cloning`, `flow-matching`)
- **[Kokoro](https://github.com/hexgrad/kokoro)** - Lightweight 82M-parameter open-weight TTS model with high-quality, fast speech synthesis. (`text-to-speech`, `lightweight`, `voice`)
- **[CosyVoice](https://github.com/QwenAudio/CosyVoice)** - Multilingual large voice generation model with streaming inference, training, and deployment support. (`text-to-speech`, `voice-cloning`, `streaming`)
- **[VibeVoice](https://github.com/microsoft/VibeVoice)** - Microsoft open-source frontier voice AI for long-form multi-speaker speech generation and recognition. (`text-to-speech`, `speech`, `multi-speaker`)
- **[IndexTTS](https://github.com/index-tts/index-tts)** - Industrial-grade controllable zero-shot text-to-speech system. (`text-to-speech`, `voice-cloning`, `zero-shot`)
- **[Sesame CSM](https://github.com/SesameAILabs/csm)** - Conversational Speech Model that generates natural dialogue audio from text and audio context. (`text-to-speech`, `conversational`, `voice`)
- **[SAM 2](https://github.com/facebookresearch/sam2)** - Meta Segment Anything Model 2 for promptable segmentation in images and videos. (`segmentation`, `vision`, `video`)
- **[Qwen3-VL](https://github.com/QwenLM/Qwen3-VL)** - Qwen open vision-language model series (successor repo to Qwen2.5-VL) for image, video, and document understanding. (`vision-language`, `multimodal`, `vlm`)
- **[InternVL](https://github.com/OpenGVLab/InternVL)** - Open-source multimodal model family competitive with proprietary VLMs on vision-language tasks. (`vision-language`, `multimodal`, `vlm`)
- **[Grounding DINO](https://github.com/IDEA-Research/GroundingDINO)** - Open-set object detection that localizes objects from free-text prompts, often paired with SAM. (`object-detection`, `open-vocabulary`, `vision`)
- **[AudioCraft](https://github.com/facebookresearch/audiocraft)** - Meta library for audio generation featuring MusicGen, AudioGen, and the EnCodec codec. (`music-generation`, `audio-generation`, `codec`)
- **[ACE-Step](https://github.com/ACE-Music/ACE-Step)** - Open music generation foundation model for fast, controllable song creation. (`music-generation`, `audio-generation`, `open-weights`)
- **[TRELLIS](https://github.com/microsoft/TRELLIS)** - Microsoft structured 3D latent model for generating versatile 3D assets from text or images. (`3d-generation`, `image-to-3d`, `generative`)
- **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** - Open-source, fully local voice synthesis studio supporting voice cloning, voice design, video dubbing, and dictation. (`voice`, `tts`, `local`, `audio`, `dubbing`)
- **[HyperFrames](https://github.com/heygen-com/hyperframes)** - Open-source AI video editor for editing, creating, and remaking footage directly with Claude Code, Codex, or HyperFrames Studio. (`video`, `editor`, `claude-code`, `codex`, `multimodal`)
- **[Sculta](https://github.com/wrong-nebula/sculta)** - Lightweight 1.2 MB pure-Rust B-rep 3D modeling engine and CLI built for AI agents as an alternative to headless Blender. (`3d`, `rust`, `cad`, `agents`, `cli`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="apps-and-workflows"></a>

## 💬 AI Apps, Chat UIs & Workflows

*30 entries · Chat interfaces, app builders, and workflow platforms for using models.*

- **[Open WebUI](https://github.com/open-webui/open-webui)** - Self-hosted, extensible AI interface that runs offline and connects to Ollama, OpenAI-compatible APIs, and ACP agents. (`ui`, `self-hosted`, `ollama`, `chat`)
- **[Dify](https://github.com/langgenius/dify)** - Open-source visual platform for building agentic workflows and RAG pipelines, publishable as web apps or APIs. (`workflow`, `rag`, `visual-builder`, `low-code`)
- **[n8n](https://github.com/n8n-io/n8n)** - Fair-code workflow automation platform with native AI agent capabilities, a visual canvas, custom code, and 1,500+ integrations. (`workflow`, `automation`, `agents`, `integrations`)
- **[Langflow](https://github.com/langflow-ai/langflow)** - Visual platform for building and deploying AI agents and workflows, with built-in API and MCP servers that expose each flow as a tool. (`workflow`, `visual-builder`, `agents`, `mcp`)
- **[OpenDesign](https://github.com/nexu-io/open-design)** - Local-first, open-source collaborative AI design agent workspace for creating motion, prototypes, and websites with Claude Code, Codex, and other agents. (`design`, `workspace`, `prototyping`)
- **[LobeHub (formerly LobeChat)](https://github.com/lobehub/lobehub)** - Open-source chat UI and agent workspace, formerly LobeChat, for running teams of agents across many model providers with plugins and knowledge bases. (`chat-ui`, `agents`, `self-hosted`, `workspace`)
- **[LibreChat](https://github.com/LibreChat-AI/LibreChat)** - Self-hosted, multi-provider AI chat platform with agents, MCP, skills, artifacts, code interpreter, web search, and memory. (`chat-ui`, `self-hosted`, `multi-provider`, `agents`)
- **[Cherry Studio](https://github.com/CherryHQ/cherry-studio)** - Cross-platform desktop AI client and workspace for chatting with many model providers, running agents, and managing assistants. (`chat-ui`, `desktop`, `assistants`, `multi-provider`)
- **[Chatbox](https://github.com/chatboxai/chatbox)** - Cross-platform desktop and mobile AI client that connects to hosted and local LLM providers with a polished chat experience. (`chat-ui`, `desktop`, `mobile`, `local-models`)
- **[SillyTavern](https://github.com/SillyTavern/SillyTavern)** - Highly customizable, locally installed LLM frontend for power users, with deep support for character chat, extensions, and many model backends. (`chat-ui`, `self-hosted`, `local-models`, `customizable`)
- **[NextChat](https://github.com/ChatGPTNextWeb/NextChat)** - Lightweight, cross-platform AI chat assistant that can be self-hosted and used across web, desktop, and mobile clients. (`chat-ui`, `self-hosted`, `cross-platform`)
- **[Hugging Face Chat UI](https://github.com/huggingface/chat-ui)** - Open-source chat interface that powers HuggingChat, built for self-hosting conversations with open models. (`chat-ui`, `self-hosted`, `huggingchat`)
- **[Activepieces](https://github.com/activepieces/activepieces)** - Open-source AI workflow automation platform for building AI agents and automations, with hundreds of integrations exposed as MCP servers. (`workflow`, `automation`, `agents`, `mcp`)
- **[Sim Studio](https://github.com/simstudioai/sim)** - Open-source visual builder for turning company workflows into background AI agents, with many integrations, durable execution, and observability. (`workflow`, `visual-builder`, `agents`, `automation`)
- **[Coze Studio](https://github.com/coze-dev/coze-studio)** - Open-source, all-in-one visual platform from ByteDance for building, debugging, and deploying AI agents and workflows. (`agents`, `visual-builder`, `workflow`, `low-code`)
- **[FastGPT](https://github.com/labring/FastGPT)** - Knowledge-base platform with data processing, RAG retrieval, and visual AI workflow orchestration for building and publishing LLM apps. (`workflow`, `rag`, `visual-builder`, `knowledge-base`)
- **[MaxKB](https://github.com/1Panel-dev/MaxKB)** - Open-source platform for building enterprise-grade knowledge-base agents and AI applications with workflow orchestration. (`agents`, `rag`, `workflow`, `enterprise`)
- **[Vane (formerly Perplexica)](https://github.com/ItzCrazyKns/Vane)** - Open-source, self-hostable AI answering engine, formerly Perplexica, that searches the web and cites sources in generated answers. (`ai-search`, `self-hosted`, `citations`, `perplexica`)
- **[Khoj](https://github.com/khoj-ai/khoj)** - Self-hostable AI second brain that answers questions from the web or your documents and supports custom agents, scheduled automations, and deep research. (`ai-search`, `second-brain`, `deep-research`, `self-hosted`)
- **[Open Notebook](https://github.com/lfnovo/open-notebook)** - Open-source, privacy-focused implementation of NotebookLM for chatting with, organizing, and generating content from your own sources. (`notebooklm`, `workspace`, `research`, `self-hosted`)
- **[SurfSense](https://github.com/MODSetter/SurfSense)** - Open-source NotebookLM alternative for private, air-gapped AI over confidential documents and connected knowledge sources. (`notebooklm`, `research`, `privacy`, `self-hosted`)
- **[Quivr](https://github.com/The-Vibe-Company/quivr)** - Open-source engine that turns continuous content streams into search and monitoring, with durable ingestion, hybrid search, and alerts. (`search`, `workspace`, `ingestion`, `monitoring`)
- **[Morphic](https://github.com/miurla/morphic)** - Open-source AI-powered search engine with a generative UI that presents answers, sources, and follow-up questions. (`ai-search`, `generative-ui`, `citations`)
- **[GPT Researcher](https://github.com/assafelovic/gpt-researcher)** - Autonomous deep-research agent that plans, searches, and compiles cited research reports on any topic using any LLM provider. (`deep-research`, `agents`, `reports`)
- **[STORM](https://github.com/stanford-oval/storm)** - Stanford LLM-powered knowledge curation system that researches a topic and writes a full-length, citation-backed report or Wikipedia-style article. (`deep-research`, `reports`, `citations`)
- **[bolt.new](https://github.com/stackblitz/bolt.new)** - StackBlitz's open-source AI app builder that prompts, runs, edits, and deploys full-stack web applications in the browser. (`app-builder`, `full-stack`, `webcontainers`)
- **[bolt.diy](https://github.com/stackblitz-labs/bolt.diy)** - Community-driven open-source version of bolt.new that prompts, runs, edits, and deploys full-stack web apps using any LLM you choose. (`app-builder`, `full-stack`, `any-llm`)
- **[Dyad](https://github.com/dyad-sh/dyad)** - Local, open-source AI app builder and alternative to v0, Lovable, Replit, and Bolt that runs on your own machine. (`app-builder`, `local-first`, `full-stack`)
- **[Onlook](https://github.com/onlook-dev/onlook)** - Open-source, AI-first visual design tool for building, styling, and editing React code directly on the canvas. (`app-builder`, `visual-editor`, `design-to-code`)
- **[screenshot-to-code](https://github.com/abi/screenshot-to-code)** - AI tool that converts screenshots, mockups, and designs into clean HTML, Tailwind, React, or Vue code. (`app-builder`, `screenshot-to-code`, `ui-generation`)

<p align="right"><a href="#top">↑ Back to top</a></p>
