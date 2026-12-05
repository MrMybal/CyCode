<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="https://github.com/MrMybal/CyCode/tree/main">Native Core source</a><br>
      <a href="https://mrmybal.github.io/CyCode/Documentation.html#/en/overview">Documentation · HTML manual</a><br>
      <a href="https://github.com/MrMybal/CyCode">GitHub</a><br><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <img src="icons/CyCode.png" alt="CyCode Core" width="128">
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Project license</sub><br><a href="LICENSE"><strong>MIT</strong></a></p>
      <p><sub>Published Core package</sub><br><a href="https://github.com/MrMybal/CyCode/releases/tag/v0.1.10"><strong>0.1.10</strong></a><br><strong>DEVELOPMENT PREVIEW</strong></p>
      <p><a href="https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-setup.exe"><strong>Install CyCodeCore</strong></a><br><sub>Windows x64</sub><br><a href="https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-portable.zip">Portable ZIP</a></p>
    </td>
  </tr>
</table>

<h1 align="center">CyCode Core</h1>

A native C++20 code engine for **AI agents, developer tools and editors**. Use
the same document, project and language services through a C++ library, a
persistent command-line service or the native CyMCPSDK registry/CLI/MCP bridge.

> **DEVELOPMENT PREVIEW · Core package 0.1.10**
>
> The published Windows Setup and portable ZIP are for the standalone Core.
> Version 0.1.10 includes CyMCPSDK 0.8.0, Free local MCP access and four selectable access profiles, the 257-operation catalogue and shared native transactions.
> Read the [release notes and limitations](https://github.com/MrMybal/CyCode/releases/tag/v0.1.10).




**CyInstaller 0.1.0** manages installation, updates and rollback in **GitHub mode**: configured repository, HTTPS and SHA-256, without a publisher signing key or Windows Authenticode. [Migration guide](https://mrmybal.github.io/CyCode/Documentation.html#/en/cyinstaller).

New installations propose a folder named **CyCodeCore**, with a custom location
available in Setup. The **0.1.10** packages include the updated, locally validated native Core;
existing installations keep their directory, settings and trust. An occupied
legacy destination needs a backed-up, verified uninstall/migration before Setup;
the installer never bypasses it with a different suffix.

Downloads: [Windows Setup](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-setup.exe) · [Windows portable](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-portable.zip) · [Ubuntu 24.04 x64 .run](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-linux-x64-setup.run) · [Linux .deb](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-linux-x64.deb) · [Linux portable](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-linux-x64-portable.zip).

Portables include their own updater and retain settings in their folder after moving. The graphical Manager remains Windows-only; Linux supplies the native Core/MCP and lifecycle launcher. Older Ed25519/root installations require a separate manual migration, never an automatic trust downgrade.

## One Core, separate applications

| Project | Role |
| --- | --- |
| **CyCode Core · this repository** | Native documents, project services, compiler-backed analysis, guarded changes and headless automation. |
| [CyCodeIDE](https://github.com/MrMybal/CyCodeIDE) | Desktop IDE: windows, panels, commands and the graphical editing workflow. |
| [CyCodeReader](https://github.com/MrMybal/CyCodeReader) | Standalone text/code editor using the lightweight native text profile. |

**Current sources:** `main` contains the standalone native Core. Desktop UI
development belongs to CyCodeIDE, and the standalone text editor belongs to
CyCodeReader. The old CyCode 0.2.x downloads belong to the earlier desktop application.
The source snapshot adds shared `CyCode::PagedText`, guarded line/UTF-16 reads,
exclusive Save as and explicit paged crash recovery. Its canonical catalogue has
257 public operations. See [large text and projects](https://mrmybal.github.io/CyCode/Documentation.html#/en/large-projects),
[persistent analysis](https://mrmybal.github.io/CyCode/Documentation.html#/en/analysis-progress) and
[native integration](app/Docs/CoreExtraction.md). The 0.1.10 Windows package is built from these maintained native sources.
Installing and reloading a client are separate from updating a source checkout.

The Core runs without CyUI, SDL, ImGui, OpenGL or an IDE window. Applications
choose the services they need; the standalone text profile does not start
project or language workers.

## What you can do

- **Investigate code:** search workspace files and text, then query definitions,
  references, symbols and diagnostics through a configured language server.
- **Work with real projects:** use CMake, MSBuild/Visual Studio solutions and
  Unreal adapters with the project's actual toolchain and compiler context.
- **Review changes before applying them:** prepare revision-guarded edits,
  preview multi-file transactions, Apply/Undo and save explicitly. Recovery and
  disk-conflict checks preserve ownership of live documents.
- **Automate development services:** expose native build, DAP debugging,
  revision-control and plugin services to an application or an authorised agent.
  Capabilities depend on the installed tools and selected provider.
- **Embed selected components:** use `CyCode::Core` for project services,
  `CyCode::TextSession` / `TextBridge` for standalone text, or individual native
  foundations such as `Files`, `Snippets`, `PagedText`, `Process`, `Transport` and `Protocol`.

Compilers, clangd/other language servers, debugger adapters and revision-control
clients remain external prerequisites. Native plugins execute trusted code.
Semantic coverage depends on real compiler commands and generated headers;
exhaustive Unreal coverage and Rider/CLion feature parity are not established.
Large-project work is documented separately; the full Unreal campaign is incomplete.

---

## Installation

1. [Download CyCodeCore Setup for Windows x64](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-setup.exe) and install it for the
   current user. No administrator account or system Python is required.
2. Open **CyCodeCore Manager** to install the skill and configure supported agent clients,
   or review/install updates. Setup uses CyInstaller; save work and close clients normally before replacement.
   Checking at Windows sign-in is a separate, initially unchecked option.
3. For a portable installation, [extract the complete ZIP](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-portable.zip).
   Keep its runtime, `app/`, tools, notices and documentation beside the engine.

The complete package includes the native CLI, app-local MSVC runtime, isolated
native CyMCPSDK, CPython standard library for Manager, ripgrep, the `cycode-core` agent skill and the offline
English/French CyDoc reader. Packages use GitHub HTTPS/SHA-256 verification without Authenticode. The distribution
targets Windows x64 and Ubuntu 24.04 x64. macOS and other Linux distributions need separate validation. See the [installation and update guide](https://mrmybal.github.io/CyCode/Documentation.html#/en/core-installation/distribution).

### Connect an AI agent

Open **CyCodeCore Manager > Agents and skills**. Select Codex, Claude Code,
Cursor, VS Code/Copilot, Gemini CLI or the Claude Desktop MCP profile. Choose
personal/project scope, skill and/or MCP, then preview and apply the file changes.
An MCP connection binds an existing project. The default is **Free**:
local HTTP clients connect by address alone and can call every exposed operation.
Local controlled, Token only and Protected remain selectable. Reload the client after configuration.

### What an AI can access

The default MCP connection exposes **six gateway tools, including embedded Code Mode**, which reach all
**257 canonical operations**: indexed search, symbols, live documents, diagnostics,
guarded changes, builds, tests, debugging, version control and native extensions.
Use `cy_tools_search`, load one schema with `cy_tools_describe`, then invoke the
operation with `cy_tools_call`. Large results use private, chunked resources.

The host selects the project and access profile. Free permits registered operations;
controlled profiles retain separate edit/process/VCS/plugin/settings rights. Argument,
revision and file validation always apply. External language
servers and build/debug tools must be installed for their corresponding services.
Core has no embedded chat. [Native CLI/MCP guide](https://mrmybal.github.io/CyCode/Documentation.html#/en/native-automation).

The [manager guide](https://mrmybal.github.io/CyCode/Documentation.html#/en/core-manager) describes supported profiles, owned
configuration migration and versioned updates. The [agent guide](https://mrmybal.github.io/CyCode/Documentation.html#/en/core-agents)
documents manual stdio setup, permissions, jobs and the IDE's shared live service.
The legacy `install_core_agents.py` command remains available from a selected
payload directory for scripted Codex registration.

## Documentation

The manual uses **CyDoc 0.2.0** with complete English and French editions.

- [Overview](https://mrmybal.github.io/CyCode/Documentation.html#/en/overview) · [First indexed search](https://mrmybal.github.io/CyCode/Documentation.html#/en/quickstart/first-work).
- [Install and update](https://mrmybal.github.io/CyCode/Documentation.html#/en/core-installation/distribution) · [Connect a client](https://mrmybal.github.io/CyCode/Documentation.html#/en/core-agents/connect).
- [Troubleshooting](https://mrmybal.github.io/CyCode/Documentation.html#/en/troubleshooting/start) · [Public operation reference](https://mrmybal.github.io/CyCode/Documentation.html#/en/api-links/contract).

The offline package opens `app/Documentation/Documentation.html` directly with
its complete `DocData/`. No server or Internet is required. Reader controls,
component diagrams and the Core/host application distinction are explained there.
Assistant guidance is separate in `Documentation/DocAI.md`; it is not a human
navigation/search page. To regenerate locally: `python -B app/scripts/build_documentation.py`.
This source update does not deploy the public reader or replace published binaries.

## Source, build and integration

Current sources integrate **CyMCPSDK 0.8.0** and public local MCP discovery; build with a TLS-enabled libcurl development installation. See [native automation](https://mrmybal.github.io/CyCode/Documentation.html#/en/native-automation).

<details>
<summary>Build the native Core without graphical dependencies</summary>

Requirements: Git, Python 3.11+, CMake 3.24+ and a C++20 compiler. Windows project
builds need the matching Visual Studio/MSBuild tools. Source dependencies are
pinned; backend toolchains have their own requirements.

```sh
git clone --branch main https://github.com/MrMybal/CyCode.git
cd CyCode
python app/scripts/fetch_dependencies.py --core-only
cmake -S . -B runtime/core -DBUILD_TESTING=OFF
cmake --build runtime/core --config Release --target cycode_cli
```

Use the `v0.1.10` tag to reproduce the published preview's source.
Ordinary builds do not run native tests or launch an application. GitHub Actions
is paused. See [native integration](https://github.com/MrMybal/CyCode/blob/main/app/Docs/CoreExtraction.md) for component
selection, embedding and the persistent stdio/loopback service. The source API is
not a stable C++ binary ABI.

</details>

## Documentation

The [English HTML manual](https://mrmybal.github.io/CyCode/Documentation.html#/en/overview)
retains the CyDoc reader, search, images and language switching. The hosted
application manual includes historical desktop material; use the current
[Core installation guide](https://mrmybal.github.io/CyCode/Documentation.html#/en/core-installation/distribution),
[native integration guide](https://github.com/MrMybal/CyCode/blob/main/app/Docs/CoreExtraction.md) and
[method catalogue](https://github.com/MrMybal/CyCode/blob/main/app/MCPMethods.json) for the published engine.
The complete package's reader also opens locally through `file://`, without a server.

---

## License

**CyCode's original source, documentation and examples use [MIT](LICENSE)
(`MIT`).** See [COPYRIGHT](COPYRIGHT). Dependencies retain their own terms.

### Native Core and optional SDK/runtime

| Library · source | License · terms | Use / scope |
| --- | --- | --- |
| [nlohmann/json](https://github.com/nlohmann/json) | [MIT](https://github.com/MrMybal/CyCode/blob/main/app/licenses/nlohmann-json.txt) | Native JSON models and protocols. |
| [TinyXML2](https://github.com/leethomason/tinyxml2) | [zlib](https://github.com/MrMybal/CyCode/blob/main/app/licenses/TinyXML2.txt) | XML project and provider data. |
| [Monocypher](https://monocypher.org/) | [BSD-2-Clause OR CC0-1.0](https://github.com/MrMybal/CyCode/blob/main/app/licenses/Monocypher.txt) | Cryptographic primitives and native plugin-package verification. |
| [PCRE2](https://github.com/PCRE2Project/pcre2) | [BSD-3-Clause WITH PCRE2-exception](https://github.com/MrMybal/CyCode/blob/main/app/licenses/PCRE2.txt) | Regular-expression snippet transforms in the project profile. |
| [utf8proc](https://github.com/JuliaStrings/utf8proc) | [MIT + Unicode data terms](https://github.com/MrMybal/CyCode/blob/main/app/licenses/utf8proc.txt) | Unicode snippet casing. |
| [libvterm](https://www.leonerd.org.uk/code/libvterm/) | [MIT](https://github.com/MrMybal/CyCode/blob/main/app/licenses/libvterm.txt) | Terminal screen model in the project profile. |
| [CyMCPSDK](https://github.com/MrMybal/CyMCPSDK) | [MIT](app/licenses/CyMCPSDK.txt) | Native registry, policies, MCP, resources and HTTP. |

The complete Windows package also retains CPython's PSF/component notices and
ripgrep's [MIT OR Unlicense terms](https://github.com/BurntSushi/ripgrep/blob/15.2.0/COPYING).
Optional language servers and adapters have separate licenses. The bundled
[CyDoc](https://github.com/MrMybal/CyDoc) reader uses MIT; its generation tools and
media notices are indexed in the [third-party notices](https://github.com/MrMybal/CyCode/blob/main/app/THIRD_PARTY_NOTICES.md).

[CyUI](https://github.com/MrMybal/CyUI) retains its [MIT license](app/licenses/CyUI.txt).
Graphical dependencies such as CyUI, Dear ImGui and SDL belong to the desktop
applications and historical source tree; they are not required by the native
Core build. The component table is an index, not a replacement for full notices.

## References

- [Published Core release and checksums](https://github.com/MrMybal/CyCode/releases/tag/v0.1.10) · [All releases](https://github.com/MrMybal/CyCode/releases).
- [Native Core source](https://github.com/MrMybal/CyCode/tree/main) · [Issue tracker](https://github.com/MrMybal/CyCode/issues).
- [CyCodeIDE](https://github.com/MrMybal/CyCodeIDE) · [CyCodeReader](https://github.com/MrMybal/CyCodeReader).
- [English manual](https://mrmybal.github.io/CyCode/Documentation.html#/en/overview) · [Manuel en français](https://mrmybal.github.io/CyCode/Documentation.html#/fr/overview).

<details>
<summary><strong>AI Usage</strong></summary>

- [Start here: Core project instructions](https://github.com/MrMybal/CyCode/blob/main/app/AGENTS.md) — ownership and repository conventions.
- [Agent guide](https://github.com/MrMybal/CyCode/blob/main/app/skills/cycode-core/SKILL.md) — persistent startup, compiler context, MCP jobs and guarded changes.
- [Install and update](https://mrmybal.github.io/CyCode/Documentation.html#/en/core-installation/distribution) — packages, skills and project registration.
- [Integrate the native library](https://github.com/MrMybal/CyCode/blob/main/app/Docs/CoreExtraction.md) — components, source APIs and validation scope.
- [Operation schemas](https://github.com/MrMybal/CyCode/blob/main/app/MCPMethods.json) — discover supported operations and their actual contracts.

</details>

### Current SDK features

Version 0.1.10 enables categorized on-demand tools, native result grep with private pagination, embedded QuickJS-NG Code Mode and the lazy documentation index by default. Free remains the default; other saved access profiles and native transactions are preserved. [Guide and configuration](app/Docs/NativeAutomation.md#sdk080). Use `--no-mcp-code-mode` or `--no-mcp-documentation` to disable either feature; a source build can omit JavaScript with `--no-code-mode`. No chat or Node.js runtime is added to Core. Documentation bodies and the full operation catalogue are not loaded into the agent context at startup.
