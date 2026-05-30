# Installation Guide

This guide explains what needs to be installed and configured for Opencode-Ultrathinker. It intentionally avoids exact command sequences because every local OpenCode, Node, Python, provider, and MCP setup is slightly different, depending on your local environment, operating system, computer, and million (or even billion) other things.

Use this as a checklist.

## 1. Base environment

Recommended environment:

- macOS, Linux, or WSL/Linux-like shell.
- OpenCode installed and working.
- Node.js installed.
- npm and npx available.
- Bun available if you want to use Bun-based MCP servers such as the YouTube transcript server.
- Python 3 available.
- Optional but recommended: Anaconda or Miniconda for isolated Python MCP environments.
- Git installed.

The original config was built on macOS, with Node installed through an nvm-managed path and several Python tools installed through Anaconda/Conda environments. Replace all local paths with your own paths.

## 2. Providers and model access

The config is provider-agnostic, but the included model routes assume access to:

- OpenAI / Codex-style models through the OpenCode provider setup.
- GitHub Copilot models through GitHub Copilot authentication.

My current personal setup uses:

- Codex Pro plan,
- GitHub Copilot Educational plan.

Your available models may differ. After connecting providers, inspect the model list in OpenCode and update `opencode.json` and the agent frontmatter accordingly.

## 3. Where the config lives

This repository is designed as a global OpenCode config template. Typical pieces to place in your OpenCode config directory:

- `opencode.json`
- `AGENTS.md`
- `planner-directive.md`
- `agents/`
- `skills/`
- `update_agents_model.py` if you want the helper script available locally

Local project-level OpenCode configs can override the global config. That is expected and recommended.

## 4. Required Node-side tools

Install or make available the Node-based tools used by the config:

- Node.js runtime.
- npm/npx.
- Bun/bunx for Bun-based tools.
- GitNexus CLI.
- MCP servers that are referenced by local paths in `opencode.json`, including Context7, GitHub MCP, Desktop Commander, Brave Search MCP, Google Maps MCP, and other Node-based MCP packages.

For a public fork, keep placeholders such as `<NODE_PATH>`, `<NPX_PATH>`, and `<GLOBAL_NODE_MODULES_PATH>`. For your private machine, replace them with real paths or use executable names if they are available on PATH.

## 5. Required Python-side tools

Install Python tools in a clean environment. Conda is recommended when you use several MCP servers at once.

Python-side tools in this config include:

- Reddit MCP server.
- Time MCP server.
- Simple arXiv MCP server.
- Gitingest MCP server.
- Data Explorer MCP server.
- Kaggle MCP server if you enable it.

Use separate environments when a tool has fragile dependencies. The original setup used Anaconda and a dedicated Python 3.12 Conda environment for some MCPs.

## 6. Macrodata

Install and configure Macrodata before relying on long-running continuity features.

Macrodata is expected to provide:

- persistent workspace state,
- journal logging,
- memory search,
- conversation search,
- project entity files,
- dreamtime-style summarization and preparation.

The config allows access to the Macrodata config/state directory. Replace the path with your own local Macrodata path.

## 7. GitNexus

Install and configure GitNexus for codebase graph intelligence.

GitNexus is expected to provide:

- repository indexing,
- embeddings/semantic search if enabled,
- symbol and relationship graph,
- impact analysis,
- context lookup,
- rename/refactor support,
- CLI fallback when MCP calls fail.

Keep GitNexus up to date. It changes frequently and new commits often improve the workflow.

## 8. Crawl4AI / crwl

Install Crawl4AI and make the `crwl` CLI available to OpenCode.

The global instructions expect agents to use `crwl` for rendered web scraping and documentation extraction. This is especially useful for modern JS-heavy docs, pricing pages, product pages, API references, and pages where simple fetch is not enough.

## 9. Search and research MCPs

Configure the research tools you want to use:

- Exa MCP for advanced web and code-context research.
- Brave Search MCP with your Brave API key.
- Fetcher MCP for single-page content retrieval.
- Context7 for library documentation.
- Reddit MCP for community research.
- YouTube Transcript and YouTube Data MCPs for video/transcript research.
- Simple arXiv MCP for academic papers.

Do not enable everything blindly. Start with the tools you actually need.

## 10. Repository and GitHub tools

For external repository analysis and GitHub workflows, configure:

- GitHub MCP with a GitHub personal access token.
- Gitingest MCP for repository ingestion.
- GitNexus for local graph analysis.

Keep GitHub write-capable tools gated behind approval unless you are very confident in your workflow.

## 11. Optional local automation tools

Optional but useful tools include:

- Puppeteer MCP for browser automation.
- Desktop Commander for local desktop/file workflows.
- Google Maps MCP for geospatial/place tasks.
- Kaggle MCP for dataset workflows.
- Memory MCP for experiments, though Macrodata is the main memory layer here.

These are disabled or approval-gated by default because they are more sensitive.

## 12. Secrets and environment variables

Before running the config, prepare placeholders for:

- GitHub personal access token.
- Brave Search API key.
- YouTube API key.
- Kaggle username and key.
- Google Maps API key.
- Any provider credentials required by OpenCode.

Never commit real secrets. Use environment variables, local ignored files, or your preferred secret manager.

## 13. Model updates

The repository includes `update_agents_model.py` to update model names across agent files. Use it when you switch providers, plans, model families, or reasoning settings.

The script is especially useful because there are many specialist agents and keeping them manually synchronized is annoying.

## 14. Final review before first run

Before using the harness on a real project, review:

- enabled MCPs,
- shell permissions,
- local paths,
- provider/model names,
- token placeholders,
- Macrodata path,
- GitNexus availability,
- project-specific local overrides,
- whether destructive tools require approval.

Run it first on a disposable repository or a low-risk project until you trust your configuration.
