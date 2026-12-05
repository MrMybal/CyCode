# Native automation with CyMCPSDK

Current sources use **CyMCPSDK 0.8.0**, revision
`721df76c33e49d7d7b05bb55dc388e2b2207184b` (see `app/cymcp-source.lock.json`).
Standalone distribution 0.1.6 includes the four local access profiles and defaults to Free. Version 0.1.5 introduced the native integration. The package version is independent of the historical engine contract version 0.2.3.
Core remains headless. There is no chat, Conversation, AI provider or ChatUI.

## Build and ownership

```text
python app/scripts/fetch_dependencies.py --core-only
python app/scripts/build.py --core-only --no-install --cymcp-source <clean-CyMCPSDK-checkout> --curl-root <libcurl-prefix>
```

The build reads the exact clean SDK source pin and compiles Core, Platform, Http
and MCP, plus CodeMode by default. AI, Local, ChatUI, ChatApp, examples and SDK/native tests are disabled.
`prepare_cymcp.py` prefers the supplied/sibling local checkout; Git is a fallback
only when local sources are absent. It never resets a local checkout.
SDK HTTP(S) now requires TLS-enabled libcurl development files. Use
`--curl-root`, `CURL_ROOT` or `CMAKE_PREFIX_PATH`; an ordinary system installation
needs no extra option. The validated Windows build uses static libcurl 8.23.0
with Schannel. The standalone packager includes its curl licence, but does not
automatically collect external DLLs from a shared/custom libcurl build.
Embedders can keep `CYCODE_BUILD_AUTOMATION=OFF`: `CyCode::Core` has no SDK or UI
dependency. Opt into `CyCode::Automation` to use the same registry as the CLI/MCP.
One Engine owns documents, index, services, validation, transactions and Undo/Redo.
The adapter routes all 257 canonical contracts to that Engine. Every registered business operation is discoverable through the compact gateway; project scope, permissions and installed backends still apply. It adds no Python
editor model and does not substitute SDK ripgrep for Core indexed search.

## CLI and stdio MCP {#connect}

```text
cycode_cli --sdk --workspace <project> --data-dir <private-state> list-operations
cycode_cli --sdk --data-dir <private-state> describe-operation index_symbols
cycode_cli --sdk --workspace <project> --data-dir <private-state> invoke search_text --params-file query.json
cycode_cli --sdk --workspace <project> --connection-state <private-root> --disable-plugins mcp
```

A tested `query.json` is `{"query":"answer","engine":"index","waitMs":20000}`.
`invoke` returns domain JSON; failures produce JSON on stderr and exit 1. Help
uses `--help`. `--params` and positional JSON remain available; use a params file
for large inputs or shell-independent quoting. No GUI or Python MCP runtime is
needed. The native `WORKSPACE METHOD [JSON]`, `WORKSPACE --stdio`, `WORKSPACE
--serve DESCRIPTOR`, diagnostic options and `--version` remain unchanged.

New client configurations launch `cycode_cli --sdk` directly. `--connection-state`
allocates a private SDK/job directory per connection while sharing the installation-
owned persistent index under `<private-root>/index`. It sets no global PATH.
The index warms on the first real operation (disable with `CYCODE_INDEX_AT_START=0`).
Explicit `CYCODE_INDEX_DIR` retains precedence. A warm/lazy semantic backend is
not proof of exhaustive compiler coverage or the availability of clangd.

Default **compact** advertises exactly five official SDK tools:
`cy_tools_search`, `cy_tools_describe`, `cy_tools_call`, `cy_resources_read`,
`cy_resources_grep`. Discover one operation and retain its schema for the connection:

```json
{"name":"search_text","arguments":{"query":"answer","engine":"index","waitMs":20000}}
```

That object is the argument to `cy_tools_call`. `direct-full` exposes canonical
names directly. Legacy `code`/`full` profiles retain `op_<id>`, the nested
`op_core_invoke` envelope, `cy_get_job`, `cy_cancel_job`, tasks and discovery.
`app/tool.py` forwards existing Python commands/options to the native host;
its `invoke` retains the historical final-job envelope. `agent_host.py` remains
an old-configuration shim. New clients do not load either Python entry.
`--backend native`/empty and empty `--model` remain accepted; there is no inference model.

