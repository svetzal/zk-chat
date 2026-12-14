# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Upgraded Mojentic from 3.0.0 to 4.0.0 (`mojentic>=4.0,<5`). With the OpenAI gateway, chats now use
  OpenAI's Responses API, so its newer reasoning models can use zk-chat's tools. Requests to OpenAI no
  longer set a temperature, because those models reject one.

### Security

- Moved transitive dependency `orjson` (via `chromadb`) from 3.12.0 to 3.11.9 to remediate
  PYSEC-2026-4404 (GHSA-gxwc-9pfr-x84p, heap buffer overflow in `orjson.dumps()`). OSV lists only
  3.12.0 and 3.13.0 as affected, and 3.13.0 is the latest release on PyPI, so no fixed release exists yet.
  A `[tool.uv]` constraint excludes the two affected versions and still allows a future patched release.
  `requirements.txt` was regenerated from `uv.lock`, which also syncs it with earlier lockfile-only updates.

### Fixed

- Installed Qt system libraries and configured `QT_QPA_PLATFORM=offscreen` in the CI validation job
  so the full pytest suite, including Qt tests, runs headless on GitHub's Ubuntu runners.

### Changed

- Upgraded dev dependency `pymdown-extensions` from 13.1.2 to 14.0 (no code or `mkdocs.yml` changes required).
  14.0 requires `markdown` >= 3.11.0, so `markdown` moves from 3.10.3 to 3.11.4. `uv.lock` keeps
  `pymdown-extensions` 12.3 and `markdown` 3.10.3 for Python 3.11.0–3.11.4.
- Upgraded `mojentic` from 2.1.0 to 3.0.0. mojentic 3.0 no longer sends default temperature,
  context window or output limit, so zk-chat now passes a shared `CompletionConfig`
  (`temperature=1.0`, `num_ctx=32768`, `max_tokens=16384`) to its chat sessions and direct LLM calls.
  This keeps the earlier behaviour, and Ollama does not fall back to a smaller server context window.
