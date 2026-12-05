# CyCodeCore Manager

> Current source integration: [native CyMCPSDK CLI/MCP](NativeAutomation.md). The published compact gateway includes six tools with embedded Code Mode; Core has no chat or Python MCP runtime. Release-specific procedures below are retained for compatibility/history.

The current source replaces the old Win32 form with a standalone **CyUI Core**
desktop host. Agents/skills, dependencies and updates have separate views.
English/French, five themes, compact/comfortable density and DPI use CyUI's shared
controls. Preferences are retained per installation. Core itself remains UI-free.

## Private dependencies {#dependencies}

**Dependencies** detects clangd, ripgrep, Git, CMake, .NET, clang-tidy and lldb-dap
without executing them. A missing clangd opens this view on the first snapshot.
Other optional tools link to their official downloads; their installers are not
silently run. Compilers/build tools remain necessary for the corresponding tasks.

**Install private clangd** offers the official Windows x64 release **23.1.0**:
29,690,805 bytes downloaded, 101,011,414 bytes extracted, including built-in
headers and `LICENSE.TXT`. The executable alone is 51,872,768 bytes. Review the
source, destination and Apache-2.0 WITH LLVM-exception license before confirming.
CyMCPSDK native HTTPS downloads with pinned size/SHA-256, resumption, progress and cancellation.
Archive paths are validated before extraction; files are verified before selection.

The destination is `<CyCodeCore>/dependencies/clangd/23.1.0/`, beside `versions/`.
`dependencies/clangd/current.json` selects an immutable version, so updating Core
retains the tool. No global PATH, registry or existing LLVM installation changes.
Explicit `CYCODE_CLANGD` overrides retain priority; otherwise native Core prefers
this private selection before bundled/PATH/system locations. Reload MCP clients
after installing/selecting a different version. `language_status` now distinguishes
`executablePresent`/`requiresInstallation` from an idle, lazily started backend.

## Compact MCP discovery {#mcp-profile}

New managed connections default to **On-demand tools (compact)**: five official
CyMCPSDK gateway tools. Search by capability, describe only the chosen canonical
operation and call it through `cy_tools_call`. **Full catalogue** selects direct
canonical tools. Existing `code`/`full` receipts retain their legacy job envelopes
and existing permissions when refreshed. All profiles use the same native registry.
See [native automation](NativeAutomation.md) for independent resource/cache/metrics
options, connection syntax, durable recovery and measured validation.

## Agents and skills {#agents}

Current sources add **Local MCP profile**: Free (default), Local controlled,
Token only and Protected. HTTP Free needs only the local address; the controlled
profiles retain host rights. Refresh preserves explicit profiles and legacy
read/edit choices; configurations with no choice migrate to Free. Tool catalogue
presentation (compact/full) is a separate setting. See the
[profile table](NativeAutomation.md) for CLI names and transport behavior.

Open **CyCodeCore Manager** from the Start menu after installing Core 0.1.4 or
later. It replaces CyCodeUpdater. Core's installer no longer asks for a project
and never writes an agent configuration or installs a personal skill by itself.

1. Select one or more applications. Select **This project** or **My user account**.
2. Select **Install the CyCode Core skill**, **Configure the local MCP connection**,
   or both. A personal skill alone needs no project. An MCP connection always
   binds a specific existing project; it does not grant access to every folder.
3. Choose the local access profile. Free permits the registered operations;
   controlled profiles use the selected read-only or edit/build rights. Native
   plugins stay off unless explicitly enabled by the host.
4. Select **Preview changes**, review the target paths, then **Apply**. The manager
   retains other servers/settings and makes private backups before writing.
5. Trust/reload the connection in the selected client. File configuration is not
   proof that a client loaded the server, activated a skill or used a native tool.

The same official CyToolsCore MCP adapter is used for every client. A small
launcher allocates a separate SDK job-data directory for each host invocation;
clients and old/new generations never silently reuse a live SDK data root.
The manager never starts Core while preparing or applying configurations.

| Profile | Project MCP file | Personal MCP file | Skill location |
| --- | --- | --- | --- |
| Codex | `.codex/config.toml` | `~/.codex/config.toml` | `.agents/skills`; an already managed personal `.codex/skills` is retained |
| Claude Code | `.mcp.json` | `~/.claude.json` | `.claude/skills` |
| Cursor | `.cursor/mcp.json` | `~/.cursor/mcp.json` | `.cursor/skills` |
| VS Code / Copilot | `.mcp.json` | `~/.copilot/mcp-config.json` | project `.github/skills`, personal `~/.copilot/skills` |
| VS Code Local (legacy) | `.vscode/mcp.json` | `%APPDATA%/Code/User/mcp.json` | project `.github/skills`, personal `~/.copilot/skills` |
| Gemini CLI | `.gemini/settings.json` | `~/.gemini/settings.json` | `.gemini/skills` |
| Claude Desktop | not supported | `%APPDATA%/Claude/claude_desktop_config.json` | no local SKILL.md installation in this profile |

Codex uses TOML, VS Code Local uses a `servers` object, and the other JSON profiles
use `mcpServers`. Claude Code and native Copilot share the project `.mcp.json`
entry. JSONC comments and trailing commas in the VS Code Local profile survive
edits. Project scope skips a user-only profile rather than silently writing a
personal configuration. These are local profiles, not remote/cloud deployment.
Non-default client profile directories and organisation policies require manual
review. No client trust, approval or tool-filter policy is bypassed.

Use **Update managed connections** to preview a switch to the selected Core.
Issued legacy Codex receipts inside the installation are discoverable too. Only
an unchanged owned block/entry can be replaced; edited or unowned entries are
preserved and reported. Updating connections keeps their permissions and disabled
state, and does not overwrite modified personal skills. **Remove selected
connection** removes that owned MCP entry only, retaining unrelated settings,
personal skills and a private removal receipt.

Manager receipts, backups and SDK job roots live in the user's local application
data under `CyCodeCore/manager`, separated by installation. Backups can contain
private client settings. They are not part of the source or release package.

## CyInstaller updates {#updates}

See [CyInstaller installation and migration](CyInstaller.md#updates).
The historical generation updater is retired in the current source.

## Verification and limits {#validation}

The CyUI desktop host currently targets Windows/Direct3D 11 and uses CyUI keyboard
navigation, theme roles and DPI-scaled dimensions. Current Windows production
compilation and process-free SDK/file tests are
separate from acceptance in each agent application. Claude/Cursor/Copilot/Gemini
live connections and Linux/macOS management windows are not claimed as tested.
Visual/runtime acceptance of the new UI is pending. Core's earlier native
runtime/desktop validation retains its original provenance.

## Client references {#references}

Profile formats are based on the publishers' documentation:
[Codex skills](https://learn.chatgpt.com/docs/build-skills),
[Claude MCP](https://code.claude.com/docs/en/mcp) and
[skills](https://code.claude.com/docs/en/skills),
[Cursor MCP](https://cursor.com/docs/mcp) and
[skills](https://cursor.com/help/customization/skills),
[VS Code MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
and [skills](https://code.visualstudio.com/docs/agent-customization/agent-skills),
[Gemini MCP](https://geminicli.com/docs/tools/mcp-server/) and
[skills](https://geminicli.com/docs/cli/skills/).