## Permissions and existing instances

The default local profile is **Free**, independently of compact/full tool discovery.
It uses `LocalAccessProfile::free`, a registry with `Policy::allow_all()` and
`LocalHttpServer::UnauthenticatedLoopback` bound to `127.0.0.1`. An MCP client needs
only the `/mcp` URL, without a token or another operation confirmation. Native
schemas, revision guards, workspace boundaries and configured import/export roots
still apply. Free exposes the registered operations to other local processes.

| `--local-access-profile` | HTTP token | Registered operations |
|---|---|---|
| `free` (default) | No | All |
| `local-controlled` | No | Host permissions |
| `token-only` | Required | All |
| `protected` | Required | Host permissions |

`CYCODE_MCP_ACCESS_PROFILE` supplies the same setting. Existing explicit profiles
are preserved. Without a selected profile, an explicit legacy `--access read|edit`,
`--permissions` or `CYCODE_PERMISSIONS` keeps controlled behavior; an unset
configuration migrates to Free. Server state records the selected profile in
`local-access.json`, reused on restart. Explicit arguments/environment override it.
In controlled modes, `--permissions workspace.write,process.execute` grants only
those rights; `--access edit` selects document/VCS/process/plugin rights. Manager
refresh preserves existing profiles, rights and disabled connections. `--owner`
retains the trusted local-operator flow. Stdio connections use the host's local
identity; the token requirement in the table concerns HTTP.
Host roots and credentials cannot be changed through operation JSON.

Use `--native-descriptor <private-native.json>` to act on an Engine already owned
by an IDE/Reader; unsaved text, native plans and Undo history remain in that owner.
No second Engine is started in this mode. Use `serve --service-descriptor FILE`
to publish read/edit loopback HTTP endpoints. Their private descriptor
retains `url`, `readToken`, `editToken` and adds `readUrl`, `editUrl`, `mcpReadUrl`,
`mcpEditUrl`, plus `localAccessProfile`, `requireToken` and `controlOperations`.
`--bridge-config FILE --access read|edit mcp` connects to that actual
service; `--connect URL` accepts a base URL, `/mcp` or `/v1`, with `CYMCP_TOKEN`
only for token profiles (`CYTOOLS_TOKEN` is a legacy alias).
The old `/v1` job protocol is kept. Tokens bind a trusted endpoint identity;
caller-supplied principal fields never grant rights. SDK origins/bearer checks
remain enabled. Protected roles use separate ports and tokens; Free permits all
registered operations on either port and its descriptor contains empty tokens.
A shared role credential shares job/resource ownership: issue separate services/
credentials when independent actors need isolation. Never publish descriptors.

## Local public discovery {#public-discovery}

While `serve` is running, its existing loopback listeners publish
`GET /.well-known/cymcp` using the SDK's `LocalMcpEndpoint`. The only fields are
`protocol: "mcp"`, `path: "/mcp"`, `name: "CyCodeCore"`, `version` and
`requiresToken`. The version matches the actual MCP serverInfo (SDK 0.8.0);
the native engine contract version remains separate. The announcement is readable
without a token even in Protected mode, and contains no tool catalogue, arguments,
workspace path or credential. SDK Host/Origin checks and no-store caching apply.

The dedicated MCP handler and profile callback govern `/mcp`. The ordinary `/v1`
handler retains its existing role and authentication behavior: Free is permissive,
Local controlled checks host rights without a token, and token profiles still
authenticate. No additional SDK operation gate is introduced for Free. Stdio
connections do not create an HTTP listener or publish an announcement.

```text
cycode_cli --sdk probe-local-mcp http://127.0.0.1:PORT/mcp --timeout 3
```

This calls official `probe_local_mcp` for one URL, returning `active`,
`authentication_required` or `unverified` plus verified identity metadata.
It does not enumerate ports, load tools, invoke business operations or start
the native index. The default total probe budget is 800 ms. CyMCPHub owns port
enumeration and presentation; protected identity is obtained from the public
announcement, not from an arbitrary 401 response.