- Upgraded `mojentic` from 1.5.0 to 2.1.0. Test doubles for LLM gateways now return
  `LLMGatewayResponse` (the gateway's declared return type) instead of `LLMMessage`.
- Upgraded dev dependency `ruff` from 0.16.10 to 0.17.0 (no code changes required).
- Upgraded `typer` from 0.28.0 to 0.29.0 (no code changes required). typer 0.29 adds `pydantic` as a
  dependency; zk-chat already depends on it.
- Upgraded `typer` from 0.27.3 to 0.28.0 (no code changes required).
- Upgraded dev dependency `pymdown-extensions` from 12.3 to 13.0 (no code or `mkdocs.yml` changes required).
  13.0 requires Python >= 3.11.5, so `uv.lock` keeps 12.3 for Python 3.11.0–3.11.4.

### Security

- **CVE-2026-126360 — fixed**: upgraded transitive dependency `opentelemetry-api` (via `chromadb`,
  `mcp` and `fastmcp`) from 1.45.1 to 1.45.2, the fixed release. The rest of the OpenTelemetry family
  moved with it to keep versions matched: `opentelemetry-sdk`, `opentelemetry-proto`,
  `opentelemetry-exporter-otlp-proto-common` and `opentelemetry-exporter-otlp-proto-grpc` to 1.45.2,
  and `opentelemetry-semantic-conventions` and `opentelemetry-exporter-otlp-common` to 0.66b2. No code
  changes were required. `requirements.txt` was regenerated from `uv.lock`.
- **CVE-2026-128089 — fixed**: upgraded transitive dependency `dnspython` (via `email-validator` ←
  `pydantic`) from 2.9.0 to 2.9.2, the fixed release. No code changes were required. `requirements.txt` was
  regenerated from `uv.lock`, which also brings it in line with the already-locked `fastmcp`/`fastmcp-slim`
  4.2.0, `authlib` 1.9.5, `typer` 0.29.1 and `uncalled-for` 0.6.1.
- **CVE-2026-49272 (GHSA-3jp2-3mrg-2vxc) — fixed**: upgraded transitive dependency `oauthlib` (via
  `requests-oauthlib` ← `kubernetes` ← `chromadb`) from 4.0.0 to 4.0.1, the fixed release. No code changes
  were required. `requirements.txt` was regenerated from `uv.lock`, which also brings it in line with the
  already-locked `fastmcp` and `fastmcp-slim` 4.1.6 and `joserfc` 1.7.6.
- **CVE-2026-114613 (GHSA-j586-36cw-2gc2) — fixed**: upgraded transitive dev dependency `msgpack`
  (via `cachecontrol` ← `pip-audit[filecache]`, `dev` dependency group) from 1.2.2 to 1.2.4 (fixed in
  1.2.3). No code changes were required. `requirements.txt` is unchanged because it excludes dev
  dependencies.
- **CVE-2026-114605 — fixed**: upgraded transitive dependency `dnspython` (via `email-validator` →
  `pydantic[email]` → `fastmcp-slim`) from 2.8.0 to 2.9.0, the fixed release. No code changes were
  required. `requirements.txt` was regenerated from `uv.lock`.
- **CVE-2026-96760 — fixed**: upgraded transitive dependency `authlib` (via `fastmcp-slim`) from 1.8.0
  to 1.9.1. The fixed release for CVE-2026-96760 is 1.9.0; 1.9.1 also fixes CVE-2026-114615,
  CVE-2026-114616, CVE-2026-114617, CVE-2026-114618 and CVE-2026-114620. No code changes were required.
  `requirements.txt` was regenerated from `uv.lock`, which also brings it in line with the
  already-locked `fastmcp` 4.1.4.
- **CVE-2026-114603 — fixed**: upgraded transitive dependency `opentelemetry-api` (via `chromadb`,
  `mcp` and `fastmcp`) from 1.44.0 to 1.45.1, the fixed release. The rest of the OpenTelemetry family
  moved with it to keep versions matched: `opentelemetry-sdk`, `opentelemetry-proto`,
  `opentelemetry-exporter-otlp-proto-common` and `opentelemetry-exporter-otlp-proto-grpc` to 1.45.1,
  and `opentelemetry-semantic-conventions` to 0.66b1. This also adds `opentelemetry-exporter-otlp-common`
  0.66b1. Also regenerated the stale `requirements.txt` export so it matches `uv.lock`.
- **CVE-2026-111064, CVE-2026-111063, GHSA-2g87-pp6c-29x5 — fixed**: upgraded transitive dependency
  `aiohttp` from 3.14.3 to 3.14.5 (fixed in 3.14.4). Also regenerated the stale `requirements.txt`
  export so it matches `uv.lock`.
- **PYSEC-2026-4114 (CVE-2026-49265) — fixed**: upgraded transitive dependency `oauthlib` (via
  `requests-oauthlib` ← `kubernetes` ← `chromadb`) from 3.3.1 to 4.0.0, which uses constant-time
  comparison for PKCE `code_verifier` checks.
- **CVE-2026-45829 (ChromaToast) — acknowledged, not exploitable in this deployment**: ChromaDB ≤1.5.9
  contains a pre-authentication remote code execution vulnerability in its FastAPI server component
  (`chromadb.server`), triggered when an attacker sends a crafted collection-creation request that loads
  a remote embedding model before authentication is checked. zk-chat is not affected because it uses
  `chromadb.PersistentClient` (the embedded, in-process client — no HTTP server is started) and
  supplies externally computed embeddings rather than ChromaDB's built-in embedding functions. No
  patched release exists on PyPI as of 2026-09-20 (1.5.9 is still the latest release and OSV records
  it as `last_affected`); pass `--ignore-vuln CVE-2026-45829` to `pip-audit` until an upstream fix is
  released. Tracked in:
  https://www.bleepingcomputer.com/news/security/max-severity-flaw-in-chromadb-for-ai-apps-allows-server-hijacking/
- **PYSEC-2026-3813, PYSEC-2026-3814, PYSEC-2026-3815 — acknowledged, not exploitable in this deployment**:
  ChromaDB 1.5.9 (latest on PyPI, no fixed release) has cross-tenant authorization flaws in its server's
  RBAC provider and a `trust_remote_code` code-injection path in the server's collection-update API. All
  three require the ChromaDB HTTP server with authentication enabled; zk-chat uses the embedded
  `chromadb.PersistentClient` and never starts that server.

### Changed

- **fastmcp upgraded to 4.x** (`>=4.0.8,<5.0.0`, pulling in MCP SDK `mcp` 2.x): the previous
  `<4.0.0` cap was precautionary rather than a known incompatibility. MCP SDK v2 renamed the tool
  descriptor field `Tool.inputSchema` to `Tool.input_schema`, so tool discovery now reads
  `input_schema`; zk-chat's own internal descriptor dict keeps its `inputSchema` key, so the
  `MCPToolWrapper` contract is unchanged. STDIO (`mcpServers` dict) and HTTP (URL) client
  construction, tool discovery, argument coercion, and `call_tool` were verified end-to-end against
  a live fastmcp 4 server.
- Refreshed locked dependencies to their latest compatible versions (cyclopts 5.0.0, filelock 4.0.3,
  httpcore2/httpx2 2.13.1, openai 3.19.2, pyjwt 2.15.0, pytz 2026.4, starlette 1.7.0, fastmcp 4.0.9,
  googleapis-common-protos 1.75.4, huggingface-hub 1.33.0, platformdirs 4.11.13, ruff 0.16.9,
  uvicorn 0.54.0). `huggingface-hub` stays on 1.x (capped by `tokenizers`) and `pydantic-core` on
  2.46.5 (pinned exactly by `pydantic`); both are at their latest compatible versions.
- Regenerated `requirements.txt` from the lockfile; the checked-in export had drifted and still
  listed fastmcp 3.4.7 alongside other stale transitive pins.

- **Unified `max_distance` semantics**: `IndexService.query_excerpts` and `query_documents` now both treat `max_distance=None` as "no distance filtering" and any non-`None` value as a real threshold; the previous `0.0`-means-no-filter sentinel in `query_documents` has been removed. Behavior is unchanged for existing callers.

### Fixed

- **Full reindex no longer crashes on a new vault**: `ChromaGateway.reset_indexes` caught `ValueError`
  when it deleted a collection that did not exist yet, but chromadb 1.5.x raises
  `chromadb.errors.NotFoundError`. The first index of a new vault therefore failed with
  `Collection [excerpts] does not exist`. The gateway now catches `NotFoundError`, and its specs raise
  the real chromadb error instead of a `ValueError`.
- Standardized vault path normalization: bookmarks, vault config lookup, and vault
  resolution now all canonicalize to the symlink-resolved absolute path via a single
  helper (`normalize_vault_path`), so a vault reached through a symlink is no longer
  treated as a separate vault (preventing duplicate bookmarks, missed configs, and
  re-initialization loops).
- **Unreachable MCP server no longer blocks startup**: connecting to and discovering tools from a registered MCP server is now bounded by a 10-second timeout (the same `MCP_TIMEOUT_SECONDS` constant used for MCP cleanup); a server that fails to respond in time is logged with a warning and skipped, and the rest of the chat/agent session starts normally instead of hanging forever.
- **Corrupt vault config no longer crashes the app**: `ConfigGateway.load()` now recovers from a malformed `.zk_chat` file the same way `GlobalConfigGateway.load()` does — it logs a warning and returns `None` instead of propagating the parse/validation error. Its docstring now reflects this.
- **Stale ChromaDB index entries**: deleting a document now removes its document entry *and* all of its excerpt entries from the vector database; re-indexing an edited document purges its previous excerpts so orphaned excerpts no longer accumulate. Excerpt metadata now records the owning document path (`document_path`). Queries that hit an excerpt whose backing file no longer exists now skip it gracefully instead of surfacing stale results.
- **Renamed documents stay searchable**: renaming a document now removes the old path's document and excerpt entries from the vector database and re-indexes the document under its new path, so a renamed note is findable by search immediately instead of only after a full reindex.
- **Repeated passages across notes stay searchable**: excerpt entries in the vector index are now keyed by the owning document path and the excerpt's ordinal position, not just its text. Previously, two notes containing an identical passage produced colliding excerpt IDs — only one note's excerpt survived in the index and the other became unfindable for that content. Re-index your vault (`zk-chat index`) to regenerate excerpt IDs under the new scheme.

## [3.6.0] - 2026-04-11

### Added

- **Document and Index Services**: New compositional service layer (`DocumentService`, `IndexService`) for cleaner separation of concerns
- **Project Charter**: Added `CHARTER.md` defining project purpose, goals, non-goals, and target users
- **Executable Specs**: Added spec coverage for core logic modules including `ZkDocument.title` and `ChromaGateway` exception handling
- **Design Documents**: Comprehensive design documents for document references feature with token accounting and context management

### Changed

- **Architecture Refactoring**: Major internal improvements following Functional Core / Imperative Shell principles
  - Extracted `text_processing` module to eliminate duplication
  - Extracted `InitOptions` to eliminate implicit args contract
  - Centralized bootstrap configuration in single module
  - Extracted config resolution to pure functions
  - Extracted formatting logic to pure functions
  - Enforced `console_service` injection across all tools
  - Consolidated duplicate composition roots
  - Consolidated Zettelkasten services to reduce knowledge duplication
- **Graph Traversal Tools**: Removed `ExtractWikilinksFromDocument`, consolidated functionality into `FindForwardLinks`
- **CI/CD**: Simplified GitHub Actions workflow — removed broken venv caching, updated to actions/setup-python@v5
- **Dependencies**: Updated minimum version requirements for all core dependencies
  - mojentic: 0.8.2 → 1.0.0 (first stable release)
  - chromadb: 1.1.0 → 1.3.0
  - PySide6: 6.6.0 → 6.8.0
  - typer: 0.9.0 → 0.20.0 (removed deprecated `[all]` extra)
  - rich: added minimum version 14.0.0
  - pyyaml: added minimum version 6.0.3
- **Dependencies**: Updated 35+ transitive dependencies to latest compatible versions
- **Agent Guidance**: Consolidated agent guidance into unified `AGENTS.md`
- **Test Fixtures**: Hoisted duplicated test fixtures to module scope in index_service and vector_database specs

### Fixed

- **Python 3.11 Compatibility**: Resolved linting errors and compatibility issues
- **Excerpt and Document Querying**: Enhanced output with detailed results and improved logging

## [3.5.1] - 2025-11-06

### Fixed

- **Packaging**: Fixed missing `agent_prompt.txt` file in distribution package
  - Added `[tool.setuptools.package-data]` configuration to include `.txt` files
  - Resolves `FileNotFoundError` when running `zk-chat interactive` after installation

## [3.5.0] - 2025-11-05

### Added

- **MCP Server Management**: Added comprehensive support for managing Model Context Protocol (MCP) server connections
  - New `zk-chat mcp` commands to register, list, remove, and verify MCP servers
  - Support for both STDIO and HTTP MCP server types
  - Automatic server availability verification before entering chat/agent sessions
  - Persistent storage of MCP server configurations in global config
  - Rich CLI output with table formatting for server listings
  - Validation of server configurations with helpful error messages
- **MCP Tool Integration**: Added wrapper to integrate external MCP server tools
  - `MCPToolWrapper` class that adapts MCP tools to mojentic `LLMTool` interface
  - Automatic discovery of all tools from registered MCP servers
  - Async/sync conversion for tool execution
  - Connection lifecycle management per tool
  - FastMCP library integration for MCP client functionality
- **Bookmarks Management**: New `zk-chat bookmarks` command for vault bookmark management
  - `zk-chat bookmarks list` - Display all bookmarked vaults with last opened indicator
  - `zk-chat bookmarks remove <path>` - Remove vault bookmarks
  - Removed bookmark management flags from interactive/query commands for cleaner CLI
- **Documentation Site**: Complete MkDocs-based documentation site
  - Comprehensive guides for installation, configuration, and usage
  - Feature documentation for all tools and capabilities
  - Plugin development guide
  - Deployed to GitHub Pages via automated workflow
- **Index Diagnostics**: New `zk-chat diagnose` command for troubleshooting
  - Check index health and collection status
  - Run test queries to verify search functionality
  - Display sample documents and index statistics
- **Unified CI/CD Workflow**: Consolidated GitHub Actions into single workflow
  - Combined build, test, and publish into `validate-test-publish.yml`
  - Added GitHub Pages deployment for documentation
  - Virtual environment caching for faster CI runs
  - Test coverage artifacts and JUnit XML reports

### Changed

- **CLI Command Structure**: Improved command organization and consistency
  - Unified parameters between `interactive` and `query` commands
  - Both commands now support `--save`, `--unsafe`, `--git`, `--store-prompt`, `--reset-memory`
  - Consistent `--visual-model` flag across all commands
  - Removed obsolete `--agent` flag from integration tests
- **Model Recommendations**: Updated documentation with 2025 Ollama model recommendations
  - Primary recommendations now favor qwen3, gpt-oss, and gemma3
  - Added comprehensive visual model guidance (gemma3, qwen3-vl, llama3.2-vision)
  - Updated default models: qwen3:8b (text), gemma3:27b (vision)
  - Tiered recommendations by RAM (64GB+, 36-48GB, 16-32GB, 8-16GB)
  - Detailed performance characteristics and use case guidance
- **Integration Testing**: Enhanced test harness with visual model support
  - Separate configuration for text and visual models
  - Environment variables: `ZK_TEST_MODEL`, `ZK_TEST_VISUAL_MODEL`
  - Updated defaults: qwen3:8b (text), gemma3:27b (vision)
  - Automatic model passing to CLI via `--visual-model` flag

### Fixed

- **Document Not Found**: Fixed crash when indexed document doesn't exist on filesystem
  - Added proper error handling in `read_document` method
  - Returns empty string instead of crashing when file not found
  - Improved error messages for missing documents

## [3.2.2] - 2025-09-29

### Changed

- **Updated mojentic dependency**: Bumped to version 0.8.2 for enhanced reasoning model support
  - Improved compatibility with advanced reasoning models like o1-preview and o1-mini
  - Better temperature handling and response parsing for reasoning-focused workflows
- **Improved model compatibility**: Changed default temperature settings for chat sessions to accommodate different model types, especially reasoning models

## [3.2.1] - 2025-09-28

### Changed

- **Updated mojentic dependency**: Ensured compatibility with version 0.8.0 for reasoning model support
  - Supports o1-preview, o1-mini, and other reasoning-focused LLM models
  - Better handling of reasoning model response patterns and token usage

## [3.2.0] - 2025-09-28

### Added

- **Graph Traversal Tools**: New suite of fast, local wikilink analysis tools
  - `ExtractWikilinksFromDocument`: Extract all wikilinks from documents with line numbers and context
  - `FindBacklinks`: Discover what documents link TO a target document
  - `FindForwardLinks`: Discover what documents a source document links TO
- **LinkTraversalService**: New compositional service architecture for wikilink operations
  - In-memory graph indexing with LinkGraphIndex for fast path finding
  - Support for backlink/forward link discovery with caching
  - Link path finding between documents with configurable hop limits
  - Link metrics calculation for connectivity analysis
- **Comprehensive Test Coverage**: 25+ BDD-style tests covering all graph traversal functionality
- **Performance Optimizations**: Zero-token graph operations using pure text parsing

### Changed

- **Compositional Architecture**: Moved from monolithic design toward specialized services
- **Tool Integration**: All graph traversal tools integrated into agent with proper LLM descriptors

### Fixed

- **JSON Serialization**: Fixed datetime serialization errors in `find_zk_documents_related_to` and `find_excerpts_related_to` tools
- **Test Suite**: Updated ExtractWikilinksFromDocument tests to work with new LinkTraversalService architecture
- **Mock Configuration**: Corrected test mocks to properly simulate filesystem gateway interactions

## [3.1.0] - 2025-09-28

### Added

- Enhanced CLI structure with refactored command organization

### Fixed

- Updated max_distance handling in query_excerpts method for improved query accuracy
- Resolved ChromaDB telemetry compatibility issues with PostHog
- Updated test assertions to properly include max_distance parameter

### Changed

- Refactored argument namespace creation into a shared function for better code organization
- Improved dependency management by consolidating dev dependencies into pyproject.toml
- Enhanced code documentation and logging clarity

## [3.0.0] - 2025-09-26

### Changed

- Overhauled plugin approach, plugins have easier access to core zk-chat services like llm, filesystem, memory
- Integrated rich throughout for nicer and more consistent command-line appearance

## [2.6.1] - 2025-04-05

### Added

- Added a friendlier banner for the CLI

## [2.6.0] - 2025-04-01

### Added

- Visual analysis capability for images in Zettelkasten
  - Added AnalyzeImage tool for examining and describing image content
  - Added support for configuring a separate visual model
  - Updated CLI and GUI to support visual model selection
- ResolveWikiLink tool for converting wikilinks to relative file paths for navigation between documents

### Changed

- Locked chromadb version to 0.6.3 and chroma-hnswlib to 0.7.6 for compatibility

## [2.5.1] - 2025-03-28

### Fixed

- Improved new (to zk-chat) vault and first-time installation experience

### Changed

- Updated README and refactored CLI and config for model handling and environment setup
- Streamlined vault path handling and gateway selection in CLI
- Refactored commit message generation to use updated LLM method

## [2.5.0] - 2025-03-26

### Added

- Document deletion functionality for better document management
  - Added DeleteZkDocument tool for safely removing documents from the Zettelkasten
  - Implemented safeguards to prevent accidental deletion of non-existent documents

## [2.4.0] - 2025-03-25

### Added

- Document renaming functionality
- List documents tool for better document management

### Changed

- Enhanced function descriptions for Zettelkasten tools to improve clarity and usability

## [2.3.0] - 2025-03-24

### Changed

- Added the ability to select (per vault) which gateway to use (Ollama or OpenAI) for chat
- Improved code organization and documentation
- Enhanced error handling and logging
- Performance optimizations

## [2.2.0] - 2025-03-23

### Added

- Git integration for vault management
  - Added GitGateway for Git operations
  - Added UncommittedChanges tool to view pending changes
  - Added CommitChanges tool with AI-generated commit messages
  - Added --git command-line flag to enable Git integration

## [2.1.0] - 2025-03-22

### Added

- Added significantly improved document search
- Added class docstring for Zettelkasten class

### Changed

- Updated requirements.txt to match dependencies in pyproject.toml
- Removed unnecessary f-string in logger.info call

## [2.0.0] - 2025-03-22

### Added

- Vault path argument for command-line tools
- Bookmark management for vault paths in CLI
- Global configuration handling
- MarkdownUtilities for handling markdown files with metadata
- MarkdownFilesystemGateway for markdown file operations

### Changed

- **Breaking**: Refactored ChromaGateway to support multiple collections
- **Breaking**: Updated Zettelkasten integration with new gateway architecture
- Streamlined bookmark handling in CLI by removing deprecated options

## [1.5.1] - 2025-03-09

### Fixed

- Properly passing LLM instance to plugins to enable LLM capabilities

## [1.5.0] - 2025-03-09

### Added

- **Breaking**: Enhanced plugin system to provide plugins with access to LLM capabilities
- Support for multiple indexers in Zettelkasten (one for excerpts and one for document titles/summaries)

### Changed

- Restructured Zettelkasten to externalize indexing functionality

## [1.4.0] - 2025-03-09

### Added

- Enhanced testing guidelines with detailed BDD-style section
- Configuration passing to plugin initialization

### Changed

- Renamed internal "chunks" concept to "excerpts" for better clarity
- Extracted filesystem operations into a dedicated filesystem gateway
- Improved code organization and structure

## [1.3.0] - 2025-03-03

### Added

- Plugin system for adding tools

### Changed

- Removed wikipedia lookup tool and [made it a plugin](https://pypi.org/project/zk-rag-wikipedia/) instead

## [1.2.0] - 2025-03-02

### Added

- Smart Memory mechanism for long-term context retention
- Wikipedia Lookup tool for external knowledge

### Changed

- Enhanced configuration options through both CLI and GUI
- Improved model selection interface

## [1.1.0] - 2025-02-19

### Added

- Configurable Zettelkasten folder, use of ~/.zk_rag for configuration
- Document manipulation tools for creating and updating Zettelkasten content

### Changed

- Improved document indexing system
- Enhanced RAG query capabilities

## [1.0.0] - 2024-02-13

### Added

- Initial release
- Rudimentary Command-line interface
- RAG (Retrieval-Augmented Generation) queries
- Interactive chat with Zettelkasten context
- Integration with Ollama for local LLM support
- Markdown document indexing
- Basic document search and retrieval
