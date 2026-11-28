# CyCode documentation toolchain

The user manual is authored here, separately from developer notes in `app/Docs`.
Only the generated `app/Documentation/` tree is distributed. Never package this
workspace, `internal/`, caches, source checkouts or dependency installations.

From the repository root, with Python 3.11+, Node.js 22+, npm and Git:

```text
python app/.CyDocBuild/build.py
python app/.CyDocBuild/verify.py --sources-only
python app/.CyDocBuild/verify.py app/Documentation --ide-root PATH_TO_CYCODEIDE
node app/.CyDocBuild/verify_dom.mjs app/Documentation
```

Open `app/Documentation/Documentation.html` directly with a browser. It needs no
server, CDN, Node or network connection. `DocAI.md` is separate assistant guidance;
`DocData/` contains all reader resources, media and notices. `index.html` preserves
old page links through CyDoc's official legacy-export migration.

`prepare.py` follows the official local-package distribution: clone the exact
commit in `cydoc.lock.json`, `npm ci`, build, `npm pack`, then install that archive
under this workspace with `npm ci` and the committed dependency lock. CyDoc is
not installed from an npm-registry package.
Initial preparation needs repository/npm access; an installed cache works offline.
The lock pins **CyDoc 0.2.0**, commit `9837f815cdaa67e3206f68e15d04f4700f040dbf`.
The local package is built from that exact Git revision; no upstream checkout is edited.
The displayed application version remains the native contract version from
`app/CyTool.json`, independently of the reader/package versions.

`cydoc.config.json` selects the image and gallery modules only. The gallery uses
image children. Static flow diagrams compile to SVG without graph or Three.js.
The official stock reader supplies top search/Ctrl+K, the wider sidebar, nested
navigation, tooltips, six themes and in-window media enlargement. App theme/DPI
preferences are not injected into the system browser.

Paired `manual/en` and `manual/fr` pages use identical page/heading IDs. Increase
English `revision` and French `sourceRevision` together after reviewing the
translation. Titles, descriptions and media explanations must also be translated.
The export rejects incomplete EN/FR. API keys and code examples stay technical.

`api.py` takes public JSON Schemas from `app/CyTool.json` and reviewed French
summaries from `api-fr.json`. `generate_api.mjs` calls the public `cydoc/api-import`
adapter to produce private Markdown inputs. No implementation/source tree is
indexed or distributed. Plugin C ABI examples are checked against
`app/include/cycode/PluginAPI.h`.

`coverage.json` maps every retained `app/Docs` guide to a stable user task or
reference section and its legacy address. The recorded source hashes identify the
reviewed inputs; they are not automatically equated with translation quality.
Developer/build/validation histories remain outside the human manual. New guide
files require an explicit coverage entry. The verifier also reads `src/HelpTopics.h`
and checks all built-in panel destinations and anchors in English and French.
Native Context help and panel buttons use that one catalogue; document windows
route to editing and contributed panels to extension help.
The build checks coverage before preparing Node/CyDoc. After reviewing changed
guides against both manual editions, update only their `sourceSha256` entries;
never refresh all hashes automatically. `--sources-only` runs this same gate
without an export. The full verifier also checks explicit literal
`app_help::open` addresses in the supplied IDE sources, including inspection help.

Both CyDoc `build` and `check` write output. Our wrapper calls `check` in a fresh
private staging application, verifies the result and copies only owned files to
`app/Documentation/` and optional repeated `--output PATH` destinations. Changed
or unknown destination files block replacement. Generated files are not edited.

GUI CMake builds depend on `CyCode_documentation`, which also copies the manual
to `BUILD/Documentation` and beside the executable under `app/Documentation`.
Installation and the Windows packager include that complete folder. Core-only
builds need no documentation toolchain. `CYCODE_BUILD_DOCUMENTATION=OFF` is an
explicit development opt-out; `BUILD_TESTING` stays OFF for ordinary builds.
The scripts under `app/scripts/` retain compatibility entry points only.

GitHub Actions is paused by the owner. Do not launch, enable or add automated
workflows. This task generates a local export only. Publishing the complete reader
or updating shared Pages requires separate authorization; Markdown is not a
replacement for the HTML reader. Preserve the old `index.html` route redirect.

Component checks use Happy DOM from the pinned generator's build dependencies,
disable resource/script loading and make no network requests. They exercise
routes, language/search, hierarchy, six themes, media and reading positions.
They do not establish real-browser layout, file-origin policies, touch/DPI or
native F1 behaviour. Record those checks and platform limits under `internal/`,
never in the human manual.


## CyDoc 0.2.0 content and address contract

The overview/quickstart now describe the headless Core rather than the historical
IDE. Host interface guides retain their addresses under `host-workflows`.
`troubleshooting` is a new symptom → check → remedy path. Introductory pages use
`previous`/`next`; parent/breadcrumbs remain independent. Static diagrams include
text alternatives and in-window enlargement without enabling graph/Three.js.

`route-contract.json` freezes all 341 pre-upgrade page IDs, heading anchors, named
media and 126 aliases. The verifier checks them in both languages, plus paired
parent/previous/next targets. Generated code-line addresses follow CyDoc's code
compiler; authored section/media IDs remain the maintained public contract.
The manifest name is retained to preserve the reader's existing personal-data
namespace. Article titles, descriptions and the component illustration identify
CyCodeCore and explain the distinct host applications.

`assistant.md` is appended only to the generated `DocAI.md`. It is never a public
navigation or search page. Maintenance/audit histories remain in developer notes
and private working records, not the human reader. `coverage.json` still maps all
100 developer source guides to their meaningful public task/reference anchor.

Optional real-browser checks run a dedicated **headless** Chrome/Chromium process
with a fresh profile, local file URLs and network access blocked. They do not use
the desktop or launch Core/Manager/native tests:

```text
node app/.CyDocBuild/verify_browser.mjs --browser <Chrome-or-Chromium-executable>
```

The report/screenshots stay under `.cache/`; do not ship them. Source/DOM checks
remain separate from headless browser evidence, and neither establishes native
F1 handlers, physical touch/DPI or every target platform's browser policy.