An embedding host can use `Host::mcpServer("CyCodeIDE")` to publish its own name
in MCP discovery. Existing calls keep the default `CyCodeCore` name. No UI, chat
or provider implementation is added to Core. The published 0.1.6 package predates
this source update and its discovery announcement; compile the current sources
to use it until a new distribution is published.

## Durable jobs and compatibility

CyMCPSDK supplies the registry, policy, executor, MCP, resources, HTTP and metrics;
it has no persistent scheduler/database compatible with the former Python SDK.
The Core adapter therefore owns its durable jobs and identities. Queues have
priority, RAM admission, exclusive groups, queue/execution deadlines and bounded
disk admission. A native cancellable action retains its worker until the actual
Engine/process acknowledges cancellation. A committed/noncancellable transaction
is never interrupted by discarding its reservation.

Mutations receive durable identities before execution. Terminal outputs and full
structured native errors are saved under `<state>/jobs/*.json`; ownership and
sessions are retained in `identities.json`. `core_job_submit/get/list/cancel`
expose those jobs through compact discovery. Transient resource TTL never deletes
durable results. A restarted queued/running job becomes Interrupted/Failed and
is **never replayed**. A disconnected or cancelled mutation must be reconciled
with its job/native change receipt before another action is considered.
Persistence failure reports `ResultPersistenceFailed` with the job ID and actual
output; invalid native output retains its actual result in error details.

Existing `state.sqlite3` records are converted once by the shipped **stdlib-only**
`app/scripts/migrate_legacy_jobs.py --state-dir <state>`. The installed native CLI
runs that conversion when its bundled Manager Python/helper is available; source
builds can run it explicitly. It refuses a live old runtime lock. Old databases,
credentials, artifacts and output paths remain intact; it never runs old jobs.
A missing import raises MigrationRequired instead of silently hiding old jobs.
Import/export controls require explicit `files.import`/`files.export` permissions
and trusted `--import-root`/`--export-root`. Copies/results are retained under quota,
not substituted for native workspace files; export includes preserved legacy job
artifacts with adjusted output paths. No arbitrary filesystem root is exposed by MCP.

## Independent optimizations and actual limits

- Discovery: `--mcp-profile compact|direct-full|code|full`.
- Inline threshold: `--mcp-inline-bytes` (16 KiB default); larger JSON results use
  private SDK handles with complete UTF-8-safe 32 KiB chunk reads. `cy_resources_grep`
  is literal grep of registered snapshots/contracts, not a workspace scan.
- Retention: `--mcp-result-ttl-seconds` (300); memory quota
  `--mcp-result-memory-bytes` (64 MiB); optional `--mcp-spool DIR` and
  `--mcp-result-disk-bytes` (1 GiB). Spooling defaults off; threshold is 1 MiB.
  Expiration never replays a call. Recover durable jobs or explicitly issue a new read.
- Cache: `--mcp-cache-ttl-ms` (30000); zero disables TTL reuse. SDK discovery/resource
  metadata supports TTL and explicit refresh; tool mutations are never cached/replayed.
- Optional `--mcp-notifications`: native event metadata updates
  `cycode://workspace/changes` and the SDK change feed. Subscription delivery depends
  on negotiated MCP/transport support; older clients must use TTL/refresh.
- Optional `--mcp-telemetry FILE`: private JSONL duration/status/byte-count/cache
  metadata only. No source, result text, token, request/client/session IDs or secrets.
- Jobs: `--job-disk-bytes` (1 GiB), `--job-ram-bytes` (512 MiB reservation budget).
  These are admission budgets, not a bound on total Engine/process memory.

The SDK JSON Schema profile does not support `pattern`, `dependentRequired` or
`contains`. The host retains and enforces the complete canonical contracts,
including conditions/alternatives; SDK discovery carries their structural projection.
Fetch `cycode://contracts/<id>` or `core_contract` for the exact contract. Native
errors preserve details in the JSON-encoded MCP error message; durable jobs keep
those fields directly. Resources never expose private host state directories.
Native transport budgets and the existing paged document/search cursors still apply.
Windows x64 is the validated platform for this migration; Linux/macOS await execution.

## Packaging and validation

