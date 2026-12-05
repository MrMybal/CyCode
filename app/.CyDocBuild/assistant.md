## CyCodeCore assistant integration

This is assistant guidance, separate from the human manual's navigation/search.
The host application's instructions and the user's authorized scope take priority.
Use the installed `cycode-core` skill when available. No chat, model provider or
Python MCP server is part of Core.

### Discover once, investigate through the native index

The default CyMCPSDK compact gateway exposes five discovery/resource tools.
Find the relevant canonical operation with `cy_tools_search`, retain its schema
from `cy_tools_describe`, and invoke it with `cy_tools_call`. Do not repeatedly
load the entire catalogue or duplicate an indexed investigation with a full tree
scan. Use `search_text` with `engine: index`, then targeted `index_read`, document
reads, symbols/references and diagnostics as the question requires. Report the
actual index/backend status and coverage.

### Profiles, mutations and durable results

Free is the default local profile: HTTP MCP needs only its loopback URL and allows
registered operations without an extra SDK confirmation. Preserve explicit Local
controlled, Token only and Protected choices. The application's profile does not
override the user's scope or client policy. Arguments, workspace boundaries and
revision/disk guards remain validated.

Read live document revisions and review issued transaction plans before applying
changes. Apply/Undo does not save source files; save when the authorized task calls
for it. Use actual returned plan/job/cursor IDs. Inspect an issued durable job after
a lost response instead of replaying a mutation. Read complete resource chunks;
expiration does not rerun an action. Preserve private tokens, state and descriptors.

### Semantic coverage and documentation

Text indexing, compiler initialization, current-file observations and whole-project
semantics are distinct. Configure real compiler commands and generated headers.
Restored traversal metadata is historical, not fresh proof. Use continuation/result
pagination and keep unknown/error/remaining coverage explicit. No full Unreal or
Rider/CLion equivalence follows from one result.

The human workflow pages are `core-agents`, `native-automation`, `analysis-progress`
and `large-projects`. Public canonical schemas appear in the manual/API import;
implementation bodies, local project data, caches and credentials are not shipped.
Documentation build/validation instructions belong in `.CyDocBuild/README.md`,
outside the human reader. This update does not authorize publishing or Actions.
# CyMCPSDK 0.8.0 discovery

Prefer the compact gateway: search `cy_tools_search` with `view:"categories"`,
then an exact `category` and a query. Load only selected schemas with
`cy_tools_describe`. Categorized names such as `index.symbols`, `search.text`
and `documents.read` forward to the same original native operations. Underscore
IDs remain compatible and identify canonical contracts/durable records.

When a command result is large, pass `grep:{text,ignore_case,limit,context_lines}`
to `cy_tools_call`. Continue using the returned private resource and
`cy_resources_grep` with identical options/cursor; never replay a command to page
its output. This filters native command results, not the workspace or semantic index.

If the server advertises `cy_tools_execute`, embedded Code Mode can chain native
calls and return selected values. It has no Node.js, shell or implicit filesystem
or network. Host permissions, argument/revision guards and cancellation remain
authoritative; completed actions are not rolled back or retried on script errors.

In 0.1.10 the compact CLI enables Code Mode and indexes the installed AI guide/manual links by default. `view:"documentation"` exposes links without reading documents. `--no-mcp-code-mode` and `--no-mcp-documentation` retain explicit opt-outs.
Only entries advertised `readable` can be loaded by `cy_resources_read`.
CyDoc links alone do not expose reader contents to MCP. No documentation body
or full catalogue needs to be loaded at conversation startup.