```text
python app/scripts/prepare_manager_runtime.py
python app/scripts/build_manager.py --cyui-source <pinned-CyUI>
python app/scripts/package_core.py --revision <clean-commit> --build <production-build> --executable <accepted-cli> --manager-executable <manager-build>/Release/CyCodeManager.exe --cyui-source <pinned-CyUI> --manager-bundle <verified-bundle> --tools-root <verified-tools> --documentation app/Documentation --output <new-output-directory>
python app/scripts/verify_sources.py
python app/scripts/generate_mcp_reference.py --check
python app/scripts/verify_native_automation.py --executable <production-cli> --fixture <new-isolated-directory>
```

The verification command is explicitly opt-in, uses an external dev-only `mcp==1.30.0`
client and starts production Core processes; it compiles no test executable.
Manager Python is pinned CPython standard library only: no CyToolsCore, Python
MCP server, third-party wheels or site-packages in new packages. Native SDK MIT
and transitive notices ship with them. clangd remains a reviewed optional private
installation; the native SDK HTTPS helper verifies pinned size/SHA-256 and resumes
complete bounded ranges. No GitHub Actions, publication or antivirus changes are
part of this migration.

## SDK 0.8.0 integration {#sdk080}

The exact clean source pin is `721df76c33e49d7d7b05bb55dc388e2b2207184b`.
The SDK is compiled from source; Core/Platform/Http/MCP remain the required
modules. AI, Local, ChatUI, examples and SDK test binaries remain disabled.
CodeMode is compiled and active by default in the compact CLI. Shared CyInsight instrumentation remains optional.

### Discovery and native result grep

Compact discovery defaults to six SDK tools, including embedded Code Mode. `--no-mcp-code-mode` retains the five-tool mode. The
application metadata view uses dotted names: `documents.read`,
`workspace.files`, `index.symbols`, `jobs.get`, `runtime.describe`. Native
underscore IDs, contracts and durable job records do not change. Existing
underscore `cy_tools_call`/`cy_tools_describe` inputs remain accepted without
adding duplicate discovery rows. The metadata view refreshes at gateway request
boundaries when the original registry revision changes; forwarding always invokes
the original registry's current handler, schema validation and policy.

`cy_tools_search({view:"categories"})` returns function counts and filtered totals.
Use `category`, `query` and `nextCursor` consistently. Load only selected schemas.
SDK result grep accepts `grep:{text,ignore_case,limit,context_lines}` on
`cy_tools_call`. It retains the full result once; continue with `cy_resources_grep`
and its URI/cursor, never by replaying the source action. The filter uses SDK
native code, not an external grep tool. Retained resources keep their principal,
TTL, quotas, cancellation and ownership rules. Core index/semantic search remain
separate native operations.

### Optional embedded execution

Code Mode is built by default. Keep `-DCYMCP_BUILD_CODE_MODE=ON` or use `--code-mode`; opt out with `-DCYMCP_BUILD_CODE_MODE=OFF` / `--no-code-mode`.
The exact QuickJS-NG source is pinned by the SDK. `CYMCP_QUICKJS_SOURCE_DIR` or
`--quickjs-source` supplies an explicit local source override. The compact CLI activates it automatically when compiled; `--mcp-code-mode` or `CYCODE_MCP_CODE_MODE=true` also selects it explicitly. `--no-mcp-code-mode` or `CYCODE_MCP_CODE_MODE=false` disables it. Historical profiles remain unchanged unless JS is explicitly requested.
An unavailable module raises Unsupported. The old `--mcp-profile code` is still
legacy job presentation; embedded JavaScript requires the compact profile.

`cy_tools_execute` runs an async function body with `input`. Use `tools.search`,
`tools.describe`, `await tools.call` and `resources.read/grep`, returning only
selected useful values. See `app/examples/mcp-code-mode.js`. JS runs in-process;
there is no Node.js, shell, helper process or implicit file/network capability.
Permissions and complete native contracts still apply. Mutations keep their durable
owner and revision guards; errors do not undo or replay completed actions.
`--mcp-code-mode-workers` explicitly selects 1..32 workers (default 1), and
`--mcp-code-mode-cpu-ms` selects 1..60000 ms active time (default 5000).
Other VM limits are available through `Options::codeModeOptions`.

Core supplies native MCP, not an AI conversation/provider adapter. Configure the
external CLI's actual supported MCP connection; dynamic tools are not fabricated
for adapters that do not support them. The existing native CLI and compatibility
Python launchers remain available; Python is not a Code Mode runtime.

### Optional documentation index

The CLI indexes the installed CyDoc links/AI guide by default, without loading document bodies. `--no-mcp-documentation` disables that index. Use `--mcp-documentation-defaults` to select the built-in index explicitly, or
`--mcp-documentation FILE` / `CYCODE_MCP_DOCUMENTATION` for a
`cycode-documentation-index/1` configuration. C++ embedders retain explicit control over their own index. Custom indexes replace the default metadata. The SDK supports CyDoc, Markdown, HTML, PDF, OpenAPI and custom format labels.
`cy_tools_search({view:"documentation",kind:"ai"})` returns links and metadata,
without loading documents or placing their contents/URLs in the bootstrap.

An optional `file` explicitly selects a host-owned UTF-8 text resource; relative
paths resolve beside the configuration, not the workspace. Its default maximum is
4 MiB, configurable up to 32 MiB with `maximumBytes`. Only metadata is examined
at registration. First read loads an immutable snapshot, checking source changes;
subsequent chunks read that snapshot. A bare reader/web/PDF link does not become
a resource automatically. C++ hosts may add other authorized resources through
`Host::resources()`. See `app/examples/mcp-documentation.json`.

### Shared CyInsight session

`CYMCP_ENABLE_INSIGHT=ON` (`--insight` in the build script) links one shared
CyInsightLib runtime. `FETCHCONTENT_SOURCE_DIR_CYINSIGHTLIB` / `--insight-source`
selects local sources; otherwise the SDK retains its exact upstream pin. The CLI
owns a single session only when `--mcp-trace FILE` or `CYCODE_TRACE_FILE` is set.
It outlives native owners, transports, jobs and VM workers. Embedders own their
session; Host and the SDK libraries never start another one. Scope names are
static, and traces exclude arguments, JS, links, contents, results and secrets.
Disabled builds need no runtime and do not evaluate macro arguments.

Instrumented Windows packages must include the matching `CyInsightLib.dll`;
the Core packager collects it and its unchanged MIT notice. QuickJS is static;
its notice is redistributed without qjs or another JS executable. Linux/macOS
hosts must retain the shared runtime and loader paths when instrumentation is
selected; no such dependency is required with tracing disabled. The new gateway
uses portable C++; full Core Android support is not established by SDK Android
module support alone.

### Explicit production validation

```text
python app/scripts/build.py --core-only --no-install --cymcp-source <locked-SDK> --code-mode --insight
python app/scripts/build.py --core-only --no-install --cymcp-source <locked-SDK> --no-code-mode
python app/scripts/verify_sdk080.py --executable <code-mode-build>/cycode_cli --without-code-mode <plain-build>/cycode_cli --fixture <new-private-directory> --trace
```

The Python harness is dev-only, uses the official MCP client and runs production
CLI instances. It never compiles a native test executable. It checks discovery,
categories/counts/pagination, native grep/context/retention, documentation laziness,
real reads/guarded edits, Code Mode chains/parallel calls/limits, controlled denials,
public discovery, all four access profiles, private ownership and concurrent
HTTP/stdio requests. `--trace` requires an instrumented primary executable.
No workflow, release, installer or user workspace is changed by those commands.

Local verification on 2026-12-05 passed on Windows x64 (Release, Code Mode and
CyInsight compiled both on and off) and Ubuntu 24.04 x86_64 through WSL (Release,
Code Mode compiled on, CyInsight off; JavaScript enabled and disabled at runtime).
The acceptance suites exercised all 257 native operation descriptors, retained
grep pages without action replay, documentation resources, real guarded edits,
all four HTTP access profiles, 24 concurrent stdio requests per suite and 40 HTTP
requests per profile with eight client workers. Modern stateless requests sharing
an ID across channels and cancellation of an active VM also passed. The existing
production acceptance suite passed on Windows, including native indexed search,
paged edits, Undo/Redo, durable job restart/ownership, resource expiry, CMake child
cancellation and metadata-only telemetry. Gitleaks reported no findings.
Android and macOS application builds were not executed in this validation.
