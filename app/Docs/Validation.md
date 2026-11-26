# Validation — 2026-11-08

## 2026-11-26 — CyMCPSDK 0.7.5 and local discovery

Windows x64 production Core/CLI compiles from local CyMCPSDK sources at
`35d2d4fd85982d3d0ba278594e85fa37f325b4f2`, with static libcurl 8.23.0/Schannel
and BUILD_TESTING=OFF. The existing native Engine and 257 canonical operations
remain the owners of document state, validation and transactions.

The profile runner passes 14 checks, including public five-field announcements,
invalid Host/Origin refusal, official `probe_local_mcp` for all four profiles,
Free URL-only edits/saves, protected token/role enforcement, saved-profile restart
and no index activation during discovery. The native CLI/stdio runner passes 17
checks and HTTP/legacy compatibility passes five. A real 1,088-byte public HTTPS
download verifies libcurl TLS, size/SHA-256 and cache reuse. Data/configuration and
build-reporting suites pass 58 cases. No native fixture executable is compiled.

The available CyMCPHub 0.3.3 production CLI was run with isolated settings and
normal port discovery: it identifies Free CyCodeCore as verified (server 0.7.5),
but does not show its protected endpoint. The new SDK probe identifies that same
protected server through the public advertisement without a token; this older
Hub client needs its own discovery update. Hub GUI, actual provider conversations,
Linux/macOS, installation and distribution are outside this local validation.
Core has no embedded chat/provider UI and adds no port scanner.

## 2026-11-20 — local MCP access profiles

Windows x64 production Core/CLI and CyUI Manager compile against local CyMCPSDK
`e562c731a146d599e3404718ea8414bb5b96b66d` (0.7.2), with native tests disabled.
The explicit `verify_local_access.py` runner passes nine checks on the real
Engine: URL-only official MCP read/replace/save, schema/revision/workspace guards,
CLI address-only access, native CLI compatibility, Protected token/role checks,
saved-profile restart, Local controlled, Token only and unset-profile migration.

The existing native automation runner passes 17 checks; the HTTP/attach/legacy
compatibility runner passes five. They cover canonical and legacy tools, durable
jobs, ownership, chunks/spooling, cancellation, shared live buffers, Python
forwarding and old-data conversion. The Manager/installer/backend/dependency
data suites pass 49 cases. The bilingual CyDoc export and DOM component checks
pass. No fixture executable is compiled or graphical application opened.
Core has no chat UI: actual provider conversations and third-party chat windows
are outside this validation; their shared MCP transport and generated connection
files are covered. Linux/macOS execution and running Setup are outside this validation.

Run explicitly with the new production binary and a fresh fixture directory:

```text
python app/scripts/verify_local_access.py --executable <cycode_cli> --fixture <new-private-directory>
```

## 2026-11-19 — native CyMCPSDK migration

See [the source integration](NativeAutomation.md) and the metadata-only
[acceptance report](Benchmarks/cymcp-migration-20261119.json). Windows x64 Release
Core/CLI and CyUI Manager compile with tests disabled. Real CLI, stdio MCP and
Streamable HTTP MCP cover indexed search, live UTF-8 buffers, read/edit refusal,
revision guards, paged Apply/Undo/Redo, complete private chunk/spool recovery,
expired handles, native CMake cancellation, durable job/credential restart and
old SQLite interrupted-job conversion without replay. Native event metadata
updates its SDK resource before the configured 60s TTL. The old Python command
forwards to that same running instance. Downloaded clangd bytes pass the pinned
size/hash, resumed range transfer and cache check; clangd is not executed.

Twenty-nine process-free data cases pass; the bilingual local export and DOM
routing/search/themes/media/Escape/accessibility checks pass. No native fixture
executable is compiled, no GUI application opened, no Actions started and no
installed user configuration changed. Linux/macOS execution, graphical Manager acceptance and new agent-token/Unreal
comparisons are outside this validation. Historical evidence below is retained.


## 2026-11-12 — compact MCP, private clangd and CyUI Manager

Windows x64 Release production builds of Core/CLI and the separate CyUI Manager
succeed with BUILD_TESTING=OFF. Manager selects only CyUI Core, at the pinned
revision in apps/CyCodeManager/cyui-source.lock.json. No project UI or native test
executable is launched for this change; Linux/macOS and visual/keyboard/DPI
acceptance of the new host remain pending. No Actions workflow is run or enabled.

Process-free Python/SDK cases cover the actual official MCP catalogue projection,
canonical schema/permission/job-owner enforcement, reviewed-plan conflicts and
expiry, client ownership/refresh, archive path guards, preferences and update
orchestration. The official adapter advertises 38 versus 273 tools, serialized
as 108,132 versus 1,570,677 bytes (93.1% less). This is discovery payload evidence,
not a new model-token, task-latency or semantic-quality benchmark.

The official clangd 23.1.0 Windows archive passes pinned size/SHA-256 verification.
A private runtime-only integration extracts and verifies all 354 files
(101,011,414 bytes), retains resource headers/license, reuses the installation and
refuses a modified resource while preserving the current selection. It changes
no PATH, registry, installed Core or project. No clangd/Core binary is executed.
Read-only antivirus observations report no new detection during these production
build/data steps; that is not a security certification. No other chat's IDE
interface work is part of this change.

## 2026-11-11 — embedded service lifecycle access

`Bridge::serviceStatus() const` now exposes the existing project service's
status, retaining its actual context, uptime and lifecycle. The standalone text
`SessionBridge` exposes the same accessor and shares it with its native endpoint.
Neither accessor creates a service, worker or network connection. The 249-operation
SDK catalogue and native wire formats are unchanged.

A clean Windows x64 Release build of `Core;TextBridge` succeeds with native tests,
CLI, providers and update executables disabled. Source checks pass for 105 Python
and 53 JSON files, and 41 process-free contract cases pass. No project application,
native test program or desktop GUI was launched. This validates compilation and
source/data contracts, not live endpoint equivalence or new Linux/macOS execution.
See [embedded C++ status](CoreExtraction.md#embedded-c-service-status).

## 2026-11-11 — local 0.1.2 candidate

[Delivery evidence](Benchmarks/core-delivery-20261111.json) binds each production
binary to its actual scope. The final Core passes 96 MiB paged operations,
line/UTF-16 navigation, explicit process-crash checkpoint recovery and real DAP
conditional/instruction/19-thread/memory/disassembly/attach/detach checks.
CodeLLDB reports the MSVC cpp_throw binding unverified; the explicit MSVC throw
function-breakpoint recipe passes and remains a separate opt-in workflow.
Earlier compiler checks pass both real Debug/Release template contexts and eight
actual clangd transformations, retaining their own binary provenance.

The genuine UE inventory has reached 354 visited units out of 37,557.
Unbounded-duration traversal and explicit-stop checkpoint retention are checked;
the full engine is still not traversed or semantically certified. The new shared
PagedText library also builds independently without Engine/LSP/GUI. Source/data,
local documentation, package/installation and graphical acceptance are distinct
checks. No push, GitHub workflow or new platform claim follows this candidate.


## Progressive capacity evidence

The [recorded Windows evidence](Benchmarks/core-capacity-20261111.json) passes
96 MiB native paged UTF-8 read/edit/search/Apply/Save/Undo, clean paged 5 MiB C++
inspection, a real-command 70 MiB database, 35 MiB aggregate seeded unknown cache
metadata and a real nine-file/20 MiB compiler transaction. Read-only, external
conflict, stale plan, invalid numeric offsets, tampered pages and nested manifests
are refused. Earlier real regressions and continued Unreal traversal retain
separate binary hashes; the actual UE inventory now has 180 visited units,
176 historical/unknown plus four fresh clean observations in the last run.
37,377 remain unvisited; no whole-engine completeness is inferred. The new source
profile, backend guards and remaining UI/LSP/recovery limits are documented in
[Large projects](LargeProjects.md). Production checks used Kaspersky actively,
with no new observed detection, no generated native test executable or GUI.

The progressive-capacity stage adds [paged native text and storage](LargeProjects.md):
streamed compiler databases, incremental checkpoint pages and disk-backed native
transactions. Paged documents now add sparse line/UTF-16 reads, exclusive Save as
and explicit durable checkpoint preview/restoration through Apply/Undo. The public
SDK catalogue has 249 operations. Graphical/LSP adapters and automatic per-keystroke
recovery remain separate; ordinary GUI/LSP buffers retain their compatibility policy.
No hardware-unlimited or exhaustive Unreal claim follows.


## 2026-11-11 — measured traversal, navigation and transformations

The [scale evidence](Benchmarks/core-scale-20261111.json) distinguishes every
production binary. The real Unreal campaign traversed 104 then 64 additional
units across restart, while keeping the older observations historical/unknown.
37,389 units remain unvisited. The navigation-cache regression is reproduced
before the fix and checked after it (3/16 versus 16/16 concurrent cache hits).
Real edits still invalidate. The final deduced-type action identifier is corrected
from the unsupported ExpandAutoType to clangd's ExpandDeducedType; eight actual
compiler transformations pass preview/Apply/Undo, including two-file changes.
InlineVariable and hidden SwapIfBranches were not offered by clangd 18.1.8.
These Windows source-preserving checks pass with Kaspersky active and no new
observed detection. No GUI, GitHub Actions, installation or publication is implied.

## 2026-11-11 — persistent analysis and actual inspection bounds

The production Core passes real SDK/MSBuild/clangd checks on 162 source units:
normal restart, real cancellation with persisted progress, historical-proof
invalidation, live document edits, metadata pagination, single-writer leases,
malformed paths and same-size/same-time compiler-database changes. All original
source bytes are retained. Real clang-tidy identifies null dereference, stack
escape and use after delete; bounded results remain explicitly truncated and
missing/empty compiler commands are refused. Detailed source-preserving Unreal
campaign evidence is recorded separately. See [persistent progress](AnalysisProgress.md).
These are Windows production checks; no native CTest program, IDE GUI, new
installation or GitHub workflow is launched by this stage.


## 2026-11-11 — shared atomic I/O and C++ quality

The shared atomic publication owner and MSBuild helpers compile in production.
Real official SDK/MCP checks pass compiler navigation, three-file rename,
variable/function/macro preview/Apply/Undo, live-header invalidation, Debug/Release
context, an actual Clang Static Analyzer uninitialised-value finding, revision,
read-only and disk-conflict guards, and repeated saves. CodeLLDB passes a production
target stop/stack/memory/disassembly, stale-stop refusal, continue and owned shutdown.
Actual JetBrains InspectCode 2025.1.5 comparisons retain differing check-suite and
process-lifecycle limits. See [Core quality](CoreQuality.md) for reproducible runners
and precise limits. No native CTest fixture executable or IDE GUI was launched.
These are Windows runs with Kaspersky active, not exhaustive platform/Unreal parity.


## 2026-11-10 - corrected standalone Core production acceptance

The owner resumed the corrected delivery and removed the obsolete blanket native
hold. The production target builds with BUILD_TESTING=OFF and private recovery
reproductions disabled. The official CyToolsCore 0.10.1 / MCP bridge completed
search, document reads, actual MSBuild evaluation and clangd definition/references
on CyCodeIDE (62 compilation commands). A separate owned workspace completed twelve
edit/checkpoint/save cycles, refused a stale revision without changing the buffer,
and preserved the last saved text when closing with unsaved changes.

The Core and its children drained normally. Kaspersky remained active and no new
event was observed during the runs and their documented post-exit observation.
This is scoped Windows evidence; complete GUI/Unreal and further Linux/macOS
acceptance are not inferred. Installer/portable acceptance is recorded separately
when that delivery step completes.

## 2026-11-10 — private GSI collected and checked; Core hold preserved

Following explicit owner approval of administrator/UAC collection and documented
network diagnostics, the official Authenticode-valid Kaspersky GSI 6.2.2.110
collector exited 0 and produced a local report. Its SHA-256, bounded ZIP structure
and all entry CRCs pass; private names and contents were not exposed or extracted.
The ZIP is ignored by Git and remains outside the minimised, unsent review draft.
No Core rebuild/run, protection/installation change, restore, publication or upload.
Original 154 dirty-file and 254 native-source hashes are intact. GSI does not
establish a false positive or fix the Core detection; KSN/KPSN connectivity and
any vendor-requested detailed trace remain unestablished. See
[Windows security](WindowsSecurity.md) and
[the diagnostic result](Benchmarks/gsi-local-report-20261110.json).

## 2026-11-10 — isolated controls pass; complete sequence reproduces AV

The owner's resumed campaign is finished: one normal production build, four native
cases, all with the same original-path executable. Write-only, index-only and
remove-only controls pass with exit 0, intended file effects, intact source/base
and no observed AV event through their bounded observation windows. The fourth,
complete existing files-only positive control reproduces matching behavioural
avp 22418621/22418622, exit 5, actual PID 45656 confirmed by the official report.
The first event is 155.2395 ms after successful old-text removal and 1021.8505 ms
before requested shutdown. All 12 / 14 / 2 / 64 trace records are complete, with
no failed/open spans. Kaspersky later deletes the executable; postflight has no
Core process. The three isolated caches were host-preseeded; the full control
includes its own initial publication history. The sequence/context is sufficient
in this sample, while a single offending API/vendor rule remains unestablished.

No production antivirus fix or false-positive verdict is claimed. The finite
scope is consumed and no fifth case or post-alert rebuild was run. Original
154 dirty-file and 254 native-source hashes remain intact. No native test
executable, protection change, restore/relocation, installation, upload, publication
or Actions operation occurred. The unsent vendor-review draft contains selected
findings only. At the close of this native campaign the required GSI was still
missing; its subsequent local collection is recorded above. No report has been
submitted to the vendor. See [Windows security](WindowsSecurity.md) and
[the measured result](Benchmarks/recovery-operations-20261110.json).

## 2026-11-10 — isolated-operation sources checked; native campaign not started

Four bounded private diagnostics now isolate text publication, index replacement,
obsolete-text removal and the combined sequence using exact host-preseeded synthetic
fixtures. MSVC /Zs passes for RecoveryDiagnostic.cpp and cli.cpp; six in-memory
postcondition tests pass, including an index hash match to captured native evidence.
No object or executable was produced and no Core process was started. All 154
original local-file hashes are preserved; production storage and SDK/MCP are unchanged.
The earlier two-case native approval is exhausted. The new campaign remains gated
on explicit owner resumption under AGENTS.md. No AV fix, false-positive verdict or
broader native/platform acceptance is claimed. See [Windows security](WindowsSecurity.md)
and [the prepared comparison](Benchmarks/recovery-operation-preparation-20261110.json).

## Minimal recovery diagnostics completed — alert reproduced in both paths

The owner's explicit two-case approval was used for two production relinks and
exactly two native diagnostic cases. RecoveryStore-only reproduced the behavioural
alert without Engine, workers, CoreService, SDK or MCP. Files-only reproduced it
without a RecoveryStore instance or lease, using the production atomic writer,
owned text/base/index files and normal obsolete-text removal. Both first observed
their initial checkpoint alive for 20 seconds without a new event. Both exited 5
after matching alerts, 86.9839 ms / 52.2373 ms after old-text removal and before
requested shutdown. Official vendor reports bind the actual PIDs. Traces and
filesystem snapshots agree: 70 / 64 complete records, no failed/open spans, current
text/base retained and source baseline unchanged. Kaspersky deleted both samples;
postflight found no remaining Core process or executable.

The source manifest and compiler flags are identical across both rebuilds, but
executable hashes differ after deletion/relinking; this is not a same-sample A/B
test. Production builds and minimal C++ syntax checks passed. The 20 trace,
10 correlation and 4 boundary-snapshot data tests pass. Original 154 local files
and all 254 native source hashes remain intact. No native test binaries, protection
changes, restoration, relocation, upload, installation, publication or Actions.
The approved campaign is exhausted; no third build/case was launched.

The earlier approved 15-second boundary test also completed: committed index and
unchanged old payloads survived the full measured pause, then old-text cleanup
was followed by a matching alert. The conditional unpaused case did not start.
Its earlier pending-approval note is historical and superseded by these results.
No antivirus fix or vendor false-positive verdict is established. Full CLI/MCP,
Unreal and other-platform runtime acceptance remain pending. See
[Windows security](WindowsSecurity.md),
[the boundary measurement](Benchmarks/recovery-cleanup-boundary-20261109.json) and
[the minimal campaign](Benchmarks/recovery-minimal-20261109.json).

## Ordinary Windows deletion trial — new AV detection, source experiment reverted

The owner authorised one normal production rebuild and the prepared two-case
comparison with DeleteFileW/RemoveDirectoryW cleanup. Build passed at unchanged
compiler options. The no-removal control passed with exit 0, 184 complete trace
records and the 20-second live/post-exit windows. Normal refresh then reproduced
matching avp 22418312/22418313: exit 5, 126 complete records, successful index
replacement and old-text removal, unchanged original base, no shutdown span.
The first event preceded requested shutdown by 299.5167 ms. The observation
stopped, the executable disappeared, and postflight found no Core process.

This is a failed AV candidate, not an accepted fix. The two experimental source
edits were reverted to their exact pre-trial snapshots while earlier diagnostics
and all 154 original dirty-file baselines remain preserved. Candidate /Zs checks
and the 18 trace + 10 correlation + 8 postcondition data tests passed. Expanded
candidate recovery assertions were syntax checked only and are archived with the
trial, not counted as executed native tests. The original guarded transaction and
cleanup remain in place. No protection, binary restoration, installation,
publication or Actions change occurred; no retry followed the new alert.
Full MCP, save/restore/discard and Linux/macOS runtime acceptance remain pending.
See [Windows security](WindowsSecurity.md) and
[the measured outcome](Benchmarks/recovery-cleanup-source-fix-20261109.json).

## Two-case recovery comparison — control passes, refresh reproduces AV

The owner's explicit approval resumed one normal Windows production rebuild and
the prepared comparisons using the new lifecycle trace. The same exact binary
passed index replacement while retaining all old payloads: exit 0, normal native
shutdown spans, 20 seconds observed alive after the operation and 20 after exit,
with no new AV event. Ordinary refresh then reproduced the detection after its
own clean 20-second initial checkpoint observation: successful index replacement
and old-text removal, native exit 5, avp 22418304/22418305 matching that sample.

The first event preceded the host shutdown request by 774.2203 ms. The earlier
harness postcondition defect did not recur. Both snapshots and the 184/124-record
native traces agree with the intended retention/removal distinction; no trace
is truncated or has an open/failed span. The campaign stopped at the new event,
and later postflight found no Core process or executable. The original 154 local
baselines and 252 native-source manifest entries are unchanged.

This strengthens the old-text-removal candidate but does not identify the exact
API/vendor rule or certify a false positive. One ordered comparison cannot remove
timing/content/reputation effects. Actual runtime validation of the new lifecycle
markers is now recorded for the passing control; broader Core/platform/AV
acceptance remains unestablished. No protection, sample-copy, installation,
publication or Actions change occurred. See [Windows security](WindowsSecurity.md)
and [the comparison record](Benchmarks/recovery-operation-isolation-20261109.json).

## Continued AV research — source/data only

The new explicit-evidence correlator reanalysed the retained last incident without
starting Core. It preserves Windows event fractions, rejects unrelated sample
hashes and ambiguous fields, and keeps timestamp order separate from causality.
Source review found no autonomous index-write loop in the tested path; the retained
dirty checkpoint state should skip empty-session cleanup during normal shutdown.
Native service/Engine/recovery-scan/store lifecycle spans were added to fill the
older trace's shutdown-observation gap, without changing persistence decisions.

All 28 data tests pass (18 trace-reader and 10 correlation), and the five touched
C++ translation units pass MSVC /Zs without an object or binary. Correlation of
actual retained evidence succeeds. Existing WER/Sysmon/vendor trace availability
was checked read-only; the report DB denied ordinary reads. No capture, protection
change, quarantine access, new Core build or native run occurred. The 154 original
workspace baselines remain intact. Actual new-marker/runtime and other-platform
acceptance remain unexecuted; the AV cause and a changed verdict are not established.
See [Windows security](WindowsSecurity.md) and
[the research record](Benchmarks/recovery-antivirus-research-20261109.json).

## Corrected production Core retest — new detection, interrupted acceptance

On the owner's explicit `retest`, the corrected Windows production CLI linked
successfully. No new native test executable or compiler-option change was used.
The first recovery-refresh case completed five native operations and recorded
74 complete diagnostic records: successful index replacement and old-text removal,
with the original base retained and no documents.save, MCP Runtime or project
compiler. The native process nevertheless exited 5 and Kaspersky deleted the output;
avp records 22418291/22418292 match its exact SHA-256.

A harness postcondition incorrectly expected the document pathname to be absent,
although documents.create creates an empty file. It requested immediate EOF after
the second flush, before the AV event publication. The test's observation window
was therefore shortened; the original evidence is retained, the data-only driver
assertions are corrected and **no retry follows** the detection. This is not a
passing native case or a proof of the precise offending Windows API.

The remaining inactive-discard and checkpoint/save cases were not started.
The 154 original local-change baselines remain byte-identical, no Core process
remains, and the native hold is active again. No installation, publication,
protection change or Actions run occurred. The atomic-save fixes are not a
validated antivirus remedy. See [Windows security](WindowsSecurity.md) and
[the sanitized retest](Benchmarks/recovery-antivirus-retest-20261109.json).

## Recovery retirement instrumentation and atomic-save fixes — 2026-11-09

Source review after the command-order experiment found two real shared-file-I/O
defects: cleanup retained a consumed temporary name after successful replacement,
and could delete the remaining replacement after Windows partial failure 1176/1177.
The guard now distinguishes those ownership outcomes; close failures are checked.
No recovery operation is disabled and no antivirus verdict change is established.

An explicitly enabled CLI diagnostic trace separates the atomic writer, recovery
index commit and individual text/base removals. It is OFF by default, stderr-only,
bounded to 64 KiB and restricted to fixed labels/numeric metadata. A process-free
reader analyses completed logs without starting Core or copying unrelated stderr.
See [Windows security](WindowsSecurity.md#optional-bounded-native-trace) for usage
and the next diagnostic cases using the existing recovery operations.

Sixteen Python data tests pass for the trace reader, including interrupted/nested
and interleaved spans, truncation, mismatches, rejected private/duplicate fields,
input bounds and agreement with the native label catalogue. Windows MSVC `/Zs`
checks the six modified/new C++ translation units without producing a binary.
Source/data checks and whitespace verification pass. The original 154 local-change
baselines are preserved. At that source-only stage native runtime/link and
Linux/macOS acceptance were unexecuted; the later explicit retest and new
detection are recorded above.

## Native command-order isolation — four controls and one new detection

The owner authorised one unchanged-source production rebuild plus six independent
scenarios. On the same rebuilt sample, startup/idle, immediate save before tools,
actual compiler analysis without document save, and explicit recovery checkpoint
without save all exited 0 with no avp event through 20 seconds after exit.

Checkpoint followed by save reproduced the detection (avp 22418285/22418286,
native exit 5), about 24.7 ms after the save response. The checkpoint existed
before save; its index/payload retirement had completed by response. That case
used no MCP, CyToolsCore Runtime, MSBuild or compiler. The sixth scenario was not
started. This is not complete acceptance or an identified vendor rule. No source
fix or changed antivirus verdict is claimed. See [Windows security](WindowsSecurity.md)
and [the command-order record](Benchmarks/command-order-antivirus-20261109.json).
The binary was subsequently absent; native retries remain suspended.

## Direct native CLI/MCP comparison — interrupted on the first case

The owner's explicitly authorised diagnostic used the same existing production
sample and an owned synthetic C++ workspace, with Kaspersky active. The direct
native `--stdio` case completed fourteen operations, including actual MSBuild,
two clean clangd observations, definition/references and explicit document save.
No MCP server or CyToolsCore Runtime was running for this case.

New avp records 22418283/22418284 match the exact sample. The first was recorded
26.6 ms after the save response and 440.7 ms before the harness requested shutdown.
The native exit was 5 and the binary was subsequently removed. All remaining
cases stopped; socket/MCP comparison and overall acceptance are **not passing**.
MCP is therefore not required to reproduce this incident. The precise cause and
vendor rule remain unknown, and the earlier shutdown-only explanation is weakened.
The 154 original local-change baselines remained byte-identical. See
[Windows security](WindowsSecurity.md) and
[the sanitized record](Benchmarks/cli-antivirus-comparison-20261109.json).
No new native run, protection change, sample restoration or Actions run follows
this new detection.

## Standalone installed Core/MCP — second antivirus interruption

The owner lifted the earlier hold for this delivery. Production builds pass,
and the installed isolated CPython 3.13.17 / CyToolsCore 0.10.1 / MCP 1.30.0
exposes all 237 operations plus 21 controls. Actual CyCodeIDE search, MSBuild
evaluation (62 C++ units), definition/four references and two clean version-bound
diagnostic observations passed. The Core created and explicitly saved the IDE
agent guide through actual MCP operations. Two defects found in this acceptance
were corrected: missing typed hierarchy capability fields, and omitted evaluated
MSVC exception handling in the derived compiler database. Older analysis caches
are invalidated. Ten data-only installer tests and six analysis contract tests pass.

Kaspersky then deleted the installed CLI at 19:20 Europe/Paris. Its MD5 matches
the recorded build. The full installed acceptance failed at host cleanup and is
not marked passing. MCP was disabled, no Core process remains, and no native
retry followed. Only source/skill preparation and an agents-only draft may be
delivered now; executable publication and final Setup acceptance remain blocked.
See Benchmarks/core-agents-windows-20261109.json and WindowsSecurity.md.


## Standalone agent installation preparation — 2026-11-09

The standalone installer source, isolated MCP payload packaging, project-scoped
Codex registration and cycode-core skill are present. Nine process-free data
tests pass, including settings/skill preservation, CRLF handling, permissions,
missing-native refusal and incomplete-package labelling. The automatic approval
review refused both an instruction-file change and rebuilding the flagged Core.
No instruction file was changed, binary rebuilt or native process executed by
this delivery. Actual complete Setup/portable installation, MCP activation and
production acceptance remain blocked. GitHub Actions stay manually disabled.


## Recovered AV evidence and private transport sources — 2026-11-09

Two original avp Application-log records identify the removed production Core
as SHA-256 90a9b3ce88c53f26911e6367d7a2a10865966a744508808f88559c38c59e3b27.
The event times match the interrupted MCP operation. Product version and database
stamp were recovered read-only; opaque vendor codes do not explain the detection.
The updated local dossier does not contain raw private event fields or a sample.

Native transport sources now use OS entropy and private-at-creation descriptor
permissions, verified Windows ACLs and atomic publication. Windows MSVC `/Zs`
passes without a binary; data-only evidence tests cover the new import path.
The existing native endpoint assertions were extended but not executed. Native
link/runtime/POSIX acceptance and a changed antivirus verdict remain unverified;
the owner hold and GitHub Actions pause remain active. See WindowsSecurity.md.


## Windows source hardening after the PDM alert — 2026-11-09

The generic process runner and language-server launcher now use explicit Windows
child handle lists. The latter also refuses failed job setup/assignment or thread
resume, rather than running an unowned child. Both sources pass MSVC `/Zs`; no
binary was produced or executed. The local evidence tool handles missing samples,
exact hashes and private export metadata without uploads or sample copies. The
owner does not intend to buy a signing certificate; no certificate, protection
setting or vendor verdict has been changed. Runtime and antivirus acceptance
remain blocked. See [Windows security](WindowsSecurity.md) for the precise scope.


## Semantic scaling and production antivirus hold — 2026-11-09

The former 128-file preparation ceiling has been removed. On Windows, 160 real
compiled Runtime/Core sources passed in four 40-file batches, all with clean
version-bound diagnostics. Metadata pagination returned 128 + 32 records, only
the three pre-existing editor buffers remained open, and a real document change
rejected the stale continuation. The 37,679-command inventory contained 37,557
unique translation units. This narrow selection does not certify the engine.

The later official MCP run discovered 237 domain operations plus 21 SDK controls
and passed read-only permission, cancellation/progress, cancelled-checkpoint
resumption, compiler-database prefix filtering and typed result pages. It was
then interrupted between rename Apply and Undo by loss of the native endpoint.
The owner supplied a matching 16:07 Kaspersky PDM:Trojan.Win32.Generic alert for
the production CLI. This run is **not a passing end-to-end MCP acceptance**;
disk source hashes remained unchanged. The exact detected behaviour is unknown,
so a false positive has not been established. All local native execution and
rebuild/retry are suspended. No exclusions, quarantine restoration, renamed
binaries, protection changes or uploads were used. GitHub Actions remain paused.

Unexpected host exits now retain a bounded 64 KiB log tail and exit metadata in
the trusted private data directory's `native-core-failures` folder before deleting
the temporary endpoint descriptor. This Python change is checked with process-free
unit tests only; it has not been exercised by another native run. The benchmark
record `Benchmarks/unreal55-scaling-20261109.json` separates passed and interrupted
evidence, executable hashes and remaining limitations.


## Actual packaged MCP and repeated native matrix — 2026-11-08

Run 42462705540 at ab82791 again passes Windows 64/64 and Linux/macOS 63 with one
MSBuild platform skip each. Three additional actual Mac Git replay cases pass.
Production 42462705649 passes extended Linux rendering/input/information/windows.
Mac actual primary-modifier editing passes; slow software frames expire its next
scripted chord. Only scripted input now declares a fixed 60 Hz frame clock; the
ordinary physical keymap deadlines remain unchanged and unvalidated by that fix.

Windows's real newly installed MCP passes interpreter/dependency isolation and
the official-client shared-Core/Unicode/edit/permission/private-job/stale guards,
then fails at plugins_list: its native snippetCatalogues metadata was absent
from the closed output schema. The additive typed schema and a strict data
regression now cover that actual wire mismatch. The full corrected installer/
MCP/shutdown/uninstall path and new Windows/semantic graphical cases remain
pending remote execution. The current data-only suite totals 38 tests.

## Complete native matrix and redistributable MCP implementation — 2026-11-08

Native run 42459406339 at 32ff605 passes all 64 Windows cases and 63 cases on
Linux/macOS, with only MSBuild platform-skipped on each POSIX platform. This
includes real installed language/debug adapters, Git/worktree groups, document
observation ownership, Unicode live search and the previously unreached Windows
update staging/rollback/recovery paths. The earlier intermittent macOS replay
reference failure did not recur; it remains under a targeted three-pass check.

Production run 42459406453 builds the full GUI/CLI on all three platforms.
Windows Setup, payload hashes, busy/pending guards, French repair and uninstall
with user-data retention pass. Linux passes eight EN/FR theme renders, twelve
keyboard cases, six actual clangd hover/signature cases, detached native windows
and two simultaneous native Engine/bridge instances. Mac's eight renders pass;
its first information shortcut fails because the fixture injected physical
Control instead of the ImGui platform primary modifier. The corrected fixture
and added Mac editing/search cases still need actual runner execution. Physical
system shortcuts, IME and DPI behavior are not established by these fixtures.

The new Windows distribution includes a pinned CPython 3.13.17/CyToolsCore
0.10.1 runtime. Provided-wheel and clean published-source authoring produce the
same reviewed 1,567-file payload. Six new data-only bundle contracts pass;
the current local data-only suite totals 36 cases. Installed official MCP-client
execution, native/Core lifecycle and permissions remain pending Windows CI.
No newly downloaded interpreter, SDK Runtime, native app/helper or native test
has been executed locally. Original 0.2.3 public assets remain unchanged.

The sections below retain earlier milestone evidence and their original status.

## Finalization integration and real platform matrix — 2026-11-08

The published 0.2.3 installer/updater and the preceding local editor/navigation
milestones are reunited on the finalization branch without overwriting the
development checkout. Installed/portable update selection and dependency notices
are retained. The native core remains UI-free, with 233 unchanged public operation
identities and matching source/generated input/output schemas.

Windows production GUI/CLI/helper/providers compile with BUILD_TESTING=OFF.
Strict Clang syntax checks pass all 62 interface translation units, including the
revised outline comparator. Targeted MSVC /Zs checks evaluate production UTF-8 and
integer policies and compile native regression bodies without producing or
running fixtures. Thirty Python data-only tests cover build-plan boundaries,
release authoring, navigation and snippet/schema contracts. Source syntax/data and
the complete EN/FR reader remain separate checks from native behavior.

Production run 42457286801 at 8490f94 passes full GUI/CLI builds on Windows,
Linux and macOS. Linux and macOS actually render English graphite and French
light-grey with the checked-in fonts and mapped icon glyphs. Captures from both
platforms were visually inspected. Linux's twelve actual keyboard cases pass.
Windows installs Setup, checks payload hashes, refuses busy/pending changes,
repairs in French and uninstalls while retaining user data. Full installed/
portable online updating remains a separate gate.

Native run 42457286802 completes 64 CTest cases per platform: Windows 63 passed /
1 failed, Linux 63 passed / 1 platform skip, macOS 62 passed / 1 failed / 1
platform skip. Real managed debugging now passes on all three platforms, including
macOS after its executable-mode fix. All Windows repository/worktree, extension
and session guards pass. Its remaining core fixture used text-mode CRLF output
against an LF assertion; the occupied-file refusal itself passed. The corrected
fixture retains exact byte preservation and must still execute. macOS retains a
Git replay reference-inspection failure; strict diagnostics now include the exact
reference, child status and bounded UTF-8 output. No failure or skip is a pass.

The next batch adds real six-theme/EN-FR renders, native detached-window and two-
instance isolation, actual clangd hover/signature keyboard cases and document-
observation lifetime guards. These still require runner execution. The distributed
MCP runtime remains incomplete; candidate dependency provenance/inventory alone
does not establish a packaged or working SDK. See Finalization.md for evidence.

Local application/installer/helper/native fixture execution remains suspended
during the antivirus issue. See Finalization.md for the current gates and the
workflow artifacts for actual runner results.


## Logical includes, result actions, index pages and contextual help — 2026-11-07

Four connected navigation milestones extend the existing bounded native owner.
Literal includes accept inline block comments between directive tokens and
immediate backslash-LF/CRLF continuations, including a split keyword. The caret
may be on any component; returned UTF-16 ranges use the actual physical header
line. The header itself stays physical. Existing lexical/source guards and the
1 MiB prefix / 8 KiB whole-directive / 1024-byte target limits remain. Macros,
conditions, nonspliced multiline token comments and compiler/external SDK roots
are still outside this conservative subset.

Find related C/C++ files... always shows counterpart results. Shared result rows
add Retry, explicit bounded index refresh/retry, all-path/report copying and local
contextual help. The visible Help action and configured single-stroke help.context
binding (default Shift+F1) route to matching EN/FR navigation sections; modal
chords remain blocked. Source identity/revision/tab/Engine guards remain, plus
caret guards for includes. Ordinary queries do not scan; explicit refresh reuses
workspace.files and its existing bounds. Closing suppresses late opening but does
not terminate an explicitly requested refresh. Clipboard/browser/modal behavior
has not been executed.

workspace.files / workspace_files now returns required positive generation with
indexRevision. Desktop pagination compares both before appending a page. A manual
rebuild therefore cannot combine generations sharing an unchanged watcher counter.
These are process-local observations, not frozen snapshot handles. No operation,
ABI field, CyUI module, dependency or executable target is added.

Final MSVC /Zs and Clang syntax-only checks pass eight affected translation units
without diagnostics. They evaluate 106 actual helper assertions, including 27 new
comment/continuation/physical-range/forced-choice/page-generation/help contracts.
The native fixture also contains a real compiler include with inline comments
and escaped newlines. Its Engine/filesystem bodies, continued Unicode range case,
keymap fixtures and refresh/close races remain unlinked/unexecuted.
Eleven Python JSON-data tests pass; all 233 operations / 466 public schemas match
the generated descriptor. Source checks pass 56 Python / 23 JSON files.
Windows x64 Release GUI/CLI and production dependencies build with BUILD_TESTING=OFF,
without reported build warnings.

The manual and both distribution copies verify 590 localized pages / 6172 routes
with matching EN/FR revisions/anchors. Node DOM checks exercise the actual pinned
CyDoc reader's new result-help routes, logical include examples, required file-page
generation schema, search, six themes and existing media/Escape/accessibility
controls. All three 19-file exports are identical. These checks perform no fetches
or browser/native execution. Filesystem/cache races, SDK/plugin callbacks,
clipboard, GUI keyboard/DPI/Undo and Linux/macOS acceptance remain unverified
during the antivirus suspension. No application, updater, language server or
native fixture is launched.

## Literal C/C++ include navigation — 2026-11-07

Navigate / Find Action / the active editor context menu now expose Open included
file, without a new default binding. The shared native query snapshots a bounded
live source prefix, releases the document mutex before UTF-16/lexical processing,
then rechecks document lifetime/revision after metadata probes. Its conservative
reader follows ordinary literal physical #include directives, excludes comment /
string / common raw-string bodies, handles preceding escaped-newline context and
numeric separators, and enforces 1 MiB prefix / 8 KiB line / 1024-byte target
bounds. Unsupported spellings fail; macros and conditions are not evaluated.

Quoted targets probe the source-relative path before cached suffix-component
matches. The existing index now uses one per-stem map with bounded header/source/
other offset buckets, also covering extensionless/.inc and existing generated
headers. It inspects at most 128 matching bucket entries and shares the existing
128-total-path metadata budget. No index activation or additional scan occurs.
Parent segments remain confined to the quoted relative probe. Canonical regular
workspace targets, case rules, local/index deduplication and cache-generation /
watcher guards reuse the header/source owner. Incomplete/changed observations
never auto-open; the common palette additionally guards caret and source context.
An empty include result points to Go to definition for compiler/SDK headers.

SDK workspace_include / native workspace.include and ABI2 expose the same
permission-free metadata: requested position, target/kind/inner UTF-16 range,
candidates/provenance and explicit cache/bound observations. No source save/edit,
compiler include-directory resolution, external SDK lookup, project-rule
execution, ABI field, dependency, CyUI module or native target is added.

MSVC /Zs and Clang syntax-only checks pass nine affected translation units, with
targeted final rechecks of the native guard and UI. Seventy-nine actual helper
assertions include 36 new literal/context/bound contracts. Native fixture bodies
specify suffix/kind isolation, relative/index deduplication, extensionless and
generated targets, parent/external exclusions, live dirty text, UTF-16 ranges /
surrogate refusal and source guards; these bodies remain unlinked/unexecuted.
Ten Python JSON-data checks pass; all 233 operations / 466 public schemas match
their generated descriptor. Source checks pass 56 Python / 23 JSON files.
Windows x64 Release GUI/CLI and production dependencies build with BUILD_TESTING=OFF,
without reported build warnings.

The manual and both build copies verify 590 localized pages / 6168 routes with
complete EN/FR revisions/anchors. Node DOM checks pass the new include/API routes,
literal/candidate schemas, local search, six themes and existing media/Escape /
accessible controls without fetches, browser or native execution. Actual lexical /
filesystem/index-race, SDK/plugin callbacks, GUI keyboard/DPI/Undo and Linux/macOS
acceptance remain unverified during the antivirus suspension. No application,
updater, language server or native fixture is launched.

## Cached C/C++ header/source matches — 2026-11-07

The existing workspace file refresh now builds a per-stem header/source offset
lookup alongside its sorted path cache. Counterpart navigation copies at most
128 matches under a nonblocking cache lock, then combines them with local probes
within the same 128-path metadata bound. It finds flat-source/namespaced-header
and other same-stem layouts, including indexed mixed-case extensions, without
starting a scan, waiting for one or walking all indexed paths per query. Local
relations retain priority and canonical duplicates are removed. The index keeps
its existing discovery limits and ignore scope; names are not semantic proof.

Missing/busy/stale caches contribute no paths; partial current caches can
contribute retained paths. The final native guard rechecks watcher revision and
cache generation after metadata probing and document-lock reacquisition, so a
manual refresh with unchanged watcher revision is also detected. Any unavailable,
partial or changed coverage prevents automatic one-result opening. GUI labels
and status guidance are localized; SDK/ABI2 return the same explicit index
observation without activating it. No dependency, module or executable target
is added. Existing source lifetime/revision and ordinary-opening guards remain.

Final MSVC /Zs and Clang syntax-only checks pass the four affected translation
units without diagnostics. Forty-three actual helper assertions cover extension,
generated-stem, bound, index-state/freshness and automatic-opening policies.
Native fixtures additionally specify offset rebuilds, namespaced and reverse
matches, local/index deduplication, Unicode/case rules, malformed cache paths,
bucket/combined-probe limits and conditional indexed-symlink exclusion. These
bodies remain unlinked/unexecuted. Eight Python JSON-data tests pass, and all
232 operations / 464 public schemas match their generated descriptor. Source
checks pass 56 Python / 23 JSON files. Windows x64 Release GUI/CLI and production
dependencies build with BUILD_TESTING=OFF, without reported build warnings.

The regenerated manual and both distribution copies verify 588 localized pages /
6132 routes with complete EN/FR revisions and anchors. Node DOM checks pass the
updated navigation/API content, cache-state schemas, local search, six themes and
existing media/Escape/accessibility controls, without resource fetches or browser
execution. Filesystem behavior, real cache contention/monitor races, native/SDK/
plugin/GUI keyboard/DPI and Linux/macOS acceptance remain unverified during the
antivirus suspension. No application, language server, updater or native fixture
is launched.

## Local C/C++ header/source navigation — 2026-11-07

RelatedFiles adds a process-free, nonrecursive metadata query for already-open
saved workspace C/C++ sources. Siblings and the nearest conventional Unreal or
include/src layout produce same-stem candidates, retaining nested paths and a
paired-root fallback. Source lifetime/revision are checked before/after probing;
regular canonical targets remain inside the workspace, with generated stems and
file symlinks excluded. At most 128 unique paths and sixteen ancestors are
considered; unreadable/truncated observations remain explicit. This is local
filename/layout navigation, not semantic or full-index pairing.

Navigate / Find Action and Rider Alt+O / Visual Studio Ctrl+K, Ctrl+O use the same
native owner as SDK/ABI2 workspace_counterparts. A complete unique result opens
normally; ambiguous/partial results use cached CyUI Commands rows and explicit
choice. Tab/Engine/lifetime/revision guards prevent stale replies from opening
files, cancellation suppresses delayed opening, and shutdown/workspace switching
retain/join pending work. Unsaved source buffers are preserved. The core and UI
reuse existing targets/modules/dependencies; no new executable or ABI field is added.

MSVC /Zs and Clang syntax-only checks pass 28 translation units without final
diagnostics. Twenty-four actual extension/generated-stem/probe-bound assertions
join the previous 143 snippet assertions (167 for these helpers). Native fixtures
specify sibling/nested/root matches, Unreal/include layouts, duplicate paths,
Unicode, missing/unsupported/generated files, source opening/revision guards and
conditional symlink/external exclusion. These bodies remain unlinked/unexecuted.
Five existing snippet JSON-data tests and two new navigation JSON-data tests pass;
all 232 operations / 464 public schemas match their definitions. Source checks pass
56 Python / 23 JSON files. Windows x64 Release GUI/CLI and bundled production
dependencies build with BUILD_TESTING=OFF and no reported build warnings.
The regenerated manual and both build copies verify
588 localized pages / 6132 routes with complete EN/FR revisions/anchors. Node DOM
checks pass the new navigation/API routes, local search, six themes and existing
media/Escape/accessibility controls, without browser/native execution or fetches.

Actual filesystem/race/cancellation, native/SDK/plugin/GUI keyboard/DPI navigation
and Linux/macOS acceptance remain unverified during the antivirus suspension. No
application, updater, language server, SDK/MCP runtime or native fixture is launched.

## Selected source to personal snippet draft — 2026-11-07

Edit > Create user snippet from selection opens the existing personal JSON editor
with a dirty generated draft. The native Engine validates an already-open saved
workspace path, expected revision and one nonempty ordered UTF-16 range. It copies
live text, including unsaved changes, releases its mutex for bounded drafting and
rechecks source revision/generation before return. UserSnippets reads its configured
catalogue without creating storage, retains existing definition values, chooses an
unused name and sets a default prefix/language scope. The shared literal escaping
owner preserves dollar signs, backslashes, braces, newlines and Unicode; the body
includes a final caret within its 8 KiB limit. The complete pretty-printed JSON
must fit the existing 256-definition / 256 KiB catalogue limits. Invalid/full or
unconfigured catalogues refuse capture. Source and saved preferences are retained.

GUI, SDK/MCP and ABI2 share snippets.userDraft / snippets_user_draft as a read-only
export; persistence still requires explicit snippets_user_save and settings.write
with the returned catalogue revision. The draft is an immutable captured copy;
later source changes do not rewrite it. Existing draft Undo/Redo, dirty decisions,
workspace-switch/quit gates and joined I/O ownership remain in place. No native
target, dependency, module, ABI field or alternative editor model is added.

MSVC /Zs and Clang syntax-only checks pass 24 translation units with no final
diagnostics. Fourteen assertions on the actual literal-body helper join the
previous 129, giving 143 compiler-evaluated contracts, including 8190 plain-byte
and 4095 escaped-dollar boundaries plus the final caret. Native fixture bodies
specify noncreation, literal round-trip, unique names, explicit save, retained
source/definitions, full/invalid catalogue refusal, unsaved Verse capture and
stale/empty/split-surrogate rejection. These bodies are not linked or run.

Five Python JSON-data-only regression tests pass; all 231 operations / 462 public
schemas match their definitions, including nested draft provenance, required
selection, no caller storage directory and separate save permission metadata.
Source checks pass 55 Python / 23 JSON files. Windows x64 Release GUI/CLI and
bundled production dependencies build with BUILD_TESTING=OFF and no reported
build warnings. The manual and both build copies
verify 586 localized pages / 6100 routes with complete EN/FR revisions/anchors.
Node component checks pass new capture sections/API routes, local search, six
themes, media/Escape and existing accessibility controls without resource fetches.

No produced executable/library, native fixture, browser/application window, SDK/MCP
runtime or language server is launched. Actual native capture/parser/filesystem,
GUI selection/keyboard/dirty dialogs/Undo/DPI and Linux/macOS acceptance remain
unverified during the antivirus suspension.

## Personal insertion snippets — 2026-11-06

The trusted desktop/installed CLI configure a fixed portable catalogue under
data/settings/snippets; a default Engine and smoke/test desktop session leave it
disabled. Reads do not create storage. Explicit saves validate UTF-8 and the common
catalogue grammar, compare an opaque BLAKE2b-256 revision under NativeFileLease,
use the existing guarded atomic writer and confirm the saved content. A failed
explicit save may leave its directory/retained lock. Readable malformed JSON can
be repaired; unreadable, invalid UTF-8/NUL, oversized or redirected data is preserved.
No arbitrary caller path, forced overwrite, automatic retry or process is added.

The shared CyUI JSON editor provides draft Undo/Redo/find, explicit Save/Ctrl+S,
Reload and dirty Save/Discard/Keep editing decisions. Errors retain the draft;
workspace switching waits and pending I/O blocks closing. Personal definitions
merge between project and active plugin catalogues with separate provenance.
Native sessions recheck saved revisions; desktop palettes/acceptance observe a
cheap local generation, without per-frame reads or a cross-instance watcher.
Concrete issued plans retain ordinary apply guards. SDK/ABI2 read/save reuse the
same owner; settings.write controls saving separately from workspace.write.
No new dependency, CyUI module, ABI layout or executable target is introduced.

MSVC /Zs and Clang syntax-only checks pass 24 translation units without final
diagnostics. Twelve actual revision/byte-bound assertions bring the combined
snippet total to 129. Native fixtures specify disabled/noncreating storage,
cross-instance conflicts, lease refusal, malformed JSON repair, preservation of
invalid bytes, two-workspace queries, stale sessions, plugin permission denial and
existing plan/apply/Undo behavior. These fixture bodies remain unlinked/unexecuted.

Four Python JSON-data-only regression tests pass, including disabled/unreadable
generation zero, exact save token lengths, fixed-location input and declared
permission/scheduler metadata. All 230 operations / 460 schemas match their
source definitions. Source checks pass 55 Python / 23 JSON files. Windows x64
Release GUI/CLI and bundled production dependencies build with BUILD_TESTING=OFF
and no reported build warnings. The manual and both build copies verify at 584
localized pages / 6066 routes, with matching EN/FR anchors and revisions. Node
component checks pass the new personal guide/API routes, local search, six themes,
media/Escape and existing accessibility controls without resource fetches.

No produced executable/library, native fixture, application window, browser,
SDK/MCP runtime, updater or language server is launched. Actual hashing/file I/O,
locks/races, GUI keyboard/dirty dialogs/Undo/DPI and Linux/macOS acceptance remain
unverified during the antivirus suspension. The local generation is observation
metadata, not cross-process synchronization; OS-account-wide storage and cloud
synchronization remain separate work.

## Declarative plugin snippets and Unreal templates — 2026-11-06

ABI2 adds optional feature bit CYCODE_HOST_FEATURE_SNIPPETS_V2 (16), without a
layout/version change. During initialization, plugins can register namespaced
snippets descriptors with inline definitions and no callback. The existing project
parser validates their scopes, bodies and limits. Unknown keys, file paths, owner
overrides, conditions and callbacks are refused. Registry count/serialized-byte
limits include inactive registrations and host owner metadata: 32 catalogues /
1 MiB, with existing per-catalogue bounds. Active snapshots sort by order then ID;
workspace candidates come first, duplicates retain provenance, and the combined
list is bounded to 512 plus the ordinary completion payload budget.

Queries copy the plugin snapshot after releasing the Engine mutex; callbacks can
still enter Engine without reversing lock order. Atomic registry revisions are
checked before issuance and before/after preparation, alongside existing source,
workspace, catalogue and disk guards. Desktop palettes and pending acceptance
also check that revision. Configuration changes or a disabled dependency invalidate
pending local sessions conservatively. Already returned concrete SDK plans keep
their ordinary apply guards and contain prepared text without plugin callbacks.
The UI now borrows issued item bodies instead of copying the result per frame.
Plugin inventory directly constructs summaries without body copies; snippet queries
alone copy the bounded active definitions.

The bundled Unreal provider is 1.6.0 and feature-gates four definitions with five
prefix proposals: ue_log/uelog, ue_property, ue_function and ue_editor. They use the
same fields/choices/selection/Undo path, scope cpp and explicit owner labels. They
also appear in non-Unreal C++ workspaces while enabled; no reflection query,
generated header, imports, semantic validation or engine compilation is implied.
No external dependency, CyUI module or native executable/test target is added.

MSVC /Zs and Clang syntax-only checks pass twenty production/UI/provider/fixture
translation units with no diagnostics. Eight actual registry boundary assertions
join the previous 109, giving 117 compiler-evaluated snippet contracts under normal
compiler budgets. Native source fixtures additionally specify descriptor/owner
validation, excluded scopes, duplicate provenance, workspace-first merging/global
truncation, summary-only inventory, same-thread host queries, disable invalidation
and Unreal issued-field rendering. These bodies are not linked or run; real parser,
plugin loading/callback/activation, lock races, rendering/keyboard/Undo and platform
acceptance remain unverified during the antivirus suspension.

All 228 operations / 456 public input-output schemas pass structural/data checks,
including existing selection examples and result provenance/registry metadata.
Source checks pass for 54 Python / 23 JSON files. The Windows x64 Release GUI/CLI,
updater and bundled providers build with BUILD_TESTING=OFF and no reported build
warnings. The local manual regenerates to 580 localized pages / 6022 routes with
complete EN/FR revisions; the ABI2 example now uses its declared plugin namespace.
Node component checks pass all four new guide/anchor families, API routes, local
search, six themes and existing media/Escape/accessibility controls. No browser or
application window, native fixture, CLI, updater, SDK/MCP or language server is
launched. File-URL policy, native GUI/DPI and Linux/macOS remain unverified.

## Selected-code snippets and plugin service comparisons — 2026-11-06

The saved project catalogue now accepts an explicit single selection through the
shared native/SDK/ABI2 query. TM_SELECTED_TEXT is the fourteenth context variable;
outside an issued local selection it is empty. Ordered UTF-16 endpoints become
native byte offsets with caret-endpoint, UTF-8 boundary and 8 KiB guards. A body
must actually resolve the selection and replace exactly the issued range. Unused
defaults, escaped text and literal choices do not qualify. Server completions
retain the same-line primary edit rule. Wrapping keeps literal layout rather than
automatically reindenting selected code. Catalogue parsing/preflight uses copied
source text outside the Engine lock and revalidates source/generation/catalogue
before issuance; preparation retains its source/workspace/disk guards.

Edit > Surround with snippet... / Rider Ctrl+Alt+J requires a selection; Insert
snippet also accepts one. Other profiles expose Surround without a new default
binding. The CyUI Commands palette displays localized reasons in disabled labels,
retaining descriptions in search ranking. It snapshots and rechecks both selection
endpoints, caret, revision and completion generation before accepting a result.
Numbered fields and the completion Undo transaction keep their existing owners.
No library, module, operation or ABI-layout change is introduced.

MSVC /Zs and Clang syntax-only checks pass fifteen translation units with ordinary
Windows production flags and no final diagnostics. The actual production helpers
evaluate 109 assertions: 28 substitution, 39 transform-format, 21 catalogue and 21
selection contracts. The latter cover forward/reverse caret endpoints, empty and
multiline ranges, Unicode boundaries, invalid context and the 8192-byte limit.
Native opt-in bodies additionally specify literal selected code, fields, unused
defaults, invalid coordinates/surrogates, no-LSP Verse preparation/preview/apply/
undo, stale sessions/catalogues and the keymap. These bodies are not linked or run.
The final syntax check also prompted correction of nine pointer-to-literal name
comparisons in the existing plugin permission path: validated C names now use one
owning string and compare contents. No permission or service is broadened. Actual
cross-ABI permission/callback behavior remains unexecuted.

All 228 operations / 456 input-output schemas pass standard JSON Schema structural
checks as data. Examples cover the optional/empty selection, required revision,
negative/fractional/type/shape refusal, native exports and EN/FR labels. Semantic
ordering, caret relation, source bounds and integer representation are native
checks, not established by JSON Schema examples. Source checks pass for 54 Python
and 23 JSON files without loading application code.

The Windows x64 Release GUI/CLI build succeeds, including the existing updater
and bundled provider dependencies, with BUILD_TESTING=OFF and no reported build
warnings. The offline manual regenerates as 580 localized pages / 6002 routes,
with matching EN/FR revisions, selection anchors, API parameters and shortcut
links. Node DOM checks pass the new selection/API routes and local search,
alongside six themes, media/Escape and accessible controls. These component checks
do not open a browser or establish real native rendering, DPI or file-URL policy.
No application, CLI, helper, native fixture, SDK/MCP, language server or generated
program is launched. Real GUI/keyboard/Undo, worker races, parser/regex/file I/O
and Linux/macOS acceptance remain unverified during the antivirus suspension.

## Saved project snippet catalogue and unlocked preparation — 2026-11-06

SnippetCatalogue reads bounded saved workspace definitions and emits local items
without opening a document or contacting a language server. CompletionEngine
requires an already-open saved workspace source, stores the exact catalogue
baseline in the existing bounded session cache and rechecks it during preparation.
Local proposals skip LSP resolution. Regex/rendering work now uses copied inputs
without retaining the Engine mutex; source/workspace/session/epoch/disk guards are
repeated before the ordinary native ChangePlan is stored. The shared editor still
owns fields, mirrors, indentation and the completion Undo transaction. See
[Project snippets](SnippetCatalogue.md).

Edit / Find Action uses CyUI Commands for insertion. Rider adds Ctrl+J; Visual
Studio adds Ctrl+K, Ctrl+X; VS Code has no new default binding. Edit project
snippets... opens the fixed configuration, creating it only on that explicit
action and initializing an unsaved JSON object. Existing files/buffers are kept.
Palette requests retain a weak tab reference, source/caret/revision/generation
snapshot and joined future; closed/stale sources and cancelled lists cannot apply
a late result. Application and catalogue data remain owned by CyCode, with no
additional CyUI module, library, Reader/CyUI edit or native executable/test target.

MSVC and Clang syntax-only checks pass twelve translation units covering catalogue,
Engine/completion, plugin/keymap, GUI and opt-in fixture sources. Twenty-one new
assertions evaluate the actual scope/prefix policy; the prior 67 variable/format
assertions are reevaluated, giving 88 compiler-evaluated contracts. Native source
fixtures specify parser/budget/malformed data, excluded scopes, no-LSP Verse
queries, unopened sources, prefix/suffix retention, fields and preview/apply/undo,
plus stale catalogue/disk rejection. Native bodies and keymap fixtures are not
linked or executed; these checks do not establish actual parser/filesystem/thread/
GUI/keyboard/Undo or Linux/macOS behavior.

All 228 SDK operation schemas pass JSON Schema structural checks as data. The new
snippets_complete input requires a revision and rejects negative positions; query
permissions and the native route match the manifest. ABI2 exports the same query
and existing completion resolve/prepare JSON services, without a layout/version
change. Applying still requires workspace.write. The public prepare description
now reflects the implemented document/workspace variables and bounded variable
transforms. Source checks pass for 54 Python / 23 JSON files.

The first production attempt stopped because the new operation lacked its reviewed
French API translation. That translation and the generated API navigation group
are added. The local manual regenerates with 580 localized pages / 5996 routes and
complete EN/FR revisions. Node DOM checks exercise the new catalogue/API routes,
search and stable anchors alongside the existing six themes, media/Escape and
accessible controls, without opening a browser/native window.

The corrected Windows x64 Release build succeeds for CyCode and cycode_cli,
including the existing updater and bundled provider dependencies, with
BUILD_TESTING=OFF and no reported compiler/linker warnings. No native fixture,
application, CLI, updater, language server, SDK/MCP or generated program is run.
The production files can be copied locally while retaining the previous files;
this is not an application-update, runtime or graphical acceptance test.

## Completion variable regex and case transforms — 2026-11-06

The native completion adapter now handles variable-only regex transforms with
capture/conditional formats and seven simple Unicode case methods. PCRE2 10.49
and utf8proc 2.12.0 are pinned by commit and archive hash, linked statically and
privately to cycode_core. Pattern/input/output, capture, match/callout, depth/heap
limits and a cooperative deadline bound preparation. The suggestion list defers
matching and displays server labels; the actual worker result retains the existing
document/session/epoch/disk guards and atomic plan. Interactive numbered-field
transforms remain unsupported. See [Completion variables](CompletionVariables.md).

MSVC and Clang syntax-only checks pass seven translation units: Completion.cpp,
CompletionEngine.cpp, CompletionTransforms.cpp, Application.cpp and the completion,
completion-engine and new completion-transform fixture sources. Thirty-nine new
static assertions evaluate the production scanner/formatter, including capture
branches, escapes, Unicode literals, case dispatch and rejected grammar/options.
Together with the previous 28 variable assertions, 67 contracts are evaluated
without linking or executing a test program and without raised constexpr limits.
Native bodies specify actual regex/case behavior, zero-length global replacement,
budgets and transformed initial fields; the existing issued-proposal fixture now
specifies transformed filenames alongside imports, ranges and apply/undo. These
bodies are not executed. Syntax checks do not establish PCRE2/utf8proc runtime
correctness, hard timing, UI responsiveness or actual Undo acceptance.

The normal core-only fetch validates the cached dependency locks. Archive SHA-256
and complete upstream license files match. CMake data confirms test/tools/JIT and
unused widths disabled; the production updater has no core/PCRE2/utf8proc/UI
reference. Python/data checks pass for 54 Python / 23 JSON files. The generated
manual has 576 localized pages / 5976 routes, complete EN/FR revisions and shared
snippet-transform anchors. Node DOM checks pass routing, local search, translations,
six themes, media/Escape and accessible controls without opening a native app or
browser. SDK 227 / ABI2 and shared Reader/CyUI sources remain unchanged by this step.
Real matching/casing, language-server/widget/GUI and Linux/macOS acceptance remain
unexecuted under the current native-test suspension.

Windows x64 Release production compilation succeeds for CyCode and cycode_cli,
including the new static libraries and the existing standalone updater, with
BUILD_TESTING=OFF and no reported compiler/linker warnings. Upstream tools/test
targets and unused PCRE2 widths are not built. No application, CLI, updater,
language server, SDK/MCP, fixture or generated program is launched. The local
development executables can be refreshed without starting a process; production
compilation does not constitute a native runtime acceptance test.

## Completion context variables — 2026-11-06

CyCode's completion adapter substitutes thirteen document/workspace/position
variables and explicit defaults before the unchanged shared numeric Snippet
parser. Preview and native preparation use the same owner, with context supplied
by the guarded document rather than server item data. Escaped literal values,
8 KiB input/escaped-output bounds, sixteen nesting levels and 2048 nodes preserve
the existing numeric fields, choices, indentation and change-plan ownership.
Further variable families, unknown bare names and regex/placeholder transforms
remain unsupported. See [Completion variables](CompletionVariables.md).

MSVC and Clang syntax-only checks pass Completion.cpp, CompletionEngine.cpp,
Application.cpp, completion_tests.cpp and completion_engine_tests.cpp with normal
Windows production flags. Twenty-eight assertions evaluate the production
preprocessor, including branch selection, literal dollar/braces/backslashes,
UTF-8, limits and malformed syntax. No constexpr-limit override is needed.
Existing native fixture bodies specify context values, original-line numbering,
additional import offsets, literal filenames, large-line behavior and the existing
prepare/apply/undo/stale-session path; these bodies are not linked or executed.

Source checks pass for 54 Python / 23 JSON files. The SDK operation catalogue and
plugin ABI remain 227 / ABI2; no module, dependency, shared Reader/CyUI source or
second mutable editor model is added. Real language-server/widget/GUI/Undo and
Linux/macOS runtime acceptance remain suspended or unverified separately.

Windows x64 Release production compilation succeeds for CyCode, CLI and their
existing updater/provider dependencies with BUILD_TESTING=OFF. The local manual
regenerates with 576 localized pages / 5974 routes and complete EN/FR translations.
Node component checks pass routing, local search, six themes, media/Escape and
accessible controls; they do not open a browser or native window. No application,
CLI, helper, language server, SDK/MCP or native fixture is executed locally.

## Shared CMake discovery and compiler invocation identity — 2026-11-06

CMake's separate PATH resolver now delegates to cycode_process. Both discovery
clients preserve executable aliases; CMake retains its PATH-first/hints-second
order. Explicit compiler-cache checks compare the invocation filename and resolved
parent directories instead of accepting different driver names for the same binary.
Source/build directory containment and custom/automatic/preset configuration remain
unchanged. Old saved canonical toolchain IDs require refresh/reselection; differing
cached drivers require a fresh build directory.

MSVC and Clang syntax-only checks pass Tools.cpp, BuildSystem.cpp, UnrealProject.cpp,
core_tests.cpp and build_tests.cpp with installed Windows headers/ABI. Opt-in bodies
specify PATH/hint order, quoted entries, relative/missing/non-executable candidates,
directory aliases, filename/case identity and actual detected C++ paths. They are
not linked or run; POSIX-only bodies are not checked by this Windows compilation.

Windows x64 Release production compilation succeeds for the GUI, CLI, updater and
six bundled providers, with BUILD_TESTING=OFF. A sandbox FileTracker access failure
occurred before compilation; the normal host production build then completed.
No application, SDK/MCP, debugger, installer, native fixture or generated program
was launched. The revised remote CI is still unexecuted; the older macOS compiler
failure still needs full diagnostics before a platform fix can be claimed.

The local CyDoc manual regenerates with 576 localized pages / 5972 routes, matching
EN/FR compiler-recovery sections and stable shared anchors. See
[Toolchain reliability](ToolchainReliability.md).

## Toolchain reliability and shared editor refresh — 2026-11-06

The shared editor is pinned to Reader `31ee97949620d62ede0c603e71094483c5c21531`,
which contains the published 0.1.3 editor and the matching CyUI Verse catalogue.
Tool discovery preserves symbolic-link invocation paths and filters non-executable
POSIX candidates. The build wrapper now prints compiler reasons with adjacent
notes, bounds the failure read/preview and retains the full log. Windows CI pins
Visual Studio 2022's runner and preserves failed-build logs for diagnosis.

Windows x64 Release production compilation succeeds for CyCode, its updater and
CLI with BUILD_TESTING=OFF. MSVC /Zs checks Tools.cpp and the existing core test
source without emitting a test executable. Six pure Python build-reporting tests,
five in-memory packaging tests and syntax/data checks for 54 Python / 23 JSON
sources pass. The compiler-alias fixture is POSIX-only and was not executed;
Windows syntax checking does not validate its POSIX body. See
[Toolchain reliability](ToolchainReliability.md).

Read-only PE/resource inspection confirms AMD64 / 0.2.2 for GUI/CLI/updater.
Root production files match that milestone's fresh build, with
previous binaries retained. No process was started or closed to refresh them.

The revised CyCode workflow has not been pushed or executed. Previous Linux
linker output motivated alias preservation; macOS compiler-failure diagnosis
remains pending a complete log. Native applications, project builds, SDK/MCP,
debuggers, installers and GUI acceptance were not launched locally. No Linux/macOS
runtime or clean-machine support is established by this milestone.

## Shared Verse syntax — 2026-11-06

CyUI `c5b0f8ad818a6927a4e04600e3867d7d350a8841` adds the native Verse mode
without a new external lexer/parser. Its 32 assertions evaluate the actual
production scanner at compile time, including nested/indented comments,
interpolation, escapes, CRLF, UTF-8, ranges, specifiers and function modifiers.
The existing catalogue/plugin/editor fixtures pass MSVC /Zs only; their runtime
inheritance, refresh and Undo/Redo bodies were not executed. Original syntax
numeric IDs are preserved, Verse is appended as 101, and both application pins
match. No native fixture, SDK/MCP server or application was run.

Windows x64 Release CyUI Code, CyCode and CyCodeReader builds succeeded with tests
disabled. Both local EN/FR manuals regenerated and passed their link/translation/
resource checks. Source checks passed (CyCode 53 Python / 23 JSON, Reader 24 / 14).
GUI interaction, native runtime, Linux/macOS and real UEFN/compiler/LSP integration
remain unverified. Verse compilation or an official UEFN backend is not provided.

Earlier milestones were exercised locally on Windows x64. New work below
distinguishes compilation/schema checks from runtime acceptance.
Linux/macOS local builds and clean-machine installation have not been executed.
Earlier core CI attempts exposed platform failures; the revised matrix still needs
a successful run. The project license is GPL-3.0-only;
the full text and project copyright notice are in the root LICENSE and COPYRIGHT.

## Executed checks

### Current detailed update-history snapshot — 2026-11-05

Three connected milestones add explicit metadata-only installation/recovery history,
cached CyUI text/category filters with twelve-row pages, and selected receipt
details/copying. UpdateHistory stays in cycode_updates; UpdateHistoryUI stays in the
existing UI owner. Shared staging/outcome parsers preserve existing cache behavior.
No target, dependency, module, SDK operation or plugin ABI is added (227 / ABI2).
Production testing/Demo/Audio/Gallery remain OFF with the same eight CyUI modules,
minimal helper project references and GUI-free native updater dependency boundary.

The native read-only snapshot observes at most 512 direct cache entries and 128
direct transaction children, retaining at most 128 rows within 4 MiB of history
metadata. Prepared/outcome/result files stay capped at 8 KiB, work identities at
64 KiB and captured pending text at 8 KiB; portable manifest detection has its
separate 2 MiB cap. No lock/history/cache file is created, and no archive, backup
payload or arbitrary receipt-supplied path is read. Invalid/foreign/linked/oversized
records are omitted with rejection/limit observations; unrelated names also count
toward directory bounds. Pages cover retained observations, not omitted records or
an exhaustive newest-first inventory across the entire cache.

Recovery work/pending/result identities must agree on actual installation,
transaction, version and plan digest. Known phases, booleans, ordered/bounded counts,
fresh-write byte bounds and coherent outcome/marker fields are required. This does
not hash plans, backups or current files; historical metadata never authorizes a
restore or proves current installation completeness. New best-effort receipts add
informational Unix seconds; earlier receipts without time show an unknown date and
sort after dated observations. Installation history remains one latest outcome per
download; early/reporting/process failures can leave no recovery receipt.

The GUI's joined/cancellable future is included in the existing updater busy state,
cannot run in smoke/test sessions, and only replaces the cached snapshot on success.
Cancellation/failure preserves the prior result. CyUI filtering searches English and
translated labels, failure/state codes, category, UTC dates, versions and paths;
matches/labels rebuild only when the filter/category/locale/snapshot changes.
Filtering, pages, locale and successful refresh clear selection. Explicit clipboard
actions use a native 256 KiB report excluding raw metadata extras, pending bytes,
technical errors, environment and credentials. Full update reports include retained
history independently of visible filters/pages; selected reports contain one row.
Formatting/clipboard errors are caught in the view.

MSVC /Zs passes ten primary production/regression translation units, four final
units and the final bilingual-filter adjustment. Twenty new static assertions
evaluate actual production attention/phase/count/outcome policies; installation/
recovery/download policy assertions total 115. Opt-in bodies specify discovery
beyond twelve rows with absent payloads, no created locks, sorting/unknown times,
selected/full report exclusions, foreign/inconsistent/oversized/overflow/negative
records, cancellation and scan bounds. A GUI fixture specifies test-session guards.
These bodies are not linked or executed; source compilation is not runtime evidence.

Five pure in-memory packaging tests and syntax/data checks for 44 Python / 17 JSON
files pass. Build-data checks cover 175 selected EN/FR labels, the policy assertion
count, SDK 227, flags/modules/native-helper references and manifest/resource wiring. Runtime/data/dependencies/generated outputs stay excluded.

Windows x64 Release production compilation succeeds, including the final bilingual
filter adjustment, without compiler warnings. Read-only PE/COFF/version inspection
confirms AMD64 PE32+ / 0.2.0 for GUI/CLI/helper. Bounded resource-tree/XML inspection
confirms one helper RT_MANIFEST type-24/id-1 resource with Common-Controls 6 and
asInvoker/uiAccess=false. No produced executable is loaded/run. A fresh zero-process
check precedes root executable refresh; all three root/build SHA-256 values match.
Binaries remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,128,960 | `7B6BFCEDA45FC40B5565CCFD8AC87E5B3655C73DDB76F5D1C4FF023611ED8A30` |
| cycode_cli.exe | 3,925,504 | `6FDE8A8198089FEA0DBD2F91D0678A74D8EBEC93A6257575D2DF5B69E978CAAA` |
| CyCodeUpdater.exe | 492,544 | `CFE6E2499453339E1DD5AA7EB01BFCBB279A5121A34A8A1FDBCEC1C66FAE3E69` |

No app, CLI, updater/recovery helper, SDK Runtime/client, language server, project
tool, GUI acceptance harness or native fixture is launched. Real file/lock/link/
metadata races, cancellation/blocked I/O, report/clipboard failure, keyboard,
scrolling/filter/page/selection, themes/density/DPI, clean-machine and Linux/macOS
acceptance remain unverified. No exhaustive/append-only history, recovery/delete
action, automatic refresh, unattended recovery or non-Windows updater is added.
No commit, push, tag, release, publication or antivirus change is made. See
[Detailed history](UpdateHistory.md).

### Previous recovery progress/stopping/report snapshot — 2026-11-05

Three connected milestones add visible EN/FR recovery progress, cooperative stopping
and useful retained/copied results to the existing Windows helper. The native
recovery service keeps ownership of all validation/copy/commit/postflight work;
the helper starts it only after confirmation and window creation, reads atomic
observations on its UI thread and always joins before destroying referenced state.
SDK operations remain 227 / ABI2. The same eight CyUI modules and native helper
project references remain; production testing/Demo/Audio/Gallery stay OFF.

Distinct inspection/preparation/verification/restoration/postflight phases accompany
verified-copy and completed-entry counts. Actual new write bytes exclude reused
preparations. Percentages are phase-local file completion only; unknown totals and
hash/postflight work are indeterminate. Full postflight and exact owned-marker
removal remain necessary for success. Progress is bound to a single native attempt's
plan/transaction and cannot grant consent or authorize file changes.

Stop/Escape/titlebar close request cooperative cancellation while the progress
window vetoes closing until the worker actually finishes. Typed cancellation is
separate from ordinary exceptions. Final messages distinguish whether this attempt
moved installed paths; earlier attempts may already have done so. Backups, work
files and the pending guard remain after a stopped attempt. Blocking OS calls can
delay stopping; no force termination, rollback or automatic retry is added.

A result dialog offers explicit clipboard copying of a bounded 32 KiB JSON report,
excluding raw exceptions/environment/credentials. Technical details stay separate.
After advertised work, an exclusive best-effort 8 KiB recovery-result.json receipt
checks that work's exact plan-bound identity and records outcome/phase/counts and
pendingCleared. Unknown receipts are not overwritten; early/reporting failures may
leave no receipt. Reporting cannot invalidate a known completed restoration.
Success still offers verified restart with Close selected by default.

The existing helper links the Windows system Comctl32 component and Threads::Threads;
it adds no downloaded runtime, executable target, CyUI module, SDL/ImGui/SDK context
or native-core GUI dependency. A configured resource embeds Common-Controls v6 and
asInvoker/uiAccess=false; MSVC's duplicate generated manifest is disabled. Actual
compiled PE resource inspection verifies one RT_MANIFEST type-24/id-1 resource with
these attributes, using bounded binary/XML reads without loading the executable.

MSVC /Zs passes twelve production/regression translation units and the final helper
adjustment separately. Ninety-five static assertions evaluate actual production
policy: sixteen new phase/progress cases, twelve recovery-resume cases, sixteen
recovery-budget cases, twenty-one prior installation/code cases and thirty download
cases. Opt-in native bodies additionally specify typed pre-cancellation, foreign/
used progress refusal, exact copied/reused bytes, failed/successful receipts and
report exclusions. Those bodies are not linked or executed. Source compilation
does not establish runtime restoration, cancellation or receipt acceptance.

Five pure in-memory Python packaging tests and syntax/data checks for 44 Python /
17 JSON files pass. Data checks cover 146 selected EN/FR labels, all eight recovery
phase codes, SDK count, flags/modules/minimal helper references and manifest/resource
configuration. Runtime/data/downloaded/generated artifacts
remain excluded from source delivery.

Windows x64 Release production builds for CyCode, cycode_cli and CyCodeUpdater
succeed without compiler warnings. Read-only PE/COFF/version checks show AMD64
PE32+ / 0.2.0 for all three. A fresh zero-process check precedes copying them to the
root; all root/build SHA-256 values match. Binaries remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,072,128 | `3D17BA04FE09493CB997B7F4ED03D8F58767CF58DA4D6BD162B2AF2B1BCA1D9D` |
| cycode_cli.exe | 3,925,504 | `E987B5486097F724772491D2AE46D5B7A8BE3E9906EB605F8A618DEB6798A719` |
| CyCodeUpdater.exe | 492,544 | `3F608FC7A4199238028B10C89568EBBFB06C173FCC310A824396E105748EBBA1` |

The earlier syntax log records the corrected
Windows include-order error; the final complete check and production build pass.

No app, CLI, updater/recovery helper, SDK Runtime/client, language server, project
tool, GUI harness or native fixture is launched. Native Stop/close/clipboard/restart,
slow/blocked I/O, cancellation after file moves, storage/receipt failure, process/
power interruption, keyboard/themes/DPI, clean-machine and Linux/macOS acceptance
remain unverified. Automatic updating remains Windows x64 portable only. No commit,
push, tag, release, publication or antivirus change is made. See
[Recovery controls](UpdateRecovery.md).

### Previous prepared-recovery resumption snapshot — 2026-11-05

Three connected milestones add verified prepared-copy reuse, durable mixed-source
retry maps and reuse-aware capacity/EN/FR feedback. These remain in the existing
UpdateRecovery/UpdateBudget/helper owners; no target, dependency, CyUI module,
workspace SDK operation or plugin ABI is added (227 operations / ABI2). Production
testing/Demo/Audio/Gallery remain OFF with the same eight modules and minimal
helper references. The native core still avoids SDL/ImGui/SDK dependencies.

New work.json identities bind installation, exact transaction, version, plan SHA-256
and pending bytes; immutable prepared.json maps original managed names to recovery
work basenames. Both are exclusively created before publishing a status hint and
starting copies. Setup failure preserves the prior hint. A retry considers only
the active transaction's last status/map, bounded to 8 KiB status, 64 KiB identities,
4 MiB / 4096 map rows and 32 work identities including its owner. Invalid identities
count toward that limit. No recursive walk or arbitrary source path is followed;
each needed original has one candidate and bounded-size hashing.

Type/independent-file, ownership, exact size and SHA-256 checks determine reuse;
mutable phase counters do not prove completion. Invalid/changed/linked/foreign/
legacy hints remain and cause fresh backup-based preparation under a recomputed
budget. Original backups remain mandatory, even with valid prepared copies.
Already-restored targets are excluded. Mixed maps retain references to earlier
verified sources without copying their payload again. All sources are batch-
verified before any target moves, then individually rechecked at commit. Selected
sources changed during an attempt stop safely rather than being overwritten.
Interrupted commit may still leave mixed installed state requiring a new review.

RecoverySpace retains complete logical copy counts/footprint and adds verified
reuse counts/bytes/allocation plus ignored/limited hints. Initial headroom deducts
only verified existing allocation, preserving metadata/directory/spare allowances.
The under-lease preflight ignores caller-supplied observations and computes them
again. Commit headroom excludes all already-prepared payload. Space receipts retain
actual reused counts/allocation and limit flags; EN/FR helper summaries show ready
copies, remaining copies and retained-data guidance. No automatic recovery, cleanup,
reclaimed-space claim, space reservation or hostile-writer/power-loss guarantee is
added. Older work without current identity/maps is kept but copied anew.

MSVC /Zs passes ten production/regression translation units, with the final changed
recovery contract checked once more. Seventy-nine static assertions evaluate actual
production policy: 12 new resume-headroom cases, 16 previous recovery cases,
21 installation/code cases and 30 HTTP/download/rate cases. Opt-in native bodies
specify multiple retries with mixed source directories, non-authoritative phase,
changed-copy fallback/preservation, foreign/missing identity, unsafe map/hardlink
refusal, required original backups and already-restored exclusion. Their bodies
are not linked or run; real reuse, low-space, corruption and interruption acceptance
is not inferred from source compilation.

Five pure in-memory Python packaging tests pass; syntax/data checks pass 44 Python /
17 JSON files. Source/build-data checks cover 124 selected EN/FR labels, including
all four additions, 227 SDK operations and unchanged flags/module/helper ownership. Runtime/data/dependencies/generated
files remain outside source delivery.

Windows x64 production build succeeds for CyCode, cycode_cli and CyCodeUpdater,
without compiler warnings. Read-only PE/COFF/version inspection confirms AMD64
PE32+ / 0.2.0. A fresh zero-process check precedes root executable replacement;
all three root/build SHA-256 values match. Production binaries remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,071,104 | `0F5C0DD5B39D5DFD6798A0E6DE6984A824DC526A1064099FAE4D2E2EE6579988` |
| cycode_cli.exe | 3,925,504 | `933F432B56CF9ECA5324C7FCB8253F783C8E6BE900C4B08C325EF21942B1A848` |
| CyCodeUpdater.exe | 430,080 | `22DD306AC890A924D108F887A233DF99D36A195A4E695CD58B24ECB5AED684EB` |

No app, CLI, updater/recovery helper, SDK Runtime/client, language server, project
tool, GUI acceptance harness or native test fixture is launched. Actual resume/
low-space/quota, lock/copy/change races, native cancellation/process/power
interruption, helper dialogs/restart, keyboard/theme/DPI, clean-machine and Linux/
macOS acceptance remain unverified. Automatic updates still target Windows x64
portable packages. No commit, push, tag, release, publication or antivirus change
is made. See [Recovery resumption](UpdateRecovery.md).

### Previous recovery-space/preparation snapshot — 2026-11-05

Three connected milestones add recovery-specific headroom, all-copy preparation
before target mutation, and EN/FR capacity/preparation feedback. RecoverySpace is
an observation within the existing native recovery model, not an SDK operation or
C ABI change. Existing native/update/helper owners, 227 SDK operations / ABI2,
eight CyUI modules and minimal helper links remain. No dependency or target is
added. Production testing/Demo/Audio/Gallery remain OFF.

Read-only review derives required copy/retention/directory counts and rounded copy
allocation from the validated original/installed union. Unknown volume/capacity or
known insufficient caller-available bytes blocks helper confirmation. Native
execution ignores supplied space observations and recomputes them under exclusive
installation ownership. Initial headroom precedes recovery-work creation. It
includes remaining allocated copies, metadata/directory allowances and 64 MiB
metadata/spare; retained replacements and existing backups/work are already on disk.

All needed originals are copied with exclusive bounded flushed output and verified
before any installed target moves. A full pending/plan/target/backup scan repeats
after copying. A second check excludes the already-prepared copy payload before
commit. Every staged original is checked again before its destination moves;
original backups stay intact. Plan/version-bound initial/commit space receipts
retain counts, geometry, payload footprint and caller-space observations, with an
explicit copiesPrepared flag. Status distinguishes preparing/recovering/complete
and preparation-failed/recovery-needed according to actual moves by this attempt.
Pending ownership and final complete-baseline guards are retained.

This is not space reservation, guaranteed allocation, hostile-writer exclusion or
a crash-atomic directory swap. A failing initial check can have no new receipt;
reporting is best effort when storage is unavailable. Failed preparations remain
on disk for inspection; no automatic deletion or disk-space reclamation is added.
At this earlier milestone the minimal recovery dialog had no live progress/cancel
control; native cancellation was bounded to operation/copy/hash checks. The current
snapshot above adds controls; real failure/GUI acceptance remains pending rather
than inferred from source checks.

MSVC /Zs passes ten production/regression translation units. Sixty-seven static
assertions evaluate actual production policies: 16 new recovery-budget cases plus
21 prior installation/code cases and 30 HTTP/download/rate cases. New opt-in source
fixtures specify rounded copy/retention estimates, ignored supplied capacity,
all-copy staging before a locked first destination, intact targets/pending marker
and plan-bound initial/commit receipts. Their bodies are not linked or run. Two
ambiguous string/JSON comparisons in the new fixture were corrected before the
successful source check and production build.

Five pure in-memory Python packaging tests pass; syntax/data checks pass 44 Python /
17 JSON files. Build/source-data checks confirm 120 selected EN/FR labels, including
all five recovery additions, 227 SDK operations, the same modules and minimal
helper references. No native test project participates in the production solution.

Windows x64 production build succeeds for CyCode, cycode_cli and CyCodeUpdater,
with no compiler warnings. Read-only PE/COFF/version inspection confirms AMD64
PE32+ / 0.2.0. A fresh zero-process check precedes root executable replacement;
all three root/build SHA-256 values match. Production binaries remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,071,104 | `FD8EB5F66135A35F6B125AC6426E2F65CA988C99D285CC4D2675EDB4D0514CA4` |
| cycode_cli.exe | 3,925,504 | `0716475A80263B469088BEC2FD260066C48F53D85EBC3023DC5658F5DC8B9F3A` |
| CyCodeUpdater.exe | 408,064 | `DA9EFDF041D67294010DE75444F4956A01AF99BF781A2D5FC247636D2CC34490` |

No app, CLI, updater/recovery helper, SDK Runtime/client, language server, project
tool, GUI acceptance harness or native test fixture is launched. Actual low-space/
quota, copied/locked/changed-file failures, concurrency, native cancellation and
process/power interruption, recovery/restart dialogs, keyboard/theme/DPI, clean-
machine and Linux/macOS acceptance remain unverified. Automatic updates still
target Windows x64 portable distributions. No commit, push, tag, release,
publication or antivirus change is made. See [Recovery preparation](UpdateRecovery.md).

### Previous installation-space/outcome snapshot — 2026-11-05

Three connected milestones add allocation-aware installation headroom, truthful
failure/rollback outcomes and owned pending-marker removal shared with recovery.
UpdateBudget/UpdateInstall remain inside the existing native updater, with no
new target/dependency/CyUI module or SDK/plugin change (227 operations / ABI2).
The existing optional core target gains update_install_tests.cpp; production
configuration excludes native tests and keeps Demo/Audio/Gallery OFF, the same
eight CyUI modules and minimal helper links.

After ZIP/manifests/current-file validation, the first caller-space observation
precedes transaction creation/extraction. It charges rounded payload allocation,
per-file/directory/working metadata allowances and 64 MiB metadata/spare. A second
check before the pending marker/first original move excludes already-extracted
payload. Initial/commit receipts retain bounded numeric observations. Geometry
must be a supported power-of-two allocation unit; unknown observations stop.
This is not a reservation, exact filesystem model or recovery-copy budget.

An optional stable failure field supplements legacy failed outcomes without
changing format 1. EN/FR helper/history feedback distinguishes preparation, known
low-space, verified rollback and recovery-required cases; copy reports add the
code. Pre-mutation reporting failure cannot claim incomplete rollback. Once
replacement starts, ordinary rollback verifies every original presence/size/hash
and independent regular file, including untouched and originally absent paths.
Pending creation never overwrites a concurrent marker. Install/rollback/recovery
remove only a bounded independent opened marker with the exact expected bytes,
refusing changed/linked/busy files. Ancestor checks remain observations rather
than complete protection against hostile same-user directory races.

MSVC /Zs passes twelve affected production/regression translation units plus the
prior download-contract source. Fifty-one static assertions evaluate actual
production policy: 21 allocation/budget/failure-code assertions and 30 prior
HTTP/download/rate assertions. Opt-in fixture bodies specify changed/linked/busy
markers, typed history, preparation failure and complete-baseline rollback; those
bodies are neither linked nor run. No disk-fill/quota/fault injection is attempted.

A separate read-only Python call to existing Windows system APIs observes D: with
a 4096-byte allocation unit and 64-bit caller-available capacity. It generates no
native fixture and does not execute or validate the C++ installer. Real disk-full,
quota, handle/rename and interruption behavior still requires runtime acceptance.

Five pure in-memory Python packaging tests pass; source checks pass 44 Python /
17 JSON files. Build/data contracts confirm 114 selected EN/FR labels, four optional
installation failure codes, ten download issue codes, seven phases and unchanged
SDK/module/helper ownership. Tracked whitespace and 340 untracked publishable text
files pass.

Windows x64 production configuration/build succeeds for CyCode, cycode_cli and
CyCodeUpdater, tests OFF, with no compiler warnings. Read-only PE/COFF/version
inspection confirms AMD64 PE32+ / 0.2.0. A fresh zero-process check precedes root executable replacement; all root/build
SHA-256 values match.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,071,104 | `23BEEDB4ED88690C749097095006948225F9F512F7B55EE12B315FF67B177885` |
| cycode_cli.exe | 3,925,504 | `93E69E3920B3902FA68704373B8BABB2F66D99FA9B1A9455D1245720540062F2` |
| CyCodeUpdater.exe | 396,288 | `1BC562DA7D6BCF2E9D5885B26B58FA6BF9447988A729DF2B26B9DBFCB5D5B74E` |

Production root binaries remain ignored.

No app, CLI, updater/recovery helper, SDK Runtime/client, language server, project
tool, GUI acceptance harness or native test fixture is launched. Actual low-space/
quota/filesystem/concurrency, native helper/rollback/recovery/restart, EN/FR dialogs,
keyboard/theme/DPI, clean-machine and Linux/macOS acceptance remain unverified.
Automatic updating still targets Windows x64 portable packages. No commit, push,
tag, release, publication or antivirus change is made. See
[Installation checks](UpdateInstallation.md).

### Previous download-space/progress snapshot — 2026-11-05

Three connected milestones add caller-available download/staging headroom checks,
release-bound worker phases/counters and sampled transfer-only rate/ETA feedback.
UpdateBudget and UpdateProgress are headers within the existing native/update/UI
owners. No target, dependency, CyUI module, SDK operation or plugin ABI is added;
SDK ownership remains at 227. README update summaries are consolidated without
removing the detailed download/recovery/storage documentation.

The worker checks space before a new/resumed transfer, before creating a full
fallback directory, and before staging. Budget arithmetic uses remaining archive
bytes + helper size + 4 MiB catalogue + 64 KiB journals + 32 MiB spare. Windows reads
64-bit caller-available bytes, including quotas. Invalid/unknown observations stop;
known insufficiency has a distinct space category. Old files remain. This is not
preallocation, a reservation or a full extraction/installation/recovery guarantee;
other processes and allocation overhead can still cause later writes to fail.

Immutable target version/size bind each optional status object. Atomic counters
publish receiving/hash/staging/readiness/cancel/failure independently of any install
consent. UpdatesUI reads snapshots without per-frame filesystem/network probes.
The meter uses actual newly received attempt bytes, half-second sampling/smoothing,
three-second stale-data suppression, counter/clock reset and a one-day estimate
bound. It excludes retained prefixes and hash/staging/install time. Last observations
retain their target identity. Reports add numeric space/byte/phase/fallback data,
without URLs, credentials or raw exception text. Observations are not a transaction
snapshot or a durable transfer history.

MSVC /Zs passes twelve affected production/regression translation units. Thirty
assertions evaluate actual production policy: nineteen HTTP responses, nine
headroom/offset/size bounds and two multi-case rate/ETA contracts covering smoothing,
stalls, reset counters/clocks, non-receiving phases and excessive estimates. Opt-in
source fixtures also specify caller-space observation, invalid budgets and retained
files. Those fixture bodies are not linked or run; no low-disk/quota/write failure
or native GUI/transfer behavior is inferred from compiler evaluation.

Five pure in-memory Python packaging tests pass. Source checks pass 44 Python /
17 JSON files. Ninety-six literal/conditional Updates/storage/feedback labels have
EN/FR catalogue entries; ten distinct diagnostic codes and seven phase codes are
checked from source data. Existing production
configuration keeps testing/demo/
unused Audio/Gallery OFF, the same eight CyUI modules and minimal helper links.

Windows x64 production build succeeds for CyCode, cycode_cli and CyCodeUpdater
with tests OFF and no compiler warnings. Read-only PE/COFF/version-resource checks
confirm AMD64 PE32+ / 0.2.0 for all three. A fresh zero-process check precedes root
executable replacement; root/build SHA-256 values match. Production root binaries
remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,069,056 | `0E89209824A01A55AB0CBF80C5D9672FC55F628082798C3F47F1BE7E322E44B0` |
| cycode_cli.exe | 3,925,504 | `32625EEA607DDB3166B41990D7936751074598EB66520F814BEEE298FF14E4E1` |
| CyCodeUpdater.exe | 380,928 | `D1537671FDEEF547A59F0302F4143FD27C194ED47E886976895853B724A77DF7` |

Ignored evidence: runtime/update-space-final-syntax.log,
update-space-production.log, update-space-sources.log,
update-space-package-data.log, update-space-build-contracts.json,
update-space-pe-resources.json and update-space-executables.json. Runtime/data/
downloaded/build files remain excluded from source delivery.

No app, CLI, updater/recovery, SDK Runtime/client, language server, project tool,
GUI acceptance harness or native test fixture is launched. Real quota/low-space/
network/filesystem/cancellation, GUI/keyboard/theme/DPI, clean-machine and Linux/
macOS acceptance remain unverified. Full installation budgeting and space reservation
remain outside this milestone. No commit, push, tag, release, publication or
antivirus change is made. See [Download observations](UpdateDownloads.md).

### Previous explicit-download-retry snapshot — 2026-11-05

Three connected milestones add an explicit fresh/resume choice, native categorized
failure guidance and one quiet local inspection after an interrupted/failed attempt.
UpdateDownload now owns deterministic bounded checkpoint selection; fresh mode
returns before inspecting old storage, then transfer creates a new owned folder.
Existing metadata/payloads remain untouched, with the same lease/manifest/version/
HTTP/size/SHA-256/final-preparation guards. Extra retained folders can use space.
No new target, dependency, CyUI module, SDK operation or plugin ABI is introduced;
workspace SDK ownership stays at 227.

DownloadError carries access/network/response/storage/integrity/busy/installation/
other categories separately from technical text. UpdateFeedback supplies EN/FR
messages and remedies. Filesystem exceptions map to storage, and unclassified
failures remain other; cancellation is neutral. Technical details are collapsed.
The report adds attempted/requested-mode/current-category/observed-progress only,
without raw exceptions, credentials, asset URLs, headers or redirect queries.

A failed/cancelled transfer schedules one bounded local observation while keeping
its original result. That inspection never starts a release check/transfer or
restores proposal/installation consent; a new same-version candidate differing
from the current known release digest is discarded. Inspection failure/cancellation
has separate feedback. Closing/smoke/test-session guards prevent new follow-up work.
Successful preparations keep their already verified candidate without this extra
inspection. Existing startup/manual refresh behavior remains.

MSVC /Zs passes twelve affected production/regression translation units. Existing
nineteen assertions still evaluate the actual constexpr HTTP response policy in the
compiler. Opt-in download sources specify most-advanced/exact selection, retained
bytes/metadata, fresh noninspection, cancelled/invalid modes and categorized range
rejection. GUI sources inject completed futures to specify quiet refresh, retained
feedback, replaced digest and failed/cancelled inspection behavior. These native
fixture bodies are not linked or executed; compiler success is not runtime proof.

Five pure in-memory Python packaging tests pass. Source checks pass 44 Python and
17 JSON files. Seventy-four literal/conditional Updates/storage/feedback labels
have EN/FR catalogue entries; nine distinct diagnostic codes include the neutral
none state. Tracked whitespace and 335 untracked publishable text files pass. The existing production configuration keeps BUILD_TESTING/demo/unused
Audio/Gallery OFF, with the same eight selected CyUI modules and minimal helper
references to shared files/lease/updates plus ZERO_CHECK.

Windows x64 production build succeeds for CyCode, cycode_cli and CyCodeUpdater
with tests OFF and no compiler warnings. Read-only PE/COFF/version-resource checks
confirm AMD64 PE32+ / 0.2.0 for all three. A fresh zero-process observation precedes
root executable replacement; all root/build SHA-256 values match. Root production
binaries remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,059,840 | `CBBD2D1D5ECD324688AAA5AF7CDCC24331EDCF2C19AD858DC4A6DD2E2D1E675D` |
| cycode_cli.exe | 3,925,504 | `DC2428D154F75DF36A7384B63959DF3F8E0C8A285B8B07B268E6C7527CA0B868` |
| CyCodeUpdater.exe | 380,928 | `3C6171C088ACD3560565BEB172C597140191B13A889EE48CAA662D4C4FB7C88F` |

Ignored evidence: runtime/update-retry-final-syntax.log,
update-retry-production.log, update-retry-sources.log,
update-retry-package-data.log, update-retry-build-contracts.json,
update-retry-pe-resources.json and update-retry-executables.json.

No application, CLI, updater/recovery helper, SDK Runtime/client, server, project
tool or native test fixture is launched. Real HTTP/private access/206 behavior,
filesystem locks/interruptions, GUI/keyboard/theme/DPI, clean-machine and Linux/
macOS acceptance remain unverified. No commit, push, tag, release, publication or
antivirus change is made. See [Download retry](UpdateDownloads.md).

### Previous resumable-download snapshot — 2026-11-05

Three connected milestones retain interrupted transfer bytes with exact asset
checkpoints, validate HTTP ranges/fallback without truncating old files, and expose
bounded incomplete observations in the existing Updates view. UpdateDownload and
UpdateRange share policy with UpdateTransfer/UpdateCache. No target, dependency,
CyUI module, SDK operation or plugin ABI is added; SDK ownership remains at 227.

Fresh installed-manifest/version/pending guards, shared installation/cache leases
and an exclusive per-copy download lease precede transfer. Checkpoints bind root,
version/platform/name, numeric asset API identity, size and GitHub digest; they
contain no tokens, redirect URLs or signed queries. The private native writer
checks handle type/link count/size, prevents competing writers/deletion and appends
without truncation. Range response validation precedes consuming any payload.
A full response ignoring a range causes one fresh-folder transfer, retaining the
old partial. Complete-size/SHA-256 checks precede normal prepared verification.
Digest-rejected bytes remain on disk but are excluded from subsequent resume.
A changed/incomplete staged helper similarly rejects the checkpoint for fresh retry;
unknown files are retained and never overwritten.

Read-only discovery retains at most twelve partial summaries within existing
128-entry bounds, independently of verified install candidates. Unknown, foreign,
rejected, ambiguous, special/linked or oversized files remain protected. Explicit
retry needs the current in-memory release binding; startup never resumes a network
transfer or installation automatically. Cache maintenance retains partial data.
Old helper/catalogue state is never blindly overwritten. Interrupted transfer
flush is best effort and power-loss durability is not asserted.

MSVC /Zs passes twelve distinct affected production/regression sources across
focused passes. Nineteen static assertions evaluate the actual production constexpr
HTTP response policy during compilation: accepted full/partial responses, ignored
Range fallback, offsets/ends/totals, duplicate/malformed range data, encoding,
length/overflow/status and size bounds. These compile-time assertions execute
without a native process. Additional native fixture bodies specify asset identity,
readonly metadata observation, unknown/foreign/rejected records, limits and
interrupted staging; those bodies are not linked or run. Real WinHTTP behavior
and filesystem timing are not inferred from compiler evaluation.

Five pure in-memory Python packaging tests pass. Source/data checks pass 44 Python
and 17 JSON files. Thirty-eight literal/conditional Updates labels have EN/FR
catalogue entries. Tracked whitespace and 334 untracked publishable text
files pass. Production configuration keeps BUILD_TESTING/demo/unused
Audio/Gallery OFF, the same eight CyUI modules and minimal helper references.

Windows x64 production configure/build succeeds for CyCode, cycode_cli and
CyCodeUpdater with testing OFF. A focused final rebuild also succeeds after
staging-retry and explicit ASCII conversion fixes, without compiler warnings.
Read-only PE/COFF/version-resource inspection confirms AMD64 PE32+ / 0.2.0 for all
three. A fresh zero-process check precedes root executable replacement; all root
and build SHA-256 values match. Root production binaries remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,052,672 | `CBDDA3548AB0C33D9ED24D044EFB440EA2E5471A91A3C710B904DA40F646E18E` |
| cycode_cli.exe | 3,925,504 | `F1BDA76D2CEF0DC3C1A6A85865C80C9AA105DE568068C6042013DB9561055C62` |
| CyCodeUpdater.exe | 380,416 | `61925AD6390942FF20809B1235374993BCA6BD41524797FDF995861906E2B8CA` |

Ignored evidence: runtime/update-resume-syntax.log,
update-resume-final-syntax.log, update-resume-staging-syntax.log,
update-resume-configure.log, update-resume-production.log,
update-resume-final-production.log, update-resume-sources.log,
update-resume-package-data.log, update-resume-build-contracts.json,
update-resume-pe-resources.json and update-resume-executables.json. Runtime/data/
downloaded/build files are excluded from source delivery.

No application, CLI, helper/recovery, SDK Runtime/client, language server, project
tool or native test fixture is launched. Real private GitHub/network interruption,
206/200 header behavior, native locking/cancellation/recovery, GUI/theme/DPI/keyboard,
clean-machine and Linux/macOS acceptance remain unverified. Publisher signing,
automatic Linux/macOS updating, legacy/incomplete cache cleanup, permanent pruning
and power-loss guarantees remain outside this milestone. No commit, push, tag,
release, publication or antivirus change is performed. See
[Download resumption](UpdateDownloads.md).

### Previous reversible update-storage snapshot — 2026-11-05

Three connected milestones add bounded explicit storage inspection, acknowledged
retirement of obsolete owned download payloads and receipt-backed restoration.
UpdateStorage joins the existing cycode_updates owner and UpdateStorageUI joins
the desktop. Staging decoding/outcome policy and non-overwriting moves are shared
with existing update/recovery code. No dependency, target, CyUI module, SDK operation
or plugin ABI is added; the workspace SDK contract remains unchanged at 227.

New prepared metadata format 2 records exact owned payload hashes/sizes. Candidates
must be strictly older than both running/installed versions, with no unknown files,
pending update, unsafe/special/hard-linked/modified payload or active outcome.
Legacy/current/newer and incomplete entries remain protected. Inspection is manual,
read-only and asynchronous, with 128 entry/eight-per-kind/512 MiB payload budgets.
Actual snapshots and budget notices avoid per-frame scans or completeness claims.

Maintenance takes shared installation/exclusive cache ownership and repeats the
selected review, including manifest and metadata/payload state. Downloads/handoff/
helpers/recovery share cache leases. Moves retain immutable receipts and atomic
status baselines; source metadata/history and installation recovery backups remain.
Restoration validates both payload locations and refuses stale/conflicting review.
Partial restores are resumable without trusting moved-file counters. There is no
permanent deletion, automatic cleanup or space-reclamation claim. Cache retirement
continues to occupy disk space. No cache operation is executed during verification.

MSVC /Zs passes thirteen distinct affected production/regression translation units,
including focused final passes. Opt-in core sources specify read-only inspection,
old/current/legacy/unknown protection, busy cache, changed payload/manifest/pending
state, cancellation, reversible moves, stale receipts, destination conflicts,
partial restore, retained metadata/backups/user files and repeated-action refusal.
GUI fixture sources assert smoke/test-session action guards. These bodies are not
linked or run; source compilation does not establish native runtime assertions.

Five Python packaging tests pass using only in-memory ZIP/JSON/hash/PE-header data.
Source/data checks pass 44 Python / 17 JSON files. Forty-eight literal/conditional
update/storage labels have EN/FR catalogue data. Tracked whitespace and 329
untracked publishable text files pass. Production CMake keeps BUILD_TESTING/demo/
unused Audio/Gallery OFF, with the same eight selected CyUI modules. Configured
helper references remain shared files/lease/update libraries plus ZERO_CHECK.

Windows x64 production configure/build succeeds for CyCode, cycode_cli and
CyCodeUpdater. Read-only PE/COFF/version resources confirm AMD64 PE32+ / 0.2.0 for
all three binaries. A fresh zero-process check precedes root replacement; root/build
SHA-256 values match. Root production executables remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 17,015,808 | `CF5C35E9F90FD7100B70F553880A170EB95F77AA0A1BDAC94C3F00E53E06336F` |
| cycode_cli.exe | 3,925,504 | `17EE02B82CBBEA42A960C165242697071CE58276DB04F388BB6978167C30DA77` |
| CyCodeUpdater.exe | 380,416 | `003BA2B3FEB1739694405AC6820CD0A97B18564BA197B01380E3F427D9A7E569` |

The application, CLI, helper/recovery, native fixtures, SDK Runtime/client, servers
and project tools are not launched. Real cache moves/lease timing/cancellation,
GUI/theme/DPI/keyboard/clean-machine and Linux/macOS acceptance remain unverified.
Permanent pruning, incomplete/legacy cache cleanup and scan pagination remain.
No commit, push, tag, release, archive publication or antivirus change is performed.

Ignored evidence: runtime/update-storage-syntax.log,
update-storage-contracts-syntax.log, update-storage-final-syntax.log,
update-storage-configure.log, update-storage-production.log,
update-storage-sources.log, update-storage-package-data.log,
update-storage-locales.log, update-storage-build-contracts.json,
update-storage-pe-resources.json, update-storage-executables.json and
update-storage-whitespace.log. See [Update storage](UpdateStorage.md).

### Previous guided update-recovery snapshot — 2026-11-05

Three connected milestones add immutable recovery preimages for new format-2
transactions, guarded/resumable restoration and a standalone EN/FR helper flow.
The existing cycode_updates target shares one native manifest/union validator
between install/recovery. CyCodeUpdater adds an OS-dialog adapter reading the
existing application catalogue/preferences; it does not acquire SDL/ImGui/SDK
links. No new executable target, dependency, CyUI module, workspace SDK operation
or plugin ABI is added. The SDK contract stays unchanged at 227 operations.

Before original moves, the update saves exact before/after manifest bytes, bounded
original-presence/replacement records, a SHA-256-bound pending marker and bilingual
RECOVERY.txt. Shared atomic text writes replace direct journal truncation. Ordinary
exception rollback retains its existing owner. Guided recovery reviews full target/
backup states, refuses unknown/modified/missing/unsafe data and legacy journals,
then requires explicit native confirmation defaulting to No. Exclusive installation
ownership and an identical fresh review precede mutation; no other process is killed.

Original backups are copied through exclusive bounded/flushed outputs and retained.
Known replacements move into a separate recovery work directory. Originally absent
files return to absence; package manifest restoration is last. Non-overwriting moves
and per-file rechecks preserve concurrent changes. A final complete baseline scan
with the same pending/plan binding is required before clearing the startup guard.
Partial restorations remain resumable through a new review. A second explicit
question controls restart; executable/manifest checks and a shared installation
lease precede CreateProcess. Failed restart after complete recovery is described
separately. No actual helper/recovery/restart is executed in this verification.

MSVC /Zs passes twelve distinct affected production/regression translation units,
with final focused manifest and dialog checks. Existing opt-in core fixtures now
source-specify a plan produced by ordinary-failure rollback, read-only preview,
known-new-file removal, absent-original restoration, altered plans, cancelled/stale
actions, changed destination/backup rejection, instance exclusion, partial recovery,
retained backups/user data, repeated recovery and legacy refusal. These bodies are
not linked/run; source checking does not establish their runtime assertions.

Five executed Python packaging tests use in-memory ZIP/JSON/hash/PE-header data
only. Source/data verification passes 44 Python / 17 JSON files. Forty-two literal
update/recovery labels, including conditional recovery failures, have EN/FR data.
Tracked whitespace and 324 untracked publishable text files pass. CMake data shows
BUILD_TESTING/demo/unused Audio/Gallery OFF and the existing eight CyUI modules.
The helper references only shared files/lease/update libraries and CMake ZERO_CHECK.

Windows x64 production configuration and CyCode/CLI/helper builds succeed. Read-only
PE/COFF/resources confirm AMD64 PE32+ / version 0.2.0 for all three production files.
A fresh zero-process check precedes root replacement; root/build SHA-256 values
match. Root production binaries remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 16,906,752 | `6DA799B5207CE79D5BEC4C4AFE58412374C15FAA1D3180629C61A7796639D8EA` |
| cycode_cli.exe | 3,925,504 | `5EF03184AA575804E507686FCDCF70AEF5DBB3AD35A3A3DFE2A5519D29D2BADB` |
| CyCodeUpdater.exe | 380,928 | `959BEB958CE4523FA6F062BFC3A14821DF0EF9E0D5D5E32BDB1753E391420F92` |

The IDE, CLI, updater/recovery helper, native fixtures, SDK Runtime/client, servers
and project tools are not launched. Runtime crash/filesystem/restore/lease/GUI,
EN/FR dialogs, theme/DPI/clean-machine acceptance and Linux/macOS builds remain
unverified. Power-loss durability is not guaranteed. Unattended recovery, legacy
journal recovery, cache cleanup and automatic Linux/macOS installation remain.
No commit, push, tag, release or package publication is performed.

Ignored evidence: runtime/update-recovery-syntax.log,
update-recovery-contracts-syntax.log, update-recovery-final-syntax.log,
update-recovery-dialog-syntax.log, update-recovery-configure.log,
update-recovery-production.log, update-recovery-sources.log,
update-recovery-package-data.log, update-recovery-locales.log,
update-recovery-build-contracts.json, update-recovery-pe-resources.json,
update-recovery-executables.json and update-recovery-whitespace.log. See [Update recovery](UpdateRecovery.md).

### Previous update cache/outcome snapshot — 2026-11-05

Three follow-up milestones add bounded asynchronous restart discovery of completed
update downloads, persistent helper outcomes and clearer cancellation/retry states.
UpdateCache reuses the installation owner and atomic text writer in existing
cycode_updates; no SDK operation, plugin ABI, external dependency, CyUI module or
executable target is added. The SDK contract remains unchanged at 227 operations.

Prepared metadata is installation/version/platform bound. Archive SHA-256 and
current manifest-owned staged/installed helper sizes/hashes are rechecked for
new downloads, reuse and launch. Ordinary single-link files, safe ancestors,
newer running/installed versions and absence of a pending installation are
required. Scanning is read-only, cancellable per directory/hash chunk and bounded
to 128 entries, four candidate verifications, 512 MiB of archive hashing and twelve
outcomes. Streaming hash limits enforce those byte budgets even if an external writer grows
a file during hashing. Budget/rejection notices avoid claiming a complete scan. No per-frame
filesystem scan/hash is introduced.

No installation/quit consent is restored. Startup preferences and skipped versions
also govern cached proposals. A manual GitHub check retains verified downloads;
a replaced digest invalidates its old candidate. Cancelled checks never report
up to date. Handoff failure keeps the UI open and clears the candidate.
The helper records waiting/installed/failed/restart-failed outcomes with an atomic
disk baseline; reporting failure cannot turn successful installation into failure.
Waiting records remain explicitly ambiguous after interruption. Clipboard reports
contain local version/status/path/hash metadata, no credential/environment/error-
file read. Transaction journals, pending guards and retained backups keep their
existing ownership; automatic crash recovery/cache cleanup remain unimplemented.

MSVC /Zs passes thirteen distinct affected production/regression translation units,
plus final focused presentation and streaming-byte-budget passes. Source-only fixtures specify restart
rediscovery, failure retry/history, cancellation, altered helpers/archives, foreign
metadata, pending markers, outside staging paths, retained candidates and replaced
release digests. No fixture is linked or run. Five executed Python tests exercise
only in-memory release/archive/PE-header data, without writing or running EXEs.
Source/data checks pass 44 Python and 17 JSON files; 39 update view labels/notice
IDs have EN/FR data. Tracked whitespace and 316 untracked publishable text files
pass. Configured project data confirms BUILD_TESTING/demo/unused Audio/Gallery OFF,
the existing eight selected CyUI modules, and helper references limited to the
shared files/lease/update libraries plus CMake's generated ZERO_CHECK target.

Windows x64 production configuration/build succeeds for CyCode, cycode_cli and
CyCodeUpdater, including streaming bounds and final wrapped history presentation.
Read-only PE/COFF and Windows version-resource checks confirm AMD64 PE32+ / 0.2.0
for all three files; no executable is run for this inspection. A fresh zero-process
check precedes replacing the root production executables. Root/build SHA-256 values
match; all three root binaries remain ignored.

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 16,905,216 | `C1CFF4176954E54DEB2883D676E489343E1FAD8D0B9ABD6776A0E59F247CA260` |
| cycode_cli.exe | 3,925,504 | `D923E4980715936F567EAD1FF6E0C77E70834DAE04C87D3AF00FDE167F01DE0A` |
| CyCodeUpdater.exe | 293,888 | `22B995E80A62B22D7C07E3197EC44E134D23F9EF1AE2EDFDADA5B6C23C71F2B2` |

No IDE, CLI, updater, native test, SDK Runtime/client, language server or project
tool is launched. Runtime cache/helper/outcome/restart/filesystem timing, HTTP and
private access, GUI themes/densities/DPI, clean-machine and Linux/macOS acceptance
remain unverified. Compilation and data checks do not establish those behaviors.
No commit, push, package publication, tag or release is performed.

Ignored evidence: runtime/update-cache-syntax.log, update-cache-final-syntax.log,
update-cache-delivery-syntax.log, update-cache-bounds-syntax.log, update-cache-configure.log,
update-cache-production.log, update-cache-production-final.log,
update-cache-production-delivery.log, update-cache-wrap-syntax.log,
update-cache-pe-resources.json, update-cache-executables.json,
update-cache-build-contracts.json,
update-cache-package-data.log, update-cache-sources.log,
update-cache-locales.log and update-cache-whitespace.log.

### Previous GitHub application-update snapshot — 2026-11-05

Three connected unreleased milestones add startup stable-release discovery and
EN/FR proposals/preferences; verified download and explicit post-close portable
replacement/restart; and matching release authoring without executing the CLI.
Native installation services are separate from the workspace Engine/SDK, using
small cycode_updates and shared cycode_native_lease libraries. The production
CyCodeUpdater links file/lease/update code and system libraries, without IDE/SDL/
ImGui/SDK references. Existing core consumers reuse the factored lease target.
No workspace tool, plugin permission, C ABI or CyUI module is added: 227 SDK
operations remain. See [Application updates](Updates.md) for protocol and limits.

The desktop checks asynchronously once after startup, offers later/skip/manual
controls, and separates download consent from installation consent. The existing
save/discard/cancel close flow owns document handling. Cancelling close disarms the
install intent; launch failure keeps the UI open. A shared installation lease lets
multiple GUI/service instances run, while the helper waits for exclusive access
without terminating them. Development/legacy copies can inspect releases but are
not replaced in place. Private access uses environment credentials sent only to
the fixed repository API; they are not persisted, logged or passed in argv.

GitHub digest and byte-count verification precede staging; helper/package bindings
are checked again on handoff. Stored ZIP validation, exact managed manifests,
path/type/hash/size checks and source rechecks precede original-file moves. Hashing
is bounded even if an external writer grows a file. Rollback tracking reserves
pointer storage before mutation so recording a completed move does not allocate.
Ordinary failures attempt reverse restoration; incomplete recovery retains the
pending marker, journal and backup. Successful backups remain. This is not a
crash/power-loss atomic swap; automatic crash recovery and cache cleanup remain.
Advisory installation mode is cached in the UI rather than reparsing the manifest
per frame. Update network work retains the main loop's normal idle wait; no
performance measurement is claimed.

MSVC /Zs passes 14 distinct affected production/regression translation units,
with final focused guard, rollback, presentation, hash-bound and delivery passes.
No native fixture is linked or run. Existing core/module fixture sources specify
release/version/digest/path/platform rejection, locked-file rollback, user-file
retention, repeated-version refusal, lease exclusion, ignored/manual proposals,
test-session I/O guards and cancelled install intent. Five executed Python tests
use in-memory ZIP/JSON/hash/PE-header data only, covering exact manifest bytes,
stored compression, reproducibility, compatibility and invalid/protected paths.
No fake EXE fixture file is written or launched. The existing CI matrix gains
these data-only tests; no remote workflow is run.

Windows x64 production configuration and CyCode, cycode_cli and CyCodeUpdater
builds succeed, including final guard/performance refinements. BUILD_TESTING,
CYUI_BUILD_DEMO and unused Audio/Gallery remain OFF. Existing selected CyUI modules
remain CodeEditor, Diff, Commands, Diagnostics, DocumentViews, Inspector, Images
and Assets with automatic dependencies. Read-only PE/COFF checks confirm AMD64
PE32+ executables and version 0.2.0 resources for all three production files;
the new package authoring code reads resources through system APIs, not an EXE
process. Release packaging now requires clean source; no archive or remote release
is published from this dirty development tree.

The actual installed SDK manifest loader and all 227 Draft 2020-12 operation
schemas still pass pure bridge/data checks. SDK Runtime/native client are not
imported or run. Source syntax/data passes 44 Python / 17 JSON files. All 23 update
view source labels, including adjacent C++ literals/conditional progress, have
EN/FR catalogue data. Tracked whitespace and 315 untracked publishable text files
pass. Production helper/CLI binaries are now ignored at the root alongside CyCode.

A fresh process check found zero CyCode/CLI/updater instances before replacing all
three root executables. Root/build SHA-256 values match:

| File | Bytes | SHA-256 |
|---|---:|---|
| CyCode.exe | 16,847,360 | `8304C655F1C75A1B43B499B396CA6F2461D9D2E93FC32104C833B5A49E999C9D` |
| cycode_cli.exe | 3,925,504 | `EAF60C98A0F5407C92CCF25608136A73252AAD5ACDA3CEFA3906D7037DD2E854` |
| CyCodeUpdater.exe | 270,848 | `FD69B8BD4651E2EFC606635449C7056E6AF05931AC2154A7A4D0C0BC07D37662` |

Ignored evidence: runtime/updates-configure.log, updates-final-syntax.log,
updates-final-guards-syntax.log, updates-rollback-syntax.log,
updates-presentation-syntax.log, updates-hash-bounds-syntax.log,
updates-delivery-syntax.log, updates-production.log, updates-production-final.log,
updates-production-delivery.log, updates-package-data-tests.log,
updates-sdk-contracts.log, updates-pe-resources.log, updates-locale-data.log,
updates-executables.json and updates-whitespace.log.

The IDE, CLI, update helper, SDK Runtime/native client, servers, debugger, project
tools and native fixtures were not launched. Actual WinHTTP/private-release access,
download/cancellation/helper/restart, filesystem/rollback/multi-instance timing,
GUI/themes/DPI/Unicode and clean-machine acceptance remain pending under the
Kaspersky suspension. The connected GitHub service returned 404 for repository
metadata, so live authenticated access is not claimed. Automatic updates currently
target Windows x64 portable packages; other platforms offer the release browser
and remain unverified. No commit, push, tag or release was created.

### Earlier document-occurrence snapshot — 2026-11-05

Three connected milestones (unreleased) add actual documentHighlight provider
queries and normalized Text/Read/Write ranges; a debounced independent CodeEditor
outline model; and a dockable kind-filtered inspector with cyclic navigation and
preflighted multi-selection. All are backed by the native language service, also
exposed as language_document_highlights / language.documentHighlights through
SDK/MCP/ABI2 (227 SDK operations). Source identity/revision, backend epoch and
UTF-16 boundaries are guarded. Unrelated edits remain acceptable; text-kind results
are not claimed to be exhaustive semantic references. See
[Document occurrences](Occurrences.md) for bounds and precise interaction scope.

The configured backend has one glyph annotation slot. Independent unfilled host
outlines avoid overwriting diagnostics or plugin/search annotations and leave
syntax foregrounds intact. The adapter reuses native visual/document/screen
coordinates and CodePoint widths, with bounded cached glyph segments and visible
row drawing. EditorTextMap shares UTF-16/glyph conversion with diagnostics. The
inspector adapts button rows to available width; clear suppresses pending replies
until the context changes or an explicit highlight retries. Existing find/lexical
shortcuts remain; Rider adds Ctrl+Shift+F7. Selection validates every range before
one SetSelections, refusing incomplete/empty/overlapping/over-128 results without
source edits or a new Undo owner. No new library copy, dependency, CyUI module,
C ABI layout or executable/test target is added.

MSVC /Zs passes 17 distinct affected production/regression translation units over
the initial twelve-source and five-fixture passes plus focused final geometry,
annotation/layout and source-lifetime refinements. No fixture is linked or run.
Regression sources specify malformed/kind/duplicate/Unicode/budget cases,
masked cyclic navigation, selection atomicity/source/Undo preservation, independent
annotation geometry, native tab/wrap metrics, capability negotiation, source edits/
close/replacement/backend disable, unrelated edits, unsupported providers,
current-caret guards and clear-during-request/suppression lifetime.

Actual installed SDK load_manifest and every Draft 2020-12 input/output schema
pass for 227 operations. Pure data/AST checks cover result provenance, kinds and
bounds, caller guards, malformed forms, status capability, unchanged permission-free
reads, exact native forwarding and EN/FR labels, alongside prior contract suites.
SDK Runtime and native client are not imported or run. Source syntax/data checks
pass 42 Python / 17 JSON files. Whitespace checks include 303 untracked publishable
text files and tracked git diff --check.

Windows x64 production configuration and CyCode/cycode_cli builds succeed, including
the final narrow-panel/suppression refinements. BUILD_TESTING, CYUI_BUILD_DEMO and
unused Audio/Gallery remain OFF. Existing CyUI modules remain CodeEditor, Diff,
Commands, Diagnostics, DocumentViews, Inspector, Images and Assets with automatic
dependencies. Root CyCode.exe is 16,764,928 bytes, SHA-256
`A6C3F601C38D76C81FBE7AD96E9743BCDA1CE2F1D19A3D978E93E8A650A8A855`.
A fresh Get-Process check found zero CyCode instances before replacement; root and
build hashes match. No application was started, closed or terminated.

Ignored evidence: runtime/occurrences-syntax.log, occurrences-regression-syntax.log,
occurrences-final-syntax.log, occurrences-geometry-syntax.log,
occurrences-layer-syntax.log, occurrences-layout-syntax.log,
occurrences-contracts.log, occurrences-configure.log, occurrences-production.log,
occurrences-production-final.log, occurrences-executable.json and
occurrences-whitespace.log.

Actual server/index/SDK/plugin execution, rendering and timing, keyboard/focus,
wrapping/folding/scrolling, Unicode/Undo gestures, multiple themes/densities/DPI/
windows and Linux/macOS acceptance remain pending under the Kaspersky suspension.
The IDE, CLI, SDK Runtime, language servers, project tools, debugger and native
fixture/test executables were not launched. No performance benchmark, commit,
push or release was performed.

### Earlier source-navigation snapshot — 2026-11-05

Three source-navigation milestones (unreleased, 2026-11-05) add declaration,
type definition and implementation requests/commands; share bounded native
Location/LocationLink validation and precise source ownership with existing
definition/references; and provide cached result filtering, cyclic keyboard
selection/reveal, copy, stale inspection and refresh at the active caret.
The three new methods check actual advertised server capabilities, also exposed
in status. All five reports include source identity/revision/backend/epoch,
method/position, fullRange and optional originRange, invalid/outside/truncated
counts. Selection/extent/origin ranges are validated; same-source targets and
origins fit the live UTF-16 buffer. Other-file target positions remain index
observations. See [Source navigation](SourceNavigation.md) for bounds, shortcuts,
source access policy, precise versus advisory context and remaining acceptance.

SDK/MCP language_declaration/type_definition/implementation and unchanged ABI2
JSON exports share the native owner (226 SDK operations). No dependency, CyUI
module, C ABI, process/edit/Undo owner or executable/test target is introduced.
NavigationLocations and NavigationUI join the existing core/UI targets; regression
sources join existing opt-in targets. Ordinary document edit/close/reload and
completion paths retain completed observations for the stale-context guard;
workspace/resource changes may still clear them. Single-result activation keeps
the active-caret check and avoids using borrowed results after source opening.
Capability checks borrow server/method data rather than copying diagnostics every
frame, and the immutable command-capability map is built once. No performance
benchmark has been run.

MSVC /Zs passes 16 distinct affected production/regression translation units over
the initial fourteen-source pass and focused six/three-source refinements. Final
status and retention passes recheck NavigationUI/CommandUI/Application and module
fixtures after copy-elimination and document-lifecycle view changes. No fixture
is linked or run. Sources specify Location/Link/null/single/array responses,
duplicate ordering, malformed/Unicode origin and extent validation, budgets,
filter/cache/cyclic selection, profile bindings, capability negotiation, caller
identity/epoch/types, unrelated edits, edit/close/replacement/disable, unsupported
providers, stale UI tickets and retained completed observations.

The actual installed SDK load_manifest and every Draft 2020-12 input/output schema
pass for 226 operations. Pure data/AST checks cover all five navigation forms,
per-method output identity, strict provenance/ranges, optional caller guards,
budgets/invalid forms, permission-free reads, exact native facade forwarding and
EN/FR labels, alongside the prior shared-output/symbol contracts. SDK Runtime and
native client are not imported or run. Source syntax/data checks pass 42 Python /
17 JSON files. Whitespace checks include 294 untracked publishable text files.

Windows x64 production configuration and CyCode/cycode_cli builds succeed with
BUILD_TESTING=OFF, CYUI_BUILD_DEMO=OFF and unused Audio/Gallery OFF. Final builds
include the borrowed-status and retained-observation refinements. Existing CyUI
modules remain CodeEditor, Diff, Commands, Diagnostics, DocumentViews, Inspector,
Images and Assets, with their unchanged automatic dependencies. Root CyCode.exe
is 16,675,328 bytes, SHA-256
`CA105A94BD1111DFFBDC1E90E7C8B4AD54A8953B220E807C17EB211A39BC9276`.
A fresh Get-Process check found zero CyCode instances before replacement; root and
build hashes match. No application was started, closed or terminated.

Ignored evidence: runtime/navigation-variants-syntax.log,
navigation-variants-regression-syntax.log, navigation-variants-final-syntax.log,
navigation-variants-status-syntax.log, navigation-variants-retention-syntax.log,
navigation-variants-contracts.log, navigation-variants-configure.log,
navigation-variants-production.log, navigation-variants-production-final.log,
navigation-variants-production-retention.log, navigation-variants-executable.json
and navigation-variants-whitespace.log.

Actual backend/index/parser/SDK/plugin execution, keyboard/focus/scroll/Unicode,
themes/DPI/docking/multi-window and Linux/macOS acceptance remain pending under
the Kaspersky native-test suspension. The IDE, CLI, SDK Runtime, language servers,
project/compiler-tool acceptance, debugger and native fixture/test executables
were not launched. No commit, push or release.

### Earlier deferred-symbol snapshot — 2026-11-05

Three connected deferred-symbol milestones (unreleased, 2026-11-05) add native
on-demand workspaceSymbol/resolve through issued bounded sessions/cache, palette
progress/selection/query isolation and explicit same-query refresh, and the shared
SDK/MCP language_symbol_resolve / ABI2 language.symbolResolve operation. Complete
symbol rows retain their shape; URI-only entries have scoped path/metadata and an
issued resolveIndex/session without fabricated ranges. Native pre/post workspace
edit/lifecycle/observed-monitor/backend guards, source access checks and original
name/kind/URI checks reject obsolete or invalid destinations. Only the advertised
lazy range is adopted. The SDK now exposes 223 operations. No dependency, CyUI
module, C ABI, process/edit/Undo owner or executable/test target is added. See
[Symbol navigation](SymbolNavigation.md) for cache budgets/expiry and the remaining
index-observation/filesystem/real-server limits.

MSVC /Zs passes 11 distinct affected production/regression translation units over
the initial eight-source and subsequent focused passes. Final seven-source and
three-source ticket refinements recheck the changed catalogue/UI/lifecycle/model
fixtures without linking or running them. Sources specify capability negotiation,
opaque-data preservation, duplicate/malformed/deferred ranges, source filtering,
issued/unissued/evicted indices, oversized raw data, stable/cache replies,
edit/close/disable during resolution, unsupported providers, changed/missing URI
ranges and late query/selection/future errors. The new fixture's handshake/count
files live under ignored .cycode so they do not invalidate its observed-filesystem
guard. TTL/timing and those assertions remain unexecuted.

The actual installed SDK load_manifest and every Draft 2020-12 input/output schema
pass for 223 operations, plus complete/pending symbol forms, conditional session
requirements, strict document/resolve output shapes, bounds/invalid/control cases,
status capability, permission-free read classification, exact native facade
forwarding and EN/FR labels. Only loader/schemas and pure AST/data are evaluated;
SDK Runtime/native client is not imported or run. Source checks pass 42 Python /
17 JSON files; whitespace checks include 289 untracked publishable text files.

Windows x64 production configuration and CyCode/cycode_cli builds succeed with
BUILD_TESTING=OFF, CYUI_BUILD_DEMO=OFF and unused Audio/Gallery OFF. The final
incremental build includes the last SemanticUI ticket-exception refinement.
Selected modules remain CodeEditor, Diff, Commands, Diagnostics, DocumentViews,
Inspector, Images and Assets (automatic dependencies unchanged). Root CyCode.exe
is 16,639,488 bytes, SHA-256
`06AB95C7BC0D58F2066C8FC611CE31BF76098AF2CE6AD494C6B44896DB9D2712`.
A fresh Get-Process check found zero CyCode instances before replacement; root and
build hashes match. No application was started, closed or terminated.

Ignored evidence: runtime/symbol-resolve-syntax.log,
symbol-resolve-regression-syntax.log, symbol-resolve-final-syntax.log,
symbol-resolve-ticket-syntax.log, symbol-resolve-contracts.log,
symbol-resolve-configure.log, symbol-resolve-production.log,
symbol-resolve-production-final.log, symbol-resolve-executable.json and
symbol-resolve-whitespace.log.

Real language-server/provider/cache/TTL/timing, keyboard/focus/Unicode navigation,
GUI themes/DPI/docking/multi-window, MCP/plugin execution and Linux/macOS acceptance
remain pending under the Kaspersky native-test suspension. CyCode, the CLI, SDK
Runtime, language servers, compiler/project-tool acceptance, debugger and native
fixture/test executables were not launched. No commit, push or release.

### Earlier hierarchical-symbol snapshot — 2026-11-05

Three symbol-navigation milestones (unreleased, 2026-11-05) preserve bounded
server hierarchy/extents/deprecation, add the dockable Structure view and expose
per-server palette search across built-in/contributed backends. Native document
identity/revision and backend epoch guards reject obsolete replies without
rejecting document structure for unrelated edits. UI request tickets, cached
order/filter models, sparse UTF-16 bounds and existing source/history navigation
remain shared with the native/SDK/ABI2 services. Existing modules, dependencies,
process/Undo owners, C ABI and the 222-operation count stay unchanged. See
[Symbol navigation](SymbolNavigation.md) for bounds, flat-response compatibility,
view persistence and remaining URI-only workspace-symbol resolution work.

MSVC /Zs passes 13 affected core/model/UI/fixture sources; a final four-source pass
rechecks SymbolCatalogue, ModuleModels, StructureUI and outline assertions after
payload accounting/case-accent sorting refinements. No fixture is linked or run.
Sources specify hierarchy/flat/duplicate/malformed results, budgets, UTF-16/point
containment, ancestor/filter/order cache behavior, unrelated edits, edit/close/
replacement/server disable, late reply/error tickets and hidden/reopened panels.
Existing UI diagnostic fixtures now include the document identity introduced by
the previous milestone. Actual installed SDK load_manifest/all Draft 2020-12
schemas pass for 222 operations, including expanded symbol/ownership/epoch forms,
invalid output/input/budget cases, unchanged permissions, exact facade forwarding
and EN/FR data. Source checks pass 42 Python / 17 JSON files.

Windows x64 production configuration and CyCode/cycode_cli builds succeed with
BUILD_TESTING=OFF, CYUI_BUILD_DEMO=OFF and unused Audio/Gallery OFF. Selected CyUI
modules stay unchanged. The root CyCode.exe is 16,601,088 bytes, SHA-256
`86F4167669D033FB0A8D776180FC85EB4F731C594CC9044E524ECD1F6D9FFA0B`. A fresh Get-Process check found zero CyCode instances before replacement; root and
build hashes match. No application was started, closed or terminated. Ignored
evidence: runtime/symbol-structure-final-syntax.log,
symbol-structure-caches-final-syntax.log, symbol-structure-contracts.log,
symbol-structure-configure.log, symbol-structure-production.log and
symbol-structure-executable.json.

Actual language-server timing/late publications, parser/SDK/plugin execution,
keyboard/focus/Unicode destinations, docking/multi-window, themes/DPI and Linux/
macOS acceptance remain pending under the Kaspersky native-test suspension. CyCode, the CLI, debugger, SDK Runtime, language/project-tool acceptance and native
fixture/test programs were not launched. No commit, push or release.

### Earlier diagnostics/source-navigation snapshot — 2026-11-05

Three diagnostics/source-navigation milestones (unreleased, 2026-11-05) pair
native document identity/revision with per-connection monotonic LSP versions,
preserve reload ownership, add Problems severity filters, provenance and complete
selected-message details/copy, and link recognized compiler output rows through
the guarded native build.location parser. SDK/MCP build_location and unchanged
ABI2 share that parser. Unchanged Problems frames compare borrowed payloads;
C++ positions stay inactive during desktop Unreal analysis preparation. Existing
CyUI Core/Diagnostics modules, process/document/Undo owners and dependency graph
remain. No dependency, module, C ABI or executable/test target is added. See
[Diagnostics](DiagnosticNavigation.md) and [Compiler locations](CompilerLocations.md).

MSVC /Zs passes 17 affected core/model/UI/plugin/regression sources; a final
separate /Zs pass checks ModuleUI and DiagnosticsUI after the cache refinement.
No fixture is linked or executed. Sources specify formats, controls/bounds,
nested directories, missing/external/symlink paths, severity/cache/navigation,
and LSP identity replacement/close/reopen lifetimes. The actual installed SDK
load_manifest and all Draft 2020-12 schemas pass for 222 operations, including
compiler-location request/result forms, control rejection, required publication
identity, permission-free read classification, exact facade forwarding and EN/FR
labels. Source checks pass 42 Python / 17 JSON files.

Windows x64 production configuration and both final CyCode/cycode_cli builds
succeed with BUILD_TESTING=OFF, CYUI_BUILD_DEMO=OFF and unused Audio/Gallery OFF. The root CyCode.exe is 16,523,264 bytes, SHA-256
`EEE3FC00F0E622BE403C4381EE7C9F687BAFE07D94D0CA211913854CAE8904AD`. A fresh Get-Process check found zero CyCode instances before replacement; the
root/build hashes match. No application was started, closed or terminated. Ignored evidence: runtime/diagnostic-source-final-syntax.log,
diagnostic-source-cache-syntax.log, diagnostic-source-contracts.log,
diagnostic-source-configure.log, diagnostic-source-production.log,
diagnostic-source-final-production.log and diagnostic-source-executable.json.

Actual parser/filesystem execution, server timing/late publications,
compiler/task pipe behavior, SDK Runtime/plugin callbacks, keyboard/focus/Unicode
columns, GUI/themes/DPI and Linux/macOS acceptance remain unverified under the
existing Kaspersky suspension. No native fixture/test, application, CLI,
project tool, Unreal/UBT/UAT/editor, debuggee or GUI acceptance process ran.
No commit, push or release is made.

### Earlier project-output/navigation snapshot — 2026-11-05

Three connected project-output/navigation milestones (unreleased, 2026-11-05)
extract the bounded TaskOutput journal for native builds and ProjectTasks,
add lock-independent project.status/project.output with actual context and
captured GUI cancellation IDs, frame readable Cargo compiler messages, and add
filtered previous/next diagnostic navigation for workspace/current-file scopes.
Existing process owners, final parser/diagnostics, document/Undo ownership and
CyUI modules remain. No dependency, process owner, C ABI or executable/test target
is added. See [Project output](ProjectTaskOutput.md) and
[Diagnostic navigation](DiagnosticNavigation.md) for exact limits, coordinate/
analysis boundaries and the current CyUI selected-row/scroll API gap.

Final MSVC /Zs passes seventeen distinct core/model/adapter/Engine/plugin/UI/
command and existing fixture sources. Source assertions specify context revisions,
ID reuse/late observers, fragmented/oversized Cargo records, plain text repair,
dirty-buffer status reads, active cancellation ownership, filtered wrapping/file
ordering/anchors and keymap/Rename preservation. They are neither linked nor
executed. Actual installed CyToolsCore load_manifest and all Draft 2020-12 schemas
pass for 221 operations, including contextual/conditional/overflow/cancellation
forms, permissions/no mutation groups, pure facade read classification/bridge AST,
lock-independent dispatch and EN/FR labels. Source checks pass 42 Python / 17 JSON
files; whitespace covers 279 untracked publishable text files.

Windows x64 production configuration and final CyCode/cycode_cli builds succeed
with BUILD_TESTING=OFF and CYUI_BUILD_DEMO=OFF; existing selected CyUI modules stay
unchanged. The current root CyCode.exe is 16,497,664 bytes, SHA-256
`08363D9F01CC81BB9519397F9DEBFDAA9B8F4A99CB6DCF9F397CE82558EE8E6D`. A fresh Get-Process check found zero CyCode instances before replacement and
root/build hashes match. No app was started, closed or terminated.

Actual compiler/Unreal/task pipe output, cancellation/concurrent readers, SDK
Runtime/plugin callbacks, keyboard/focus/Unicode destinations, GUI/themes/DPI and
Linux/macOS acceptance remain unverified under the existing Kaspersky suspension.
No native fixture/test, application, CLI, project tool, plugin, Unreal/UBT/UAT/editor,
debuggee or GUI acceptance process ran. No commit, push or release is made.

### Earlier native live-output snapshot — 2026-11-05

Live build output milestones (unreleased, 2026-11-05) add a 256 KiB bounded,
revisioned tail to the existing BuildOperations reservation. Explicit main CMake,
MSBuild and Unreal process calls opt in, excluding discovery and structured
evaluation. BuildUI uses CyUI Diagnostics; SDK build_output and ABI2 read the same
service with process.execute and no mutation group. Distinct stream IDs, thread/
token scopes, late-callback guards, conditional replacement snapshots and repaired
display text preserve existing raw process results and cancellation ownership.
No dependency, CyUI module, process owner, C ABI or executable/test target is added.
See [Live build output](LiveBuildOutput.md) for exact scope and limitations.

Final MSVC /Zs passes thirteen distinct process/build/model/UI/adapter/Engine/
plugin/integration and existing fixture sources. Opt-in assertions specify
retention/byte counts, invalid observations, ID reuse, thread/token/nested scopes,
late callbacks, text repair, cancellation/failure retention and CMake pipe output. They are syntax-checked only, neither linked nor executed. The actual installed
CyToolsCore load_manifest and all Draft 2020-12 schemas pass for 219 operations,
including idle/running/cancelling/finished/unchanged/overflow/error forms,
permissions/no mutation group, resource reservation, pure bridge data, native
owner/adapter/ABI2 wiring and EN/FR controls. Source checks pass 42 Python / 17
JSON files; whitespace covers 273 untracked publishable text files.

Windows x64 production configuration and final CyCode/cycode_cli builds succeed
with BUILD_TESTING=OFF and CYUI_BUILD_DEMO=OFF; selected CyUI modules remain
unchanged. The current root CyCode.exe is 16,467,456 bytes, SHA-256
`1EFB97BC29F83B3BAC428F07748DC42921F556DA1E9CD768AAB20E15694B385F`. A fresh Get-Process check found zero CyCode instances before replacement and
root/build hashes match. No app was launched, closed or terminated.

Actual pipe timing, compiler/Unreal outputs, cancellation/concurrent readers,
SDK Runtime/plugin callbacks, GUI filtering/follow/themes/DPI and Linux/macOS
acceptance remain unverified under the existing Kaspersky suspension. No native
test/fixture, application, CLI, plugin, Unreal/UBT/UAT/editor, debuggee or GUI
acceptance process was launched. No commit, push or release is made.

### Earlier Unreal output snapshot — 2026-11-05

Unreal output inspection milestones (unreleased, 2026-11-05) add bounded read-only
Editor receipt/product/module-manifest checks through the native model, desktop,
SDK and ABI2. Build results retain actual process data and distinguish postflight
uncertainty from scoped artifact readiness. Bound debug run/launch recheck current
outputs; configure remains possible before compilation. Project preview callbacks
retain host reads while rejecting host mutations. See [Unreal outputs](UnrealArtifacts.md)
for scope, limits, unsupported layouts and the explicit lack of binary ABI/source
freshness validation. No dependency, CyUI module, process owner, C ABI or test
executable target is added. Bundled Unreal provider/runtime descriptor is 1.5.0.

MSVC /Zs passes sixteen distinct model/UI/native/build/debug/plugin/integration
and existing fixture sources. Opt-in assertions specify matching/missing receipts,
target/configuration/project/BuildId mismatches, receipt-listed plugin manifests,
unsafe paths, missing files, metadata limits, content-only/unsupported contexts,
missing/unready continuation results and read-only project callback host guards. These assertions have not run, and no fixture DLL or test executable was built. Actual installed CyToolsCore load_manifest and all Draft 2020-12 schemas pass
for 218 operations, including readiness/error/limit forms, preserved process data,
permissions, the 64 MiB read reservation, pure bridge data, ABI2/provider wiring
and EN/FR labels. Source checks pass 42 Python / 17 JSON files; whitespace covers
270 untracked publishable text files. Runtime SDK/native behavior is not inferred from schemas.

Windows x64 production configuration and final CyCode/cycode_cli builds succeed
with BUILD_TESTING=OFF and CYUI_BUILD_DEMO=OFF; required production plugins are
compiled and existing selected CyUI modules remain unchanged. The current root
CyCode.exe is 16,448,000 bytes, SHA-256
`3AAD4585B1793CE52F0048F27B8BC90FC29C93C41D8E580EDEED9C9874C89921`. A fresh Get-Process check found zero CyCode instances before replacement, and
root/build hashes match. No app was launched, closed or terminated.

Actual Unreal build/module loading, filesystem races/concurrency, bound debug/DAP/
terminal launch, SDK Runtime/plugin callbacks, GUI/keyboard/themes/DPI and Linux/
macOS acceptance remain unverified under the existing Kaspersky suspension.
No native test/fixture, app, CLI, plugin, UBT/UAT/editor/commandlet/debuggee or GUI
acceptance process ran. No commit, push or release is made.

### Earlier Unreal bound-build snapshot — 2026-11-05

Unreal bound-build milestones (unreleased, 2026-11-05) persist the build profile
and normalized launch request in the shared debug profile, restore preparation
controls and support explicit detachment. Native configure/run/launch validate
linked program/cwd/argv/runtime through UnrealProject on the existing debugger
owner. Desktop prebuild uses the bound target/configuration, captures full launch
parameters and guards continuation by build ID, matching confirmed result,
manual draft, saved profile and open document identities/revisions. Saved edits
during a build stop automatic launch; additional clean document opens are allowed.
Unreal building rejects dirty/conflicted native workspace buffers. No new module,
dependency, operation, process owner, C ABI or executable/test target is added.
See [Unreal launch](UnrealLaunch.md) for limits and the explicit SDK build workflow.

Final MSVC /Zs passes twelve distinct model/UI/native/debug/build/command/integration
and existing test sources. The earlier fixture check referencing a nonexistent
debugger_tests.cpp is superseded by the successful debug_tests.cpp/final checks;
no test fixture is linked or executed. Opt-in source assertions specify native
binding persistence/reload/detachment, malformed/mismatched profile rejection,
captured continuation and stale/cancelled/timed-out/truncated/uncertain/context/
document failures. These assertions have not run. Actual installed CyToolsCore
load_manifest and all Draft 2020-12 schemas pass for 217 operations, including
required prepared binding, optional legacy/null debug profiles, nested malformed
payloads, bridge data, native owner/continuation wiring, provider and EN/FR labels. Source checks pass 42 Python / 17 JSON files; whitespace includes 266 untracked
publishable text files.

Windows x64 production configuration/build succeeds for CyCode, its core,
required production plugins and cycode_cli with BUILD_TESTING=OFF and
CYUI_BUILD_DEMO=OFF. Existing selected CyUI modules remain unchanged. Bundled
Unreal provider/runtime descriptor is 1.4.0 with unchanged permissions/ABI2. The current root CyCode.exe is 16,397,824 bytes, SHA-256
`A9F4198FB98C6C63AC63569E24615F27B96EDBAF7EC297A6E6D9304D8A6435D9`. A fresh Get-Process check found zero CyCode instances before replacement; root
and production build hashes match. No application was launched or terminated.

Actual persistence/reload/filesystem concurrency, Unreal build/editor/game/server,
debug/attach, cancellation/output, SDK Runtime/plugin/GUI/keyboard/themes/DPI and
Linux/macOS acceptance remain unverified under the existing Kaspersky suspension.
No native test/fixture, app, CLI, plugin, Unreal/UBT/UAT/editor/commandlet/debuggee
or GUI acceptance process ran. No commit, push or release is made.

### Earlier Unreal launch snapshot — 2026-11-04

Unreal launch milestones (unreleased, 2026-11-04) add UE4/UE5 editor, standalone
game and uncooked-server profile preparation, typed map/listen/port/window/log/
resolution controls, and guarded shared-profile saving. Desktop/SDK/ABI2/provider
1.3.0 reuse native Unreal inspection, map validation, Debugger and Terminals.
See [Unreal launch](UnrealLaunch.md). No process owner, dependency, CyUI module,
executable/test target or ABI is added. Saved environment/watch fields remain;
private expected-profile environments are not dumped into build output.

MSVC /Zs passes eleven distinct sources (new model/UI/test, automation model,
Engine, Debugger, DebugUI, Application, Plugins, Unreal provider and solution
integration). Final targeted checks also pass for UI draft/reload handling,
permission parity with debug.profile, private output handling, hidden control
bounds, configuration-specific editor selection and metadata fixture assertions.
The actual installed CyToolsCore loader and all Draft 2020-12 schemas pass for
217 operations, including typed modes/maps/listen/dimensions/ports/configuration,
expectedProfile input validation, permissions/groups, bridge/ABI2 and EN/FR data.
Source checks pass 42 Python / 17 JSON files; whitespace covers 266 untracked
publishable text files. Opt-in native assertions are not executed or linked.

Primary UE 5.3 LaunchEngineLoop, App, ModuleManifest and UBT binary-name sources,
plus installed editor filenames, were inspected read-only alongside Epic's
command-line documentation. This identified the separate DebugGame executable;
the final locator requires that variant and never substitutes Development plus
a flag. Neither source inspection nor these checks establish runtime compatibility.

Windows x64 production configuration and final CyCode/cycode_cli builds succeed
with BUILD_TESTING=OFF and CYUI_BUILD_DEMO=OFF. The production Unreal plugin is
compiled; runtime/plugins/unreal.json is 1.3.0 with process.execute/workspace.write. The root CyCode.exe is 16,376,832 bytes, SHA-256
`0BE0396D38274EE32C56B163ABE5D4921593B5EB3C7212CC83FF0B12B67DD0BE`. A fresh Get-Process check found zero CyCode instances before replacement and
root/build hashes match. No app was launched, closed or terminated. Logs under
ignored runtime/: unreal-launch-syntax, unreal-launch-review-syntax,
unreal-launch-final-syntax, unreal-launch-contracts, unreal-launch-configure,
unreal-launch-build and unreal-launch-final-build.log.

Actual Unreal editor/game/server/attach/build/debug/output/profile persistence/
concurrency, native fixture assertions, SDK Runtime, plugin/GUI/keyboard/themes/
DPI and Linux/macOS remain unverified during the existing Kaspersky suspension.
No fixture binary, application, CLI, plugin, debuggee, UBT/UAT/editor/commandlet
or native acceptance test ran. No commit, push or release is made.

### Earlier Unreal automation snapshot

Unreal automation milestones (unreleased, 2026-11-04) add typed cook/package
review, game target/maps/containers/deadline controls, one-attempt input/tool/
output guards and per-run staging/archive/logs. The native Unreal owner, shared
build cancellation/events, UI, SDK and ABI2/bundled provider use the same service.
Actual process/archive/receipt uncertainty remains explicit; no package game is
launched by the submitted command. Existing Unreal caches can change. No new
dependency, executable target, CyUI module or C ABI is added. See
[Unreal automation](UnrealAutomation.md).

MSVC /Zs passes twelve distinct sources: UnrealAutomationModel, UnrealAutomation,
UnrealAutomationUI, UnrealProject, BuildEngine, BuildOperations, Engine, Plugins,
Application, plugins/unreal/unreal, unreal_automation_tests and solution_tests.
Final targeted checks cover runtime host aliases, explicit disabled container/
compression flags, preview/inspection busy handling, DPI, guarded log UI and
unconfirmed-result notifications. Real CyToolsCore load_manifest/all Draft 2020-12
schemas pass for 216 operations, with two new contracts, action/map/container/
deadline/guard rules, bounded actual/uncertain outcomes, permissions/groups,
cancellable build owner/bridge, ABI2 exports, bundled provider and EN/FR controls.
Source checks pass 42 Python / 17 JSON files; whitespace includes 261 untracked
publishable text files. Existing opt-in fixture sources were extended but not run.
Actual UAT/UBT/cook/package/commandlet/tool trees/cache/logs/artifacts/cancellation/
concurrency, SDK Runtime/plugin/GUI/keyboard/themes/DPI and Linux/macOS remain
unverified during the existing Kaspersky native-execution suspension.

Argument/setup semantics were inspected read-only in the installed UE 5.3 RunUAT,
ProjectParams and CopyBuildToStagingDirectory primary sources, alongside Epic's
public build-operations documentation. No Unreal tool was executed. Production
configuration and both Windows x64 builds succeed with BUILD_TESTING=OFF for
CyCode, its core, required production plugins and cycode_cli. No native fixture
EXE/DLL is built or launched. Bundled Unreal plugin 1.2.0 is compiled and its
runtime manifest declares process.execute/workspace.write. The final root
CyCode.exe is 16,336,384 bytes, SHA-256
`7351C8F6DBB9935EF7AA3D3345A9FB1C44BC746372DC669F0F6B6FF3D1E51AD1`.
A fresh Get-Process check found zero CyCode instances before root replacement;
its hash matches runtime/build-modules-clean/Release/CyCode.exe. The app was never
launched or closed. Logs under ignored runtime/: uat-core-syntax,
uat-final-integration-syntax, uat-final-core-syntax, uat-review-syntax,
uat-ownership-syntax, uat-outcome-syntax, uat-final-ui-syntax, uat-contracts,
uat-configure, uat-build and uat-final-build.log.

No commit, push or release is made.

Git replay milestones (unreleased, 2026-11-04) add reviewed single-commit cherry-pick/
revert, History context actions, source patch review, resolved continuation and
quit tracking with retained files/index. Native/UI/SDK/ABI2 share the existing
complete merge/index/metadata/document inspector, source object/state/plan guards,
protected workspace metadata, persistent exclusive intents and actual process/raw
parent/tree/index postflight. Hooks/signing are disabled; configured trusted Git
filters/drivers can still run. No new dependency, executable target, CyUI module
or C ABI is added. See [Git replay](GitReplay.md).

MSVC /Zs passes ten distinct sources: GitReplayModel, GitReplay, GitReplayUI,
git_replay_tests, Engine, VcsProviders, Plugins, VcsUI, Application and vcs_tests.
Final targeted checks cover protected metadata, all required plugin permissions,
unborn-operation blocking and SHA-1/SHA-256-safe fixture source handling. Actual
CyToolsCore load_manifest/all Draft 2020-12 schemas pass for 214 operations,
including three new contracts, conditional action/ID rules, required repository/
state/plan guards, bounds/blockers, uncertain outcomes, permissions/groups,
noncancellable ownership, typed adapter, three ABI2 exports, the 1,200-second
bridge wait and EN/FR controls. Object-ID schemas also reject trailing newlines.
Source checks pass 42 Python / 17 JSON files; whitespace checks include 255
untracked publishable text files. Native fixture assertions were extended but
not run. Actual Git/cherry-pick/revert/filter/driver/hook/receipt/filesystem/
concurrency, SDK Runtime/plugin/GUI/keyboard/themes/DPI and Linux/macOS remain
unverified during the existing Kaspersky native-execution suspension.

Production configuration and both builds succeed with BUILD_TESTING=OFF for
CyCode, its native core and cycode_cli on Windows x64. No native fixture EXE/DLL
is built or launched. Final root CyCode.exe is 16,270,336 bytes, SHA-256
`C33FD609F82410DA538C2BA0B11B04AC6282030902DB009B144E878D674F6793`.
A fresh Get-Process check found zero CyCode instances before root replacement;
its hash matches runtime/build-modules-clean/Release/CyCode.exe. The app was never
launched or closed for this milestone. Logs under ignored runtime/: replay-core-syntax,
replay-integration-syntax, replay-final-syntax, replay-permissions-syntax,
replay-contracts, replay-configure, replay-build and replay-final-build.log.

No commit, push or release is made.

Merge workflow milestones (unreleased, 2026-11-04) add actual merge blockers/
conflicts/parents, staged Diff review, guarded unsigned commit completion and
quit-tracking with retained local work/index. Native/UI/SDK/ABI2 share full index/
flags/intent, metadata and document guards, persistent intent receipts and actual
process outcomes. Postflight verifies raw commit parents/tree/index, independently
of log signature/notes configuration and replacement objects. Exact-limit message
handling is preserved. No new dependency, executable target, CyUI module or C ABI
is introduced. See [Merge workflow](GitMergeWorkflow.md).

MSVC /Zs passes ten distinct sources: GitMergeModel, GitMerge, GitMergeUI, VcsUI,
Plugins, Application, Engine, VcsProviders, git_merge_tests and vcs_tests. Targeted
final checks cover intent-to-add blocking, raw commit parsing and 16 KiB messages.
The actual CyToolsCore load_manifest and all Draft 2020-12 schemas pass for 211
operations, including four new contracts, conditional action/message/hook rules,
bounds/blockers, actual/uncertain outcomes, required guards, permissions/groups,
noncancellable ownership, typed adapter, four ABI2 exports and EN/FR controls.
Source checks pass 42 Python / 17 JSON files; whitespace checks include 249
untracked publishable text files. Native fixture assertions were extended but
not run. Real Git/commit/hooks/receipts/filesystem/concurrency, SDK Runtime/plugin/
GUI/keyboard/themes/DPI and Linux/macOS remain unverified during the existing
Kaspersky native-execution suspension.

Production configuration and both builds succeed with BUILD_TESTING=OFF for
CyCode, its native core and cycode_cli on Windows x64. No native tests are built
or launched. The final root CyCode.exe is 16,214,016 bytes, SHA-256
`577B97D5A481C86F939B551712426D9A1CF15BAE73BF98385C8304BA72C449E4`.
A fresh Get-Process check found zero CyCode instances before root replacement;
its hash matches runtime/build-modules-clean/Release/CyCode.exe. The app was never
launched or closed for this milestone. Logs under ignored runtime/: merge-configure,
merge-core-syntax, merge-ui-syntax, merge-final-syntax, merge-review-syntax,
merge-object-syntax, merge-contracts, merge-build and merge-final-build.log.

No commit, push or release is made.

Working-file milestones (unreleased, 2026-11-04) add raw stage-zero installation/
absent-index removal, persistent original/displaced backups, guarded file Undo and
common image-view refresh. Native GitCheckout owns preview/index/identity guards;
Resources owns binary payloads and filesystem transactions. Closed source/trash
documents, disk/permissions/parent guards and exclusive create/moves protect the
action; partial/uncertain outcomes remain explicit. Generic resource API bypass is
rejected. No new dependency, target, CyUI module or C ABI is added. See
[Git working files](GitWorkingFiles.md).

MSVC /Zs passes fourteen distinct sources: FileTransactions, Resources,
ResourceEngine, GitCheckout, GitCheckoutUI, GitConflictsUI, VcsUI, ResourceUI,
Plugins, Engine, Application, VcsProviders, git_conflict_tests and resource_tests.
Final targeted checks cover resource receipts, managed metadata and the extended
fixture. Actual CyToolsCore load_manifest and all Draft 2020-12 schemas pass for
207 operations, with three new contracts, guards, size/deletion/effect data,
private-payload exclusion, permissions/groups, noncancellable ownership, adapter,
three ABI2 exports and EN/FR controls. Source checks pass 42 Python and 17 JSON
files; whitespace checks include 243 untracked publishable text files.
No native fixture/assertion, SDK Runtime, application, CLI service, plugin test or
GUI ran. Real Git/filesystem/mode/backup/Undo/concurrency, keyboard/themes/DPI and
Linux/macOS remain unverified during the existing Kaspersky suspension.

Production configuration/build succeeds with BUILD_TESTING=OFF for CyCode, its
native core and cycode_cli on Windows x64, followed by final linking after the
same-context refresh/receipt fix. No native tests are built or launched. The
delivered root CyCode.exe is 16,124,928 bytes, SHA-256
`5ED7329494B14833305DC1A7BE60B710CD6C8ACF43051F7E4460BB13FCD3BBB4`.
A fresh Get-Process check found zero CyCode instances before root replacement;
its hash matches runtime/build-modules-clean/Release/CyCode.exe. The app was never
launched or closed for this milestone. Logs are in ignored runtime/:
checkout-configure, checkout-core-syntax, checkout-ui-syntax,
checkout-integration-syntax, checkout-final-syntax, checkout-fixture-syntax,
checkout-final-fixture-syntax, checkout-receipt-syntax, checkout-async-syntax,
checkout-contracts, checkout-build and checkout-final-build.log.

No commit, push or release is made.

Structural Git conflict milestones (unreleased, 2026-11-04): complete native
stage catalogue/binary-safe inspection, reviewed binary/missing-side index choices
and explicit grouped rename-path resolution now share desktop/SDK/ABI2 ownership.
Working files and live buffers stay intact; no physical rename/deletion/checkout
or automatic rename pairing is implemented by this action. Whole listed index,
repository/HEAD/branch and preview guards precede one Git invocation; actual
selected/unselected records are compared afterward and uncertainty is explicit.
No new dependency, CyUI module or executable target is added. See
[Git conflicts](GitConflicts.md).

MSVC /Zs passes ten distinct sources: GitConflictModel, GitConflicts,
GitConflictsUI, VcsUI, VcsProviders, Engine, Plugins, Application, vcs_tests and
git_conflict_tests, with targeted final syntax checks after source changes.
The actual CyToolsCore manifest loader and all Draft 2020-12 schemas pass for 204
operations. Data-only examples cover absent/binary/text stages, object modes and
IDs, deletion consistency, catalogue/preview guards, bounds, permissions/groups,
noncancellable native ownership, typed adapter, four ABI2 exports and EN/FR labels.
Source validation passes 42 Python and 17 JSON files; whitespace checks include
240 untracked publishable text files. No SDK Runtime, Git fixture/assertion,
test executable/DLL, debugger, application or GUI has run for this milestone.
Actual command/hook/transport behavior, index/filesystem/document preservation,
concurrency, interactive keyboard/themes/DPI and Linux/macOS remain unverified
during the existing Kaspersky suspension.

Production configuration/build succeeds with BUILD_TESTING=OFF for CyCode, its
native core and cycode_cli on Windows x64. No native tests are built or launched.
The final CyCode.exe is 16,046,592 bytes, SHA-256
`75BC6C2D959BD1FA6A87EDB16769650B08AB4F660A921E23E6F9908EA6720F6D`.
A fresh Get-Process check found zero CyCode instances before updating the root
executable; its hash matches runtime/build-modules-clean/Release/CyCode.exe. The
application was never launched/closed for this milestone. Logs are under ignored
runtime/: conflict-configure, conflict-syntax, conflict-integration-syntax,
conflict-final-syntax, conflict-postflight-syntax, conflict-contracts,
conflict-build and conflict-final-build.log.

No commit, push or release is made.

Three Git milestones (unreleased, 2026-11-04): explicit repository selection is
stored in the existing per-instance workspace session with a versioned optional
root/identity record. Old sessions remain compatible; missing/replaced repository
identities visibly restore Automatic without discarding other tabs/layout.
Reviewed worktree move and intact-pointer repair after manual relocation now
share native/UI/SDK/ABI2 ownership. One native request model and local preview bind
catalogue, directories, pointers, HEAD/index and reviewed sibling metadata before
fixed offline/no-force Git argv. Move retains local/staged/untracked/ignored
payload through rename; repair requires the ordinary main checkout and a fully
reviewed internal linked set, including an orphan-metadata audit. All native
linked and affected Git-metadata documents must be closed. Index reads are bounded
to 64 MiB across the reviewed set, even if files grow while reading. Postflight
checks actual payload identity, retained HEAD/index, reciprocal links and fresh
catalogue outcomes; exit-zero uncertainty remains catalogError. No automatic
cleanup/retry/rollback, editor Undo or global external-writer lock is claimed.
See [Git worktrees](GitWorktrees.md) and [Workspace sessions](WorkspaceSessions.md).

MSVC /Zs passed fourteen distinct sources: GitWorktreeMaintenance, GitWorktrees,
WorkspaceSession, SessionUI, GitWorktreesUI, VcsUI, VcsProviders, Plugins,
Application, workspace_session_tests, git_repository_tests, vcs_tests,
extension_tests and extension_fixture. Final maintenance/session/UI, file-bound
and metadata-document fixture changes passed again. Assertions specify automatic/
root/explicit session selection, identity/path/version/legacy bounds, maintenance
request boundaries, read-only previews, stale token/parent identities, occupied/
open destinations and Git metadata, staged/untracked/ignored retention, manual
relocation, orphan/external/sibling refusal and actual index/link outcomes.
They are source-only: no native assertions or fixture ran, and /Zs built no test
object, DLL or executable.

The real CyToolsCore manifest loader and Draft 2020-12 schemas accept all
200 operations. Data examples validate the three new typed contracts, observed
repository/catalogue/preview guards, request/argv/preservation metadata, bounds,
forbidden fields, permissions/exclusive groups, noncancellable ownership, actual
pure parameter adapter, eight ABI2 worktree exports and English/French controls.
Earlier examples still pass without an SDK Runtime, worker or native Git.
Source checks pass 42 Python and 17 JSON files; diff/untracked whitespace checks
pass, including 234 untracked publishable text files.

Windows x64/MSVC built production CyCode/core/CLI after configuration with
BUILD_TESTING=OFF, including the final metadata-document guard rebuild. The
existing single ImGui target and explicit CyUI modules remain; demo/audio/gallery/
tests/CEF are disabled. One native implementation source joins cycode_core; no
new executable target, external dependency, CyUI module or C ABI change was added. Zero CyCode instances were running when the root EXE was updated. It matches the
final production build: 15,977,984 bytes, SHA-256
`71A7503130C6229E0C6AD3F0AE4791BF609A8FAEECB3C2D04EB2675C479023A1`. Records: runtime/worktree-milestones-{configure,syntax,fixture-syntax,final-syntax,
bounds-syntax,metadata-syntax,contracts,build,final-build}.log.

Actual session restoration, Git move/repair, filesystem/index/pointer/relative-link
layouts, external races, SDK/plugin Runtime and GUI/keyboard/themes/DPI acceptance
remain unexecuted under the Kaspersky native-test suspension. Linux/macOS are
unverified. No application, CLI service, native test, fixture, debugger/debuggee or
generated project was launched. No antivirus/quarantine change, commit, push or
release was performed.

Submodule URL/tracking-branch settings (unreleased, 2026-11-04): the shared native
model/Engine, GUI, SDK/MCP and ABI2 now expose local preview and guarded application
of one project setting. Address validation is shared with addition; fixed argv
uses set-url --quiet or set-branch --branch/--default, with no Git transports.
Literal, empty remote-HEAD and dot parent-name tracking branches are supported.
Effective branch overrides are reported/preserved, unsupported old values are
redacted and already-configured project branches are shown without dispatch.
Existing staged and unstaged metadata edits coexist: normal index/flag/conflict
guards, working/indexed bytes, parent HEAD/reference, directories, applicable Git
pointers and closed native documents bind the preview. Postflight checks the
requested value, ordered unrelated configuration records/duplicates, unchanged
metadata index and stable checkout/pointer state. New metadata changes are left
unstaged. URL sync follows actual Git active-submodule rules; no remote-tip
checkout, commit, source Undo or global external-writer transaction is introduced.
Custom Git-directory mappings are refused for populated URL synchronization and
deinitialization. Cancelled/stale UI previews cannot apply. See
[Git submodules](GitSubmodules.md).

MSVC /Zs passed ten distinct model/service/UI/plugin/fixture sources; final
service/UI and fixture checks passed again. An additional model/fixture check
covers preserving duplicate configuration priority as well as values. Assertions
specify shared address validation, fixed URL/branch/default/dot argv, unrelated
records/order, staged/unstaged metadata/index retention, parent branch/preview
staleness, hidden flags, open documents, local overrides, old-value redaction and
actual URL/branch/default postconditions. They were syntax-checked only: no native
assertion, Git fixture/config mutation or test object/DLL/executable was run/built.

The real CyToolsCore manifest loader and all Draft 2020-12 schemas accept
197 operations. Data examples validate both new contracts, required observed
repository/catalogue/preview guards, URL/branch/default/dot inputs, typed effects/
redaction, limits/forbidden fields, permission/exclusive groups, noncancellable
ownership, actual pure parameter adapter, ABI2 exports and English/French labels.
Earlier contract examples still pass without a Runtime, worker or native Git.
Source checks pass 42 Python and 17 JSON files; diff/untracked whitespace checks
pass, including 233 untracked publishable text files.

Windows x64/MSVC built production CyCode/core/CLI, including a final rebuild after
the ordered-record guard correction. CMake kept BUILD_TESTING=OFF, the existing
explicit CyUI modules and one ImGui target; demo/audio/gallery/tests/CEF remain
disabled. No dependency, executable target or CyUI module was added. Zero CyCode
instances were running when the root EXE was updated; it matches the final build:
15,911,424 bytes, SHA-256
`EE05012559FADFA5D548599023D75B79B95882486CB2A80B8DB81AA52D5A395B`. Records: runtime/submodule-settings-{configure,syntax,final-syntax,fixture-syntax,
order-syntax,contracts,build,final-build}.log.

Actual Git metadata editing/synchronization/line endings/config layouts, external
races, SDK/plugin Runtime and GUI/keyboard/themes/DPI acceptance remain unexecuted
during the Kaspersky native-test suspension. Linux/macOS are unverified. No CyCode,
CLI service, test, fixture, debugger/debuggee or generated project was launched;
no antivirus/quarantine change, commit, push or release was performed.

Submodule deinitialization (unreleased, 2026-11-04): the shared native model/Engine,
GUI, SDK/MCP and ABI2 now expose a local preview and a separate guarded checkout
removal. Fixed `submodule deinit --quiet -- PATH` argv contains no force/all/
recursion; Git transports are denied. Preflight requires a registered clean
checkout at the recorded commit, complete normal child index flags, unchanged
normally tracked .gitmodules, closed native documents and ordinary parent-owned
absorbed metadata. Modified/untracked/ignored files, conflicts, nested gitlinks,
embedded Git directories and independent Git pointers are refused. Preview
revisions bind the child index/flags, pointer bytes and metadata/parent identities;
they are recalculated before dispatch. Retained repository/.gitmodules and actual
unregistration/checkout state are inspected after Git, including exit-zero partial
outcomes. No automatic cleanup/retry, editor Undo or global external-writer lock
is claimed. Cancelled/stale asynchronous previews are discarded. See
[Git submodules](GitSubmodules.md).

MSVC /Zs passed ten distinct sources: GitSubmoduleModel, GitSubmodules,
GitSubmodulesUI, VcsUI, Plugins, git_submodule_tests, git_repository_tests,
vcs_tests, extension_tests and extension_fixture. Final service/UI changes passed
again. Assertions specify quiet/no-force argv, complete index/flag validation,
conflicts/nested gitlinks, stale preview, ignored/untracked/hidden files, native
documents, unrecorded child commits and successful retention/removal postconditions.
The fixture remains source-only: no native assertions or Git fixture was run,
and no test object, DLL or executable was built by these syntax checks.

The actual CyToolsCore manifest loader and Draft 2020-12 schemas accept all
195 operations. Data-only examples cover deinitialization preview/action schemas,
required observed guards, explicit removal/preservation effects, file/argv bounds,
forbidden force/all/recursive/fetch fields, permission groups, noncancellable
ownership, pure parameter adaptation, ABI2 exports and English/French labels.
Earlier contract examples still pass without a Runtime, worker or Git process.
Source checks pass 42 Python and 17 JSON files; diff/untracked whitespace checks
pass, including 233 untracked publishable text files.

Windows x64/MSVC built production CyCode/core/CLI after configuration with
BUILD_TESTING=OFF and unchanged explicit CyUI dependencies. Demo/audio/gallery/
tests/CEF remain disabled. No dependency, executable target or CyUI module was
added. There were zero running CyCode instances when the root production EXE was
updated. It matches the final build: 15,873,536 bytes, SHA-256
`C0817B217CE95C93B894ED8F80F2E7152082D44DF47A3A1C1DBA771F28F7F6B9`. Records: runtime/submodule-deinit-{configure,syntax,final-syntax,contracts,build}.log.

Real Git deinitialization/removal, filesystem/ignore/flags/metadata/concurrency,
SDK/plugin Runtime and GUI/keyboard/themes/DPI acceptance remain unexecuted under
the Kaspersky native-test suspension. Linux/macOS remain unverified. No application,
CLI service, fixture, debugger/debuggee or generated project was launched. No
antivirus/quarantine change, commit, push or release was performed.

Submodule addition (unreleased, 2026-11-04): the common native service now provides
a local add preview and a separate reviewed clone/stage action, also exported
through the SDK/MCP and ABI2. Normalized source/path/name/branch and fixed argv
remain under the existing owner. The preview reports effects with remoteCommit:null;
the real remote commit is resolved only by the eventual clone. Catalogue,
parent HEAD/reference, index/blob and destination/metadata parent identities bind
the preview revision. New ordinary destinations, unoccupied names/metadata, closed
documents and normal unchanged .gitmodules are required. Hidden index flags and
credential/helper-command URL forms are refused. Read queries deny Git transports.
One explicit add stages .gitmodules/gitlink without a commit or automatic cleanup;
actual process/refresh errors preserve partial outcomes. UI discards changed or
cancelled asynchronous previews. No global transaction against external Git or
remote changes is claimed. See [Git submodules](GitSubmodules.md).

MSVC /Zs passed twelve distinct sources: GitSubmoduleModel, GitSubmodules,
GitSubmoduleAddUI, GitSubmodulesUI, VcsUI, Plugins, Application,
git_submodule_tests, git_repository_tests, vcs_tests, extension_tests and
extension_fixture. Final model/service/fixture guards passed again. Assertions
specify normalized argv, source/name/branch bounds, IPv6/SSH/local forms,
URL credentials/helper modes, read-only preview, unchanged semantic index,
stale parent branch/preview/directory guards, occupied/tracked destinations,
orphan metadata/config names, hidden metadata edits and open documents.
No native assertions or fixtures were run, and no test object/DLL/executable
was built by these checks. Filesystem/transport/index behavior remains unexecuted.

The actual CyToolsCore manifest loader and all Draft 2020-12 schemas accept
193 operations. Data checks cover the two new contracts, required observed
catalogue/repository/preview guards, normalized request/argv, actual effect flags,
unresolved remote commit, bounds/forbidden fields, read/mutation permissions,
noncancellable ownership, pure parameter adaptation, plugin exports and ten
English/French labels. Earlier contract checks still pass. No SDK Runtime/worker
or Git process was invoked by those schema examples. verify_sources.py passed
42 Python and 17 JSON files; git diff --check and whitespace checks passed,
including 233 untracked publishable text files. Production CMake configured with
BUILD_TESTING=OFF and unchanged explicit CyUI modules; demo/audio/gallery/tests/
CEF remained disabled.

Windows x64/MSVC built production CyCode/core/CLI with BUILD_TESTING=OFF. The new
UI source uses the existing CyUI Core dependency; no executable target or external
dependency was added. No CyCode instance was running when the root production
executable was updated. It matches the final build: 15,844,352 bytes, SHA-256
`158547B0430E2564C1C558DC653DD7E979F71DE6331F57D4FD21E313FDFD066C`.

Real Git clone/staging/credentials/hooks, index flags and line-ending behavior,
failure recovery, external races, SDK/plugin Runtime and keyboard/themes/DPI
remain unexecuted during the Kaspersky native-test suspension. Linux/macOS remain
unverified. No application, CLI service, native test, debugger/debuggee, generated
project or Git fixture was launched. No antivirus/quarantine change, commit, push
or release was performed.

Git submodules (unreleased, 2026-11-04): the native Engine now inspects configured
top-level modules in the selected repository and executes reviewed per-module
init/sync/recorded-commit update. One UI-free NUL parser/argv planner serves the
GUI, actual SDK/MCP and ABI2 plugin host. SHA-1/SHA-256, spaces/UTF-8/newlines,
conflicted gitlinks, actual child HEAD/branch/status and nullable dirty states
are retained. Repository/config/index/child fingerprints and directory/document
preflights guard actions. No force/recursive/custom update is submitted; clone/
fetch is explicit, with Git transport denial in the default no-fetch mode.
Raw settings/URL values stay private; all three mutation permissions and read-only
callback restrictions apply. Partial process results/refresh errors stay explicit.
Ignored files and external writers retain Git/OS semantics, not an atomic global
transaction. See [Git submodules](GitSubmodules.md).

MSVC /Zs passed thirteen distinct sources: GitSubmoduleModel, GitSubmodules,
GitSubmodulesUI, VcsProviders, VcsUI, Engine, Plugins, Application,
git_submodule_tests, vcs_tests, git_repository_tests, extension_tests and
extension_fixture. Final service/UI and parser/assertion adjustments passed again.
Assertions specify NUL/Unicode/newline paths, object formats, conflict stages,
duplicate/overlapping paths including ASCII case variants, bounds and exact
single-module argv. No test object, fixture DLL or test executable was built or
executed by those checks. Filesystem, transport, process and GUI behavior are not
established by syntax checks.

The real CyToolsCore manifest loader and all Draft 2020-12 schemas accept
191 operations. Data examples cover the four new contracts, typed catalogue/
process outcomes, nullable dirty/unknown state, SHA/count/text bounds, mandatory
observed guards, forbidden force/recursive/arbitrary fields, all three mutation
permissions, noncancellable ownership, plugin exports and twelve English/French
labels. The actual pure Git parameter adapter confirms Git-only routing; previous
package/document/Git/worktree/hierarchy/preset/annotation/Cargo/Rust/Java/HCR/
debugger contracts still pass. No SDK Runtime/worker or Git process was used.
verify_sources.py passed 42 Python and 17 JSON files; git diff --check and
whitespace checks passed, including 232 untracked publishable text files.
Production CMake configuration passed with BUILD_TESTING=OFF and the existing
explicit CyUI modules, with demo/audio/gallery/tests/CEF disabled.

Windows x64/MSVC built production CyCode/core/CLI with BUILD_TESTING=OFF. No
test/fixture target, new executable target, dependency or CyUI module was added. CyCode was not running when the root production executable was updated. It
matches the final build: 15,802,368 bytes, SHA-256
`7EB3D39FBCE53E22A806CA3609918A5D567A36A2E34B5CCD275F3EF1BF7DFF37`.

Real Git clone/fetch/checkout/sync, protocol denial, partial failures, filesystem/
external-client races, SDK/plugin Runtime and keyboard/scrolling/themes/DPI remain
unexecuted during the Kaspersky native-test suspension. Linux/macOS remain
unverified. No application, CLI service, debugger/debuggee, generated project,
native regression or Git fixture was launched. No antivirus/quarantine change,
commit, push or release was performed.

Run to cursor (unreleased, 2026-11-04): a common native temporary-breakpoint lease
now serves the editor/Run/palette, SDK/MCP and ABI2 plugins. Engine checks the open
document's identity/revision, saved bytes and destination line before arming and
again before Continue. The DAP worker preserves the original complete source list,
requires exact verified destination/source matching and sends one ordinary Continue.
Existing breakpoints/exceptions can stop execution earlier. Actual stopped events
schedule original-list restoration and stack refresh; hit reporting remains unknown
unless actual IDs are supplied. Persisted breakpoint configuration is unchanged.
Tracked outstanding replies, confirmed stop/revision guards and explicit restoration
recovery handle uncertainty without automatic retry/resume. Rider uses Alt+F9 and
Visual Studio Ctrl+F10; custom bindings retain priority. See
[Run to cursor](RunToCursor.md).

MSVC /Zs passed sixteen distinct sources: RunToCursor, Debugger, Engine,
DebugInspection, Plugins, RunToCursorUI, DebugExecutionUI, AdvancedDebugUI,
CommandUI, Commands, run_to_cursor_tests, debug_inspection_tests, commands_tests,
module_tests, debug_tests and managed_debug_tests. Debugger and CommandUI passed
again after final pending-request guards and prequeue input-budget checks.
Assertions specify original/disabled breakpoint preservation, wire mapping,
existing destination reuse/collisions/capacity, context/verification/budget bounds,
signed actual IDs, deferred events, stop/acknowledgement ordering, nullable hit
reports, revisioned repair and uncertainty. No test object/DLL/executable was
built or executed; assertions, transport races and runtime behavior remain unexecuted.

The actual CyToolsCore manifest loader and all Draft 2020-12 schemas accept
187 operations. Data checks cover mandatory document/source/breakpoint/debug
guards, typed lease/verification/repair/actual Continue outcomes, forbidden fields,
legacy states, permissions, noncancellable metadata, plugin/menu/default/custom
keymap exports and seven English/French labels. Earlier package/document/Git/
worktree/hierarchy/preset/annotation/Cargo/Rust/Java/HCR/data/value/execution/
instruction/step-in/goto data checks still pass. These do not execute native
transitions, source-byte equality, transport settlement or SDK Runtime.
verify_sources.py passed 42 Python and 17 JSON files. git diff --check and
whitespace checks passed, including 226 untracked publishable text files.
Production CMake configuration passed with BUILD_TESTING=OFF and explicit CyUI
modules; demo/gallery/tests remain disabled.

Windows x64/MSVC built production CyCode/core/CLI with BUILD_TESTING=OFF;
CyUI audio/CEF remained disabled and no fixture/regression target was built. No dependency, executable target or CyUI module was added. No CyCode process
was running when the root production executable was updated. It matches the
final build: 15,743,488 bytes, SHA-256
`0B23D6A7BC6A23F31824D1137E22F65FD00364C7BEBD9AD15F32FC1C51221479`.

Actual adapter/cleanup behavior, source/binary mismatch, concurrent events/threads,
late transport replies, SDK/plugin Runtime and keyboard/scrolling/themes/DPI remain
unexecuted during the Kaspersky native-test suspension. Linux/macOS remain
unverified. No application, CLI service, debugger/debuggee, generated project or
native regression was launched. No antivirus/quarantine change, commit, push or
release was performed.

Set next statement (unreleased, 2026-11-04): DebugTargets now supplies both target
families through one UI-free implementation, with a StepInTargets compatibility
alias and one shared UI table. The DAP owner queries actual destinations in the
selected frame source, privately preserves/compares bounded adapterData, issues
separate signed-ID-safe catalogues and executes one explicit goto. Raw target IDs
and source adapterData remain private. Captured session/pause/thread/frame/source
guards and consumed handles protect SDK/MCP, ABI2 and desktop requests. This moves
the next instruction and can skip/repeat code; it does not run to the cursor.
The owner preserves an early actual stopped event, or invalidates inspection and
waits with pendingStop. A missing event after 15 seconds becomes unconfirmed;
there is no automatic resume, retry, rollback or source Undo. See
[Set next statement](GotoTargets.md).

MSVC /Zs passed for seventeen distinct sources: DebugTargets, DebugExecution,
DebugInspection, Debugger, Plugins, GotoTargetsUI, StepInTargetsUI,
DebugExecutionUI, AdvancedDebugUI, DebugUI, CommandUI, Commands,
goto_target_tests, step_in_target_tests, debug_execution_tests,
debug_inspection_tests and module_tests. DebugTargets passed again after final
shared error-text adjustments. Native assertions specify selected/virtual source
metadata, private opaque-data comparison, context/pending-state rejection,
signed/issued identity isolation, bounds, required actual destination lines,
refresh/expiry, actual empty results and GUI context/option isolation. Existing
step-in and execution-epoch assertions still compile against that common owner.
No native assertion, test object, fixture DLL or regression executable was built
or executed by these checks; event/deadline and VM behavior remain unexecuted.

The actual CyToolsCore manifest loader and all Draft 2020-12 schemas accept
185 operations. Data examples cover the new query/mutation, mandatory observed
context, selected-source metadata, typed goto/actual range/instruction references,
pending/acknowledgement outputs, forbidden raw/source/stepping fields,
permissions, noncancellable execution metadata, plugin/menu exports and nine
English/French labels. Earlier package/document/Git/worktree/hierarchy/preset/
annotation/Cargo/Rust/Java/HCR/data/value/execution/instruction/step-in checks
still pass. Live equality, aggregate budgets, handle/event lifecycle and deadlines
are native behavior, not executed schema guarantees. verify_sources.py passed
for 42 Python and 17 JSON files; whitespace includes 221 untracked publishable
text files.

Windows x64/MSVC configured and built production CyCode/core/CLI with
BUILD_TESTING=OFF. CyUI demo/audio/gallery/tests/CEF remained disabled; no test
fixture or regression target was built. StepInTargets.cpp was replaced by the
common DebugTargets.cpp implementation, with its compatibility header retained;
no dependency, CyUI module or executable target was added. CyCode was not running
when its root production executable was updated. It matches the final build:
15,680,512 bytes, SHA-256
`C704E3959C6EE694DD6C7DB572E01AEB93F1009BEF369A33B710C11F70477706`.

Actual adapter/VM moves, source/binary mismatch, event/deadline/concurrent thread
behavior, SDK/plugin Runtime and keyboard/scrolling/themes/DPI remain unexecuted
during the Kaspersky suspension. Linux/macOS remain unverified. No application,
CLI service, debugger/debuggee, generated project or native regression was launched.
No antivirus/quarantine change, commit, push or release was performed.

Targeted step-in (unreleased, 2026-11-04): the common DAP worker now queries
actual stepInTargets for an explicitly observed selected pause/thread/frame and
executes an issued choice with one stepIn. A bounded native catalogue keeps
signed adapter IDs private, rechecks query response context and expires references
on context/capability changes, refresh or execution submission. UI/Run/palette,
SDK/MCP and ABI2 plugins share that owner and existing execution options/outcomes.
The GUI rejects stale asynchronous results/catalogues, uses stable row identities,
shows actual labels/positions and requires explicit selection. Source Undo is
unchanged; no dependency, CyUI module or new executable target was added. See
[Targeted step-in](StepInTargets.md).

MSVC /Zs passed for fifteen distinct sources: StepInTargets, DebugExecution,
DebugInspection, Debugger, Plugins, StepInTargetsUI, DebugExecutionUI,
AdvancedDebugUI, DebugUI, CommandUI, Commands, step_in_target_tests,
debug_inspection_tests, debug_execution_tests and module_tests. Debugger,
StepInTargetsUI and step_in_target_tests passed again after final adjustments.
Native assertions specify signed IDs, actual empty results, duplicate IDs versus
labels, context/capability changes, refresh/expiry, count/text/response bounds,
range validation, raw-ID isolation and shared GUI options/captured guards.
No native assertion, test object/DLL/executable, fixture, debugger or GUI was run
or built by these syntax checks.

The actual CyToolsCore manifest loader and all Draft 2020-12 schemas accept
183 operations. Data examples cover both new operations, mandatory observed
context, typed catalogue/target/range and acknowledgement outputs, unknown/raw
field rejection, legacy field isolation, permissions, execution cancellation
metadata, plugin/menu exports and nine English/French labels. Earlier package,
document, Git/worktree, hierarchy, preset, annotation, Cargo/Rust/Java/HCR,
data/value/execution/instruction schema checks still pass. Capability/context
equality, aggregate byte budgets, handle lifecycle and event behavior remain
native assertions, not executed schema guarantees. verify_sources.py passed
for 42 Python and 17 JSON files; whitespace includes 217 untracked publishable
text files.

Windows x64/MSVC configured and built production CyCode/core/CLI with
BUILD_TESTING=OFF; CyUI demo/audio/gallery/tests/CEF remained disabled. No test
fixture or regression target was built. CyCode was not running when its root
production executable was updated. It matches the final build: 15,656,960 bytes,
SHA-256 `07D516E913603CF2FA721A9E0778FE79C6D411E78805A5E78D9B7C89464D9736`.

Real CodeLLDB/NetCoreDbg/java-debug/contributed adapters, SDK/plugin Runtime,
keyboard/scrolling/themes/DPI, debugger side effects/timeouts/concurrency and
Linux/macOS remain unexecuted during the Kaspersky suspension. No application,
CLI service, JVM, generated project, fixture or native regression was launched.
Antivirus/quarantine settings were unchanged; no commit, push or release occurred.

Instruction breakpoints (unreleased, 2026-11-04): Windows x64/MSVC configured and
built production CyCode/core/CLI with BUILD_TESTING=OFF. The shared DAP worker
now applies bounded session-only full-list replacements with explicit session/
stop/revision guards, enabled-to-wire mapping, capability-gated conditions/hit
counts and actual verification, signed IDs and relocated references/offsets.
Bounded pre-acknowledgement events are reconciled by ID; failed/ambiguous mutations
retain the last known list marked unsynchronized. Data breakpoints reuse the
common verification parser with their existing ID bounds preserved. Disassembly
results capture their inspection context, invalid rows disable direct addition,
and editable drafts retain stable row identities. SDK/MCP and ABI2 requests share
the same service and its noncancellable outcome. No process addresses are persisted,
and no dependency, CyUI module or extra executable was added. See
[Instruction breakpoints](InstructionBreakpoints.md).

MSVC /Zs passed for twelve distinct sources: InstructionBreakpoints,
DebugInspection, DataBreakpoints, Debugger, Plugins, InstructionBreakpointsUI,
DebugUI, AdvancedDebugUI, instruction_breakpoint_tests, debug_inspection_tests,
data_breakpoint_tests and module_tests. Eleven affected sources were checked again
after the final signed-ID, stable-row/context and verification assertions. No native
regression assertion, debugger target, fixture service or GUI was executed; no test
object, fixture DLL or test executable was built. The new assertions belong to the
existing debugger target, with captured-draft assertions in the module source.
They specify enabled mappings, exact reference/offset pairs, capability/revision
rejection, duplicate targets/verification IDs, pending/pre-ack/relocated/removed
verification, signed IDs, unknown events, failed replacement/clear/reset, count/
byte/deferred-event bounds and invalid disassembly markers.

The actual CyToolsCore manifest loader and all Draft 2020-12 schemas accept
181 operations. Data examples check required session/stop/revision, count/text/
offset limits, typed actual/null-disabled/uncertain outputs, legacy state omission,
signed IDs, process-only permissions, the noncancellable handler, plugin export
and 13 English/French control labels. Duplicate/aggregate-budget/capability/event
behavior remains native validation, not a JSON Schema execution claim. Earlier
package/draft/worktree/hierarchy/preset/annotation/Cargo/Rust/Java/HCR/data/value/
execution schema checks still pass. verify_sources.py passed for 42 Python and
17 JSON files; whitespace includes 212 untracked publishable text files.

CyCode was not running when its root production executable was updated. It
matches the final Windows build: 15,631,872 bytes, SHA-256
`D4F465F4A1DC3024B10160A40D7DCDD11D349E11BDDA30E647A37F3D9CDF6449`.
No visible application, SDK Runtime/worker, fixture/compiler test target or native
regression executable was launched. Antivirus/quarantine settings were unchanged;
no commit, push or release was performed.

Real CodeLLDB/NetCoreDbg/java-debug/plugin behavior, protected/unloaded code,
aliases/ID reuse, actual instruction patching, conditions/hit semantics, late events,
concurrency, SDK/plugin runtime and keyboard/Unicode/themes/density/DPI remain
unverified during the Kaspersky suspension. Linux/macOS compilation/execution and
broader mode/symbol re-resolution remain pending. Source/data checks and production
compilation do not establish those runtime behaviors.

Advanced execution controls (unreleased, 2026-11-04): Windows x64/MSVC
reconfigured and built production CyCode/core/CLI with BUILD_TESTING=OFF. Shared
DebugExecution plans now validate forward granularity/singleThread options,
reverse step/Continue and selected-frame restart against actual capabilities and
observed contexts. Legacy requests pin omitted context under the queue lock;
new reverse/restart operations require explicit references. Current-frame presence
and canRestart are respected. The existing DAP worker records bounded actual
acknowledgements and unconfirmed outcomes; its execution epoch preserves rapid
new stopped events while allowing same-pause cache invalidation. GUI controls,
existing step shortcuts, Run/palette actions, SDK and ABI2 host exports share that
owner. No recording engine, dependency, CyUI module or extra executable was added.
See [Execution controls](DebugExecution.md).

MSVC /Zs passed for twelve distinct sources: DebugExecution, DebugInspection,
Debugger, Plugins, DebugExecutionUI, DebugUI, AdvancedDebugUI, CommandUI, Commands,
debug_execution_tests, debug_inspection_tests and module_tests. The final UI switch
and wrapped-help adjustments were checked again before the final incremental
production build. No regression assertion was executed; no test object, fixture
DLL or test executable was built. The new source joins the existing debugger
target, and module assertions specify GUI option/context capture without invoking
those fixtures. Cases cover legacy default wire arguments, capabilities, stale
session/stop/thread/frame, restart hints, malformed options, actual/missing
thread-continuation flags, response bounds and immediate-stop ordering.

The actual CyToolsCore manifest loader and Draft 2020-12 schemas accept
180 operations. Examples validate legacy and required contexts, input field
isolation, integer/option bounds, typed lastExecution states, actual optional
thread reports, process-only permissions, seven noncancellable handlers,
plugin/menu exports and 17 English/French control labels. Capabilities, equality
with live native context and event ordering are native checks, not schema runtime
claims. All earlier package/draft/worktree/hierarchy/preset/annotation/Cargo/Rust/
Java/HCR/data-breakpoint/value-editing data checks still pass. verify_sources.py
passed for 42 Python / 17 JSON files; whitespace includes 207 untracked publishable
text files.

CyCode was not running when its root production executable was updated. It
matches the final Windows build: 15,581,696 bytes, SHA-256
`3D5A1423BED51C8ECDC6BF17D38E720F90C31886EF10F4546C6C5B11E71B5A81`.
No visible application, debugger/debuggee, fixture service, SDK Runtime/worker or
native regression executable was launched. Antivirus/quarantine settings were
unchanged, with no commit/push/release.

Actual CodeLLDB/NetCoreDbg/java-debug/contributed capabilities, recording/reverse
execution, frame restart and I/O effects, mixed thread states, timeouts/late events,
MCP/plugin runtime, keyboard/Unicode/themes/density/DPI and Linux/macOS compilation
or execution remain unverified during the Kaspersky native-test suspension. The
selected-context UI is not a complete non-stop per-thread inspector. Source/data
checks and production compilation do not establish these runtime behaviors.

Debugger value/expression/memory editing (unreleased, 2026-11-04): Windows
x64/MSVC reconfigured and built the production CyCode/core/CLI targets with
BUILD_TESTING=OFF. The existing DAP worker now owns capability-gated setters,
explicit session/stop/frame guards, current-frame presence validation,
expected-byte preflight, allowPartial=false writes, read-back and typed
actual/partial/rejected/unconfirmed outcomes. A separate execution epoch separates
same-pause cache invalidation from resumed execution. Attempted changes invalidate
inspection, and DAP memory events also refresh references. Desktop forms capture
their original context, respect readOnly hints and use stable localized control
IDs. SDK/MCP and permission-checked ABI2 host requests share that same owner.
No dependency, CyUI module or additional test executable was added. See
[Value and memory editing](DebugValueEditing.md).

MSVC /Zs passed for nine distinct sources: DebugMutations, DebugInspection,
Debugger, Plugins, DebugMutationsUI, DebugUI, AdvancedDebugUI,
debug_mutation_tests and debug_inspection_tests. The three final native/UI
adjustments were checked again before the final incremental production build.
The new regression source joins the existing debugger target but no native
assertion, test object, fixture DLL or test executable was built or run. Its
assertions specify capabilities, explicit guards/frame mismatch, readOnly/method
preference, byte/base64 order and padding, bounds, malformed responses, missing
versus partial byte counts, expired-reference omission and hexadecimal input.

The actual CyToolsCore manifest loader and all Draft 2020-12 schemas accept
177 operations. Data examples validate the three new required context contracts,
text/byte bounds, typed lastMutation outcomes, legacy state omission, process-only
permissions, noncancellable handlers, plugin exports and 18 English/French control
labels. Cross-array equal length and live context equality are native checks,
not claims about JSON Schema execution. Earlier package/draft/worktree/hierarchy/
preset/annotation/Cargo/Rust/Java/HCR/data-breakpoint data checks still pass.
verify_sources.py passed for 42 Python / 17 JSON files, and whitespace checks
include 202 untracked publishable text files.

CyCode was not running when the root production executable was updated. It
matches the final Windows build: 15,558,144 bytes, SHA-256
`233ABA9F6FE7C52BD6C60E6CAC1B7A77C6009BB8D4D4631487112A3972682F5B`.
No visible application, debugger/debuggee, fixture service, SDK Runtime/worker
or native regression executable was launched. Antivirus/quarantine settings
were unchanged, with no commit/push/release.

Actual CodeLLDB/NetCoreDbg/java-debug/contributed adapters, target expression
evaluation, memory protection/partial writes, timeouts/late events, concurrent
clients and keyboard/Unicode/themes/density/DPI remain unverified during the
Kaspersky native-test suspension. Plugin/MCP runtime acceptance and Linux/macOS
compilation/execution also remain pending. Source/data validation and production
compilation do not establish these runtime behaviors.

Data breakpoints (unreleased, 2026-11-04): Windows x64/MSVC configured and built
the production CyCode/core/CLI targets with BUILD_TESTING=OFF. DataBreakpoints is
a UI-free bounded registry on the existing DAP worker, shared with the native UI,
SDK and ABI2 host requests. It implements actual capability-gated info/set requests,
session/pause handles, complete-list revision guards, real verification/events and
explicit uncertain mutation state. DAP invalidation is now advertised/handled
through the shared inspection-generation path. No external dependency or CyUI
module was added; target IDs remain session-only. See [Data breakpoints](DataBreakpoints.md).

MSVC /Zs passed for nine distinct sources: DataBreakpoints, DebugInspection,
Debugger, AdvancedDebugUI, DebugUI, Plugins, Application, data_breakpoint_tests
and debug_inspection_tests. Final byte-budget/reset assertions and uncertainty
labels were checked again after review. No native regression assertions were
executed, and no test objects/DLLs/executables were built. New assertions cover
opaque/null identities, frame/container arguments, stale/cross-session handles,
mode/condition checks, duplicate targets, revision conflicts, failed/real/deferred
verification, removal, resume-vs-installed lifetime, clear, default-mode omission,
128-handle/1-MiB bounds and reset uniqueness.

The actual CyToolsCore manifest loader and all schemas accepted 174 operations. New data examples check required session/stop/revision guards, issued-ID shapes,
typed unavailable/verified/uncertain state, limits, process-only permissions,
noncancellable replacement and 15 English/French labels. Earlier package/draft/
worktree/hierarchy/preset/annotation/Cargo/Rust/Java/HCR data checks still pass.
verify_sources.py passed for 42 Python / 17 JSON files; whitespace includes 197
untracked publishable text files.

CyCode was not running when the root production executable was updated. It
matches the final build byte-for-byte: 15,509,504 bytes, SHA-256
`23064D70430AEB437211CA2B029DE2BF605E441220738ACD91ED6465DCCDB60A`.
No visible app, debugger target, fixture service, SDK Runtime/worker or native test
executable was launched. Antivirus/quarantine settings were unchanged; no push.

Actual CodeLLDB/NetCoreDbg/Java/contributed-adapter hardware behavior, expressions,
read/write/condition/hit semantics, resource exhaustion, timed-out/late side effects,
cross-client races and GUI/keyboard/Unicode/themes/density/DPI remain unverified.
SDK/plugin runtime acceptance and Linux/macOS compilation/execution also remain
pending. Source/data checks and production compilation are not runtime proof.

Java manual Hot Code Replace (unreleased, 2026-11-04): source/data and MSVC /Zs
checks passed for ten modified native/UI/regression sources, without generating
test objects/DLLs/executables or executing those assertions. The actual CyToolsCore
manifest loader and Draft 2020-12 schema checks accept 172 operations, including
session/operation-ID bounds, typed reload/event/diagnostic outputs, legacy state
shapes, process permissions, independent matched cancellation and eleven English/
French labels. Earlier Java/Rust/Cargo/annotation/preset/hierarchy/worktree/draft/
package data checks still pass. verify_sources.py validates 42 Python / 17 JSON
files; whitespace validation includes 193 untracked publishable text files.
The three final session/UI regression sources and the three final JDT wire/helper
sources were rechecked with /Zs after review. The JDT boolean is encoded as the
single positional argument `[false]`, rather than a scalar JSON-RPC parameter.

Windows x64/MSVC configured and built the production CyCode/core/CLI targets with
BUILD_TESTING=OFF; the final build includes the positional wire correction and
fresh session identities. The root CyCode.exe was updated only after confirming
that CyCode was not running. It matches the final production build byte-for-byte:
15,460,352 bytes, SHA-256
`4507FDE5C01675ED910F4D48EB450FE6E7568760780FAD5EFF46D86BFC797DF1`. Build/cache/tool/data directories and
private dependency checkouts are not publication inputs. No push or release.

The implementation requests a fixed incremental JDT build before redefineClasses,
checks saved workspace document identity/revisions and DAP session/backend epochs,
retains cooperative build cancellation until response/deadline and rejects adapter
errorMessage even inside a successful envelope. Empty class lists are unchanged.
Stack/reference invalidation, actual diagnostics and asynchronous inspection remain
on the shared native owner. These are implemented paths, not runtime proof.

Actual JVM compilation/reload, imported JDT source/output matching, structural
change rejection/partial effects, cooperative cancellation/timeouts, session races,
SDK/plugin/GUI interactions, keyboard/themes/density/DPI and Linux/macOS remain
unexecuted. No native test executable, JVM, fixture service, SDK Runtime/worker or
visible app was launched. No antivirus/quarantine setting was changed. See
[Java debugging](JavaDebugging.md) for prerequisites and known boundaries.

Java JDWP attach (unreleased, 2026-11-04): Windows x64/MSVC configured and built
production CyCode/core/CLI with BUILD_TESTING=OFF. The existing Java/JDT LS and DAP
owners now attach to an explicit local/remote JVM endpoint, separately from launch
class/runtime settings. Profiles retain a typed host/port/timeout with legacy local
defaults; attach sends endpoint/source context, records the requested target and
keeps existing detach semantics. Java PID ambiguity and target-terminal reverse
requests are rejected. The GUI has localized endpoint fields and a correct Java
badge; obsolete task guidance was updated. No external library, CyUI module,
native test executable, plugin ABI, installer or new permission was added.

MSVC /Zs passed for 12 sources: JavaDebug, DebugAdapters, Debugger, DebugUI,
ProjectTasksUI, Application, Engine, Plugins, debug_inspection_tests, debug_tests,
module_tests and unreal_extension_tests. The final debug_tests persistence additions
were checked again with /Zs after their edit. No test object/DLL/executable was
generated and no assertion was run. Source checks passed for 42 Python and 17 JSON
files. The actual CyToolsCore loader accepted all 170 operations/schemas. New
endpoint/PID branches, local/remote/IPv6/scoped host examples, bad bounds/types,
legacy/current profile and status outputs, schema dictionary isolation, unchanged
permissions and eight EN/FR labels passed with previous contract examples. Those
checks did not instantiate Runtime/worker, resolve DNS, connect a socket or start
a language server, JVM, build fixture or native/CLI/GUI service.

git diff --check and whitespace checks on 193 untracked publishable text files
passed. No CyCode process was running when
the root executable was refreshed and matched to the final production binary:
15,426,560 bytes, SHA-256
795DBA1AC851A03EEC9213E50ECC7759577FBDF16ADACE2BE3C35708CFC9C237.

Endpoint/payload/PID/owner-routing/persistence and GUI draft assertions extend
existing opt-in native targets and have **not been executed**. Real JVM attach,
local/remote/IPv6/DNS/tunnel behavior, source binding, breakpoint/stack/variable
inspection, detach/resume, timeout/reconfiguration/cancellation, keyboard/themes/
densities/DPI and Linux/macOS remain unverified. Data contracts and Windows
compilation do not establish runtime acceptance. HCR, JPMS/Android and virtual
JDT/JAR navigation remain separate work. No native acceptance executable, compiler
probe, fixture, SDK Runtime, application or CLI service was launched. Antivirus
settings/quarantine and sibling repositories were preserved; no commit, push,
archive or release occurred. See [Java debugging](JavaDebugging.md).

Java launch debugging (unreleased, 2026-11-04): Windows x64/MSVC configured and
built production CyCode/core/CLI with BUILD_TESTING=OFF. The reserved builtin.java
provider uses the existing Java language owner for the fixed JDT LS debug-session
command and the existing Debugger for a bounded loopback DAP connection. Actual
standalone/Maven/Gradle main/runtime profiles, native terminal ownership, typed
options, Java wire-argument encoding and backend-epoch invalidation share the GUI,
native/plugin host and SDK services. Native/.NET/plugin stdio paths remain present.
No external library, CyUI module, Python backend, plugin ABI, automatic installer
or native test executable was added.

MSVC /Zs passed for 12 sources: LoopbackStream, JavaDebug, LanguageClient,
LanguageService, Debugger, Engine, ProjectTasks, Languages, DebugUI, Application,
debug_tests and debug_inspection_tests. These syntax-only checks generated no
test object/DLL/executable and executed no native assertion. Source checks passed
for 42 Python and 17 JSON files. The real CyToolsCore loader accepted all 170
operations and their schemas. Java provider/profile/state/project outputs,
conditional typed options, invalid bounds/fields, unchanged permissions and three
EN/FR labels passed, alongside prior contract examples. No SDK Runtime/worker,
language server, JVM, DAP connection or app/CLI service was used by these checks.

git diff --check and whitespace checks on 193 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched to the final production build:
15,416,832 bytes, SHA-256
A64034DC8C929E0DF38C8F04EA2C19B7C090A3AC62C3969E67131A3B8BC6251B.

Native option/capability/argument/environment/catalogue assertions extend existing
opt-in debugger test sources and have **not been executed**. No JDK/JDT LS/debug
add-on, Maven/Gradle/wrapper, generated project, fixture server, native test or
visible application was launched or installed. Actual DAP startup, argument
round-trip, classpath/source binding, stepping/variables/breakpoints, termination,
reconfiguration/cancellation, GUI keyboard/themes/densities/DPI and Linux/macOS
remain unverified. JDWP attach, HCR, JPMS/Android and virtual JDT/JAR navigation
remain separate work; the adapter catalogue does not certify installed tools.
No antivirus setting/quarantine, commit, push, archive or release was changed.
See [Java debugging](JavaDebugging.md) for setup and boundaries.

Named installed Rustup toolchains (unreleased, 2026-11-04): Windows x64/MSVC
configured and built production CyCode/core/CLI with BUILD_TESTING=OFF.
RustToolchain supplies bounded symbolic-name and literal argv/environment plans;
ProjectTasks and the existing LanguageService own all actual process trees.
Task caches include the selected name. Explicit analysis snapshots reuse local
preference guards, retain unresolved names/raw base settings and derive matching
sysroot/selection variables. Installed-default analysis requests Rustup's analyzer
component; explicit user server argv remains wrapped in that context. Empty names
preserve automatic behavior. No discovery subprocess, installer, external library,
CyUI module, Python backend or native C ABI change was introduced.

MSVC /Zs passed for 15 sources: RustToolchain, CargoBuild, RustAnalysis,
ProjectTasks, LanguageService, LanguagePreferencesEngine/LanguagePreferences,
ProjectTasksUI, LanguageSettingsUI, Engine, Plugins and existing Cargo/analysis/
project-task/lifecycle regression sources. Those syntax-only checks generated
no test object/DLL/executable and ran no native assertion. Source checks passed
for 42 Python and 17 JSON files. The real CyToolsCore manifest loader accepted
all 170 operations and schemas. New eight-task/analysis/preference examples,
legacy/default models, named bounds (including trailing newlines), unchanged
permissions and four EN/FR labels passed, alongside previous contract checks.
No SDK Runtime/worker, Rustup, Cargo or analyzer was invoked by those checks.

git diff --check and whitespace checks on 188 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched against the final production build:
15,377,408 bytes, SHA-256
F8C40E07F604F09072B6A0E4ADEE52F9D4D27B8EB17DB0FC037F0A62BF2242FF.

Native name/command-separator/no-install/environment/cache/analyzer-argv/sysroot
and disabled-preference assertions extend existing opt-in project-task/lifecycle
targets and have **not been executed**. No toolchain/component installation,
Rustup/Cargo/compiler/analyzer/fixture process, application window or CLI service
was launched. Actual toolchain/component availability/fallback, compilation/
analysis coherence, cancellation, Unicode paths, GUI keyboard/themes/DPI and
Linux/macOS remain unverified. Production compilation and schemas do not establish
runtime acceptance. Installed-toolchain listing/management, arbitrary paths and
cross-target runners remain separate work. No antivirus setting/quarantine was
changed; no commit, push, archive or release occurred.
See [Rust toolchains](RustToolchains.md).

Cargo-to-Rust analysis snapshots (unreleased, 2026-11-04): Windows x64/MSVC
configured and built production CyCode/core/CLI with BUILD_TESTING=OFF. The
native RustAnalysis helper validates manifest/features/resolution data and derives
matching initialization/configuration options while retaining base settings.
Project inspection supplies a data-only selection. The existing language service,
epoch/process owner, preference revision/file locks and ABI2 JSON host are reused.
The desktop supports session-only or remembered application, removal/defaults/
reload and review of an active session override ahead of older saved settings.
No external dependency, CyUI module, Python server model or C ABI change was added.

MSVC /Zs passed for 15 implementation/UI/regression sources: RustAnalysis,
LanguagePreferences/Engine, LanguageService, ProjectTasks/UI, LanguageSettingsUI,
Engine, Application, Plugins, rust_analysis_tests, language_lifecycle_tests,
project_tasks_tests, language_extension_tests and extension_fixture.
LanguageSettingsUI passed an additional syntax check after the final session-
override draft selection correction. No test objects/DLLs/executables or native
assertions were produced/run by these syntax-only checks. Source checks passed
for 42 Python and 17 JSON files. The real CyToolsCore manifest loader accepted
all 170 operations/schemas; additive configure/inspect/preference examples,
legacy profiles, nullable removal, bounds, unchanged permissions and eight EN/FR
labels passed alongside previous contracts. No SDK Runtime/worker was started.

git diff --check and whitespace checks on 185 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched against the final production build:
15,367,680 bytes, SHA-256
88023796D44898786A1C3F7FE2EEDCDFAA988976E40D205A8BA1FFFE80BECA22.

New mapping, dual-settings, immutable-base/removal, disabled/read-only policy,
path/size/foreign-symlink, preference-conflict and reopen assertions extend the
existing lifecycle test target and have **not been executed**. No rust-analyzer,
Cargo task, generated Rust binary, fixture process, application window or CLI
service was launched. Actual backend feature import/resolution, restart/epoch
behavior, multi-instance coordination, GUI keyboard/themes/DPI and Linux/macOS
acceptance remain pending. Compilation/schemas do not establish runtime parity.
Package/target/custom-profile analysis parity and automatic adoption of later
task edits are outside this mapping. No antivirus setting/quarantine was changed;
no commit, push, archive or release occurred. See [Rust analysis](RustAnalysis.md).

Cargo workspace/features/profile/target controls (unreleased, 2026-11-04):
Windows x64/MSVC configured and built production CyCode/core/CLI with
BUILD_TESTING=OFF. CargoBuild supplies shared native argv validation, bounded
format-version 1 workspace metadata and package/kind executable identity guards.
ProjectTasks retains process/cancellation/terminal ownership and tracks member/
workspace manifests, workspace locks and ancestor config/toolchain inputs.
Changed options or incomplete operations invalidate cached runnable artifacts.
CyUI module selection, external dependencies, language-server defaults and the
native plugin ABI layout remain unchanged.

MSVC /Zs passed for eight sources: CargoBuild, ProjectTasks, ProjectTasksUI,
Engine, Application, Plugins, cargo_build_tests and project_tasks_tests. This
syntax-only check produced no object, DLL or test executable and ran no native
assertions. Source checks passed for 42 Python and 17 JSON files. The actual
CyToolsCore manifest loader accepted 170 operations and all schemas; eight
additive task input schemas, package outputs/legacy models, bounds, permissions
and 15 EN/FR labels passed example checks alongside previous contracts. No SDK
Runtime/worker or independent Python Cargo parser was used.

git diff --check and whitespace checks on 181 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched against the production build:
15,340,032 bytes, SHA-256
0E2FE0D9127F930ED96995E0CA250200DE864EDF96E84F3056E262FB6B50DAD7.

Cargo option/model/cache/path/executable assertions extend the existing opt-in
project-task target and have **not been executed**. No Cargo invocation, Rust
fixture/debuggee, application window, native acceptance suite or CLI service was
launched. Actual workspace/default-member/feature/profile resolution, executable
examples and debugging, cancellation/failure behavior, UI keyboard/scroll/themes/
DPI and Linux/macOS remain unverified. Production compilation and schemas do not
establish that runtime acceptance. No antivirus settings/quarantine were changed;
no commit, push, archive or release occurred. See [Cargo workspaces](CargoBuilds.md)
for scope and remaining toolchain/framework/analysis limitations.

Annotated LSP text edits and plugin refactoring services (unreleased, 2026-11-04):
Windows x64/MSVC configured and built the production CyCode/core/CLI with
BUILD_TESTING=OFF. Native annotations retain effective edit/file groups and
passive labels/descriptions; issued IDs are qualified by the change plan.
Required acknowledgements are checked before buffer mutation, alongside existing
revision/disk guards and Undo. Annotated desktop corrections open the shared
preview. SDK schemas remain additive and the JSON plugin host now exports
read-only refactoring prepare/preview plus permission-checked apply/undo.
CyUI module/dependency selection and the native C ABI layout are unchanged.

MSVC /Zs passed for 19 implementation/UI and existing regression-target sources,
including ChangeAnnotations, TextEdits, Semantic, CodeActions, LanguageClient/
Service, SemanticUI/Application, CompletionEngine, Plugins and core/code-action/
completion/semantic/workflow-UI/extension fixtures. SemanticUI was checked again
after the final label-tooltip change. No test object, DLL or executable was
generated or run. Source checks passed for 42 Python and 17 JSON files. The real
CyToolsCore manifest loader accepted all 170 operations and all schemas; new
annotation input/output, legacy shape, acknowledgement bounds, permission and
EN/FR examples passed, along with prior package/draft/Git/hierarchy/preset
contracts and GUI/core no-test build plans. No Runtime, worker or native service
was started by those checks.

git diff --check and whitespace checks on 177 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched against the production build:
15,301,120 bytes, SHA-256
9AF656158285FD13A8F6D43E15E631BD8660FE82D555F3AC649111F0CBC0B4F1.

Native annotation/reference/confirmation assertions, actual backend negotiation,
annotated/versioned fixes and rename, no-op grouping, atomic apply/undo, plugin
exports/permissions/read-callback restrictions, MCP invocation, checkbox/keyboard/
focus behavior, themes/densities/DPI and Linux/macOS have **not been executed**
for this milestone. Assertions extend existing core/code-action/workflow-UI/
extension targets without another runner. Source/schema checks and production
compilation do not establish runtime acceptance. No application window, test
binary, fixture server, debuggee or CLI service was launched; no antivirus
setting/quarantine was changed and no commit, push, archive or release occurred.
See [annotated changes](ChangeAnnotations.md) for exact scope, bounds and the
remaining command/resource-refactoring limitations.

Editor/image session views (unreleased, 2026-11-04): Windows x64/MSVC configured
and built the production CyCode/core/CLI with BUILD_TESTING=OFF. Optional versioned
view metadata preserves legacy records. The existing editor restores wrap,
visible folds and document scroll anchors after rendering, with fingerprint,
input/command and bounded-capture guards. ImageView restores filtering and
Fit/manual camera settings after decoding/viewport availability; changed source
dimensions fall back to Fit. The final build includes the distinction between
already committed widget transactions and new user input, and fingerprints use
the actual native editor text/revision. No new CyUI module/dependency, public SDK
operation, native-plugin ABI or separate editor/folding engine was introduced.

MSVC /Zs passed for 14 implementation/UI and existing opt-in test-target sources
after the final source changes: WorkspaceSession.cpp, SessionViewsUI.cpp,
SessionUI.cpp, ImageView.cpp, ImagesUI.cpp, RecoveryUI.cpp, Application.cpp,
CommandUI.cpp, DocumentDraftsUI.cpp, workspace_session_tests.cpp,
session_ui_tests.cpp, workflow_ui_tests.cpp, image_tests.cpp and core_tests.cpp.
No test object, DLL or executable was generated or run. Source checks passed for
42 Python and 17 JSON files. Existing real CyToolsCore loader/schema checks still
accepted all 170 operations; prior package/draft/Git/hierarchy/preset contract
examples and GUI/core no-test build plans passed. These SDK examples do not
execute the new session views; no Runtime, worker or native service was started.

git diff --check and whitespace checks on 173 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched against the production build:
15,271,424 bytes, SHA-256
4531A0CCF86B493BD628AF0AF43C392EF72C189D1468FF05740CB455516822EE.

Actual native metadata persistence/leases/concurrency, legacy session selection,
fold/wrap/scroll restoration, recovered drafts, Undo preservation, user-input
precedence, asynchronous image framing/filtering/reload, resized/DPI viewports,
theme/density fixtures, performance benchmarks and Linux/macOS have **not been
executed** for this milestone. New assertions extend the existing core,
workflow-UI and image targets without another runner. Source/schema checks and
production compilation do not establish runtime acceptance. No application
window, test binary, debuggee or CLI service was launched; no antivirus setting/
quarantine was changed and no commit, push, archive or release occurred. See
[workspace sessions](WorkspaceSessions.md) for capture budgets, hidden nested-fold
limits, compatibility and remaining acceptance.

Incremental semantic token transport (unreleased, 2026-11-04): Windows x64/MSVC
configured and built the production CyCode/core/CLI with BUILD_TESTING=OFF.
The existing native worker now negotiates full/delta responses, reconstructs
integer-array edits against immutable bases and retries one full request after
delta failures within the original deadline. LRU bounds, document close/reopen,
restart/refresh invalidation and generation guards share the existing desktop,
SDK and native-plugin path. No public operation, permission, C ABI layout, CyUI
module or third-party dependency changed.

MSVC /Zs passed for nine implementation/UI and existing opt-in test-target sources
after the final source changes, including SemanticTokens.cpp, LanguageClient.cpp,
LanguageService.cpp, Highlighting.cpp, HighlightUI.cpp, semantic_token_tests.cpp,
semantic_highlight_tests.cpp, language_lifecycle_tests.cpp and core_tests.cpp.
No test object, DLL or executable was generated or executed. Source checks passed
for 42 Python and 17 JSON files. The real CyToolsCore loader still accepted all
170 operations; all schemas and prior package/draft/Git/hierarchy/preset contract
examples and GUI/core no-test build plans passed. No SDK Runtime, worker or native
service was started by these checks.

git diff --check and whitespace checks on 171 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched against the production build:
15,249,408 bytes, SHA-256
540DA4021E67974878D9A7DB9991F388A11A3710F5D23844E8C785B7155F123B.

Actual full/delta negotiation, RPC/full fallback, server refresh/restart,
close/reopen and concurrent-response/deadline behavior, native reconstruction/
LRU assertions, GUI input/scroll/focus, themes/densities/DPI, Linux/macOS and
performance benchmarks have **not been executed** for this milestone. Source and
schema checks plus production compilation do not establish runtime acceptance
or measured performance improvements. The new assertions extend the existing
opt-in core test target without another runner. No test binary, debuggee, CLI
service or application window was launched; no antivirus setting/quarantine was
changed and no commit, push, archive or release occurred. See
[semantic token updates](SemanticTokenUpdates.md) for exact scope and limits.

CMake test/package/workflow preset actions (unreleased, 2026-11-04): Windows
x64/MSVC configured and built the production CyCode/core/CLI with
BUILD_TESTING=OFF. The native preset reader covers five families; the new panel
previews linked configurations, ordered steps and declared outputs before
execution. Runs share BuildOperations reservation, cancellation and deadlines.
Expected revisions guard preset changes; post-run inspection errors remain
separate from the actual process result. CyUI module selection is unchanged,
with Audio, Gallery and Demo off.

MSVC /Zs passed for 14 implementation/UI and existing regression-target sources,
including preset_action_tests.cpp, build_tests.cpp and core_tests.cpp. No test
object, DLL or executable was generated or executed. Source checks passed for
42 Python and 17 JSON files. The real CyToolsCore manifest loader accepted
170 operations; all schemas passed structural checks. The two new preset
contracts passed example, permission, revision, bounds and deadline checks;
prior package/draft/Git/hierarchy contracts and GUI/core no-test build plans
also passed. No SDK Runtime, worker or native service was started by these checks.

git diff --check and whitespace checks on 167 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched against the production build:
15,226,368 bytes, SHA-256
F764E628B0C9F0D6AC0F805E898762575BC785B672C2F18D7450B521BD9D3FE6.

Native preset parser fixtures, actual project configure/test/package/workflow
execution, cancellation, File API refresh, SDK/plugin invocation, GUI input,
scroll/focus, themes/densities/DPI and Linux/macOS have **not been executed** for
this milestone. The new regression assertions extend the existing opt-in build
test target. Compilation and schema examples do not establish runtime acceptance.
No test binary, debuggee, CLI service or application window was launched; no
antivirus setting/quarantine was changed and no commit, push, archive or release
was performed. See [CMake preset actions](CMakePresetActions.md) for exact scope,
trusted-script boundaries and remaining acceptance.

Call/type hierarchy (unreleased, 2026-11-04): Windows x64/MSVC reconfigured and
built the production CyCode/core/CLI with BUILD_TESTING=OFF. The final sources
include capability-gated LSP preparation/expansion, opaque issued-item sessions,
document/notification/backend guards, the lazy CyUI hierarchy panel, individual
call-site navigation and three read-only real SDK/native-plugin host methods.
CyUI module selection is unchanged; Audio, Gallery and Demo remain off.

MSVC /Zs passed for 12 implementation/UI and existing core-regression sources
after the final changes, including hierarchy_tests.cpp and core_tests.cpp.
No test object, DLL or executable was generated or executed. Source checks passed
for 42 Python and 17 JSON files. The real CyToolsCore manifest loader accepted
168 operations, all schemas passed structural validation, and the three new
hierarchy contracts passed example/bounds/permissions/issued-ID/EN-FR checks.
Prior Git, draft and package contract examples and GUI/core no-test build plans
also passed. No SDK Runtime, worker or native service was started by these checks.

git diff --check and whitespace checks on 163 untracked publishable text files
passed. No CyCode process was running when the root
executable was refreshed and matched against the production build:
15,153,152 bytes, SHA-256
37A83E4B4278D04C1A62436FE685B2765BE49F33E4345F4495B0CD99F823BDC9.

Actual LSP call/type responses, live-buffer/index behavior, cache concurrency,
expiry/eviction, plugin/MCP invocation, keyboard/mouse/scroll/focus, themes,
densities/DPI and Linux/macOS have **not been executed** for this milestone.
New range/item/routing/keymap assertions extend the existing opt-in core target;
syntax checks and schema examples do not establish runtime acceptance.
No test binary, debuggee, CLI service or application window was launched; no
antivirus setting/quarantine was changed and no commit, push, archive or release
was performed. See [Hierarchies](Hierarchies.md) for exact scope, limits and
remaining backend/graphical acceptance.

Multiple/nested Git repositories and linked worktrees (unreleased, 2026-11-04):
Windows x64/MSVC reconfigured and built the production CyCode/core/CLI with
BUILD_TESTING=OFF. The final rebuild includes workspace-relative path translation
for the unresolved-conflict check before issuing hunks. Repository selection,
dirty-buffer/reload scope, hunk identity checks and the Worktrees controls all
use the common native Engine. No independent Python Git implementation was added.

MSVC /Zs passed for 12 core/UI and existing opt-in VCS/hunk regression sources,
including the added git_repository_tests.cpp. Syntax checks generated no object,
test DLL or test executable. Both production targets built successfully; the
actual cache, GUI/core build plans and build logs keep native tests off.
Source checks passed for 42 Python and 17 JSON files. The real CyToolsCore
manifest loader accepted 165 operations; every schema passed structural checks.
Examples checked the six new Git discovery/worktree contracts, typed Git
repository/provider guards, permissions, cancellation/exclusive groups and the
actual pure parameter adapter, without importing/starting an SDK Runtime/client.
Prior package/draft contract examples and no-test build plans also passed.

No CyCode instance was running when the root EXE
was refreshed and matched against the production build: 15,085,568 bytes, SHA-256
A24B5E0308472D1C9496CC3FF600A38C9D9D2E7853FF7D4D4E8BA8EEBE366025.

Native Git/worktree fixtures, SDK Runtime/MCP integration, GUI input/scroll/focus,
new-window opening, lock/remove/hook behavior, themes/densities/DPI and
cross-instance concurrency have **not been executed** in this milestone.
Linux/macOS and clean-machine acceptance remain pending. New regression
assertions belong to the existing opt-in VCS target; no additional runner is
introduced. No application/CLI service/test/debuggee was launched, no antivirus
setting/quarantine was changed and no commit, push, archive or release occurred.
Compilation and schema examples do not establish runtime acceptance.
See [Git repositories and worktrees](GitWorktrees.md) for exact scope, external-root
boundaries and remaining work.

Untitled documents and Save as (unreleased, 2026-11-04): Windows x64/MSVC
configured and built the production app/core/CLI with `BUILD_TESTING=OFF`.
The final rebuild includes Engine-owned draft references, first-save/new-file
Save as, empty-draft recovery, session coordinates, sequential save dialogs and
native/MCP-originated tab synchronization. Concurrent closes use revision guards;
the GUI keeps uncommitted text in a new draft. Source models remain UI-free and
the same CodeEditor owns live text Undo/window identity.

MSVC `/Zs` passed for 18 implementation/UI/core and existing GUI-regression sources
after the last changes. No test object, DLL or executable was generated or run.
Source checks passed for 42 Python / 17 JSON files. The real CyToolsCore manifest
loader accepted all 159 operations; all schemas passed structural checks and the
three new draft/save-as/close contracts passed example/permission/cancellation
checks without a Runtime/worker. Existing package contracts and GUI/core build
plans were rechecked; both plans and the actual production cache keep tests off.

Native draft persistence, exclusive Save as, revision/concurrency behavior,
recovery and graphical workflows have **not been executed**. The new assertions
belong to existing opt-in core/resource-GUI targets, without a new runner. Undo
across Save as/rescue, modal focus/cancellation, SDK/native-originated tab changes,
multi-window restoration, themes/DPI and Linux/macOS still need actual acceptance.
No native test, MCP integration suite, debugger/debuggee or app window was launched;
no antivirus settings/quarantine were changed. Source/schema checks and production
compilation do not establish runtime acceptance. See
[Untitled documents](UntitledDocuments.md) for scope, quotas and remaining work.
Draft text restoration is explicit through Recovery; overwrite review, external
save destinations, automatic draft restoration and persisted Undo remain pending.

`git diff --check` and whitespace checks on 149 untracked source/documents passed. No CyCode process was running when the root executable
was refreshed and verified against the production build: 14,989,824 bytes, SHA-256
`C5E393AFEE62173E92B29418C2CB5ECBAE27B63F80A1E01A4C8EFE36B9B80474`. No application launch, commit, push, archive or release was performed.

Signed local plugin packages (unreleased, 2026-11-04): Windows x64/MSVC configured
and built the production application, native core/CLI and bundled extensions with
`BUILD_TESTING=OFF`. The final production rebuild includes process-wide version
selection snapshots, shared/exclusive package leases, Windows reparse-point guards
and bounded dependency traversal. The new Extensions workflow covers publisher
trust, inspection, install/update, removal, four-version rollback and unused-version
cleanup. Ed25519/SHA-512 use pinned Monocypher 4.0.3; its official archive checksum
and license notice are recorded. Native plugins remain trusted code, without OS
isolation. Network distribution/marketplace and automatic updates remain pending.

MSVC `/Zs` passed for nine implementation/UI/regression sources after the last
native change. This generated no test object, DLL or executable and ran no test.
Source checks passed for 42 Python / 17 JSON files. The real CyToolsCore manifest
loader accepted all 156 operations; all input/output schemas passed structural
checks, and the six package operations passed example/permission/exclusivity checks
without a Runtime or worker. Pure authoring helpers rejected nonportable paths,
duplicate keys and non-finite JSON; no signing key or payload package was created.
GUI/core build plans and the actual production cache keep native tests disabled.

Signature verification, native install/update/rollback/cleanup, cross-process
leases, workspace-switch selection retention and graphical acceptance have **not
been executed**. Their code compiles; this does not establish runtime acceptance.
No SDK integration suite, native test, plugin package, debugger/debuggee or app
window was launched. No antivirus settings/quarantine were changed. Linux/macOS,
clean installation, keyboard/themes/DPI and untrusted-plugin isolation remain
unverified or separate work. See [Plugin packages](PluginPackages.md).

`git diff --check` and whitespace checks on 143 untracked source/documents passed. No CyCode process was running when the root executable
was refreshed and checked against the production build: 14,949,888 bytes, SHA-256
`29C0E2BD16B1E6C643155F88CB010E7B0FCFC7079FF4ECC5F48C86F6EAF3836F`. No application launch, commit, push, archive or release was performed.

Advanced debugger, JVM/shader tasks and workspace sessions (unreleased, 2026-11-04):
Windows x64/MSVC configured and built the production app, native core/CLI and six
bundled extensions with `BUILD_TESTING=OFF`. Subsequent production recompilation
includes permission-checked `project.*` plugin host exports. Native DAP inspection
and function/exception breakpoints, Maven/Gradle launcher/model adapters, typed
DXC/glslang task planning/diagnostics and per-instance session records all compile.
MSVC `/Zs` checked 23 distinct implementation/UI/regression sources; the final
plugin host and extension assertions were rechecked after their last change.
These checks produced no test object, DLL or executable and executed no test.

Source checks passed for 41 Python / 17 JSON files. The real CyToolsCore manifest
loader accepted the 150-operation contract without creating a Runtime/worker.
All input/output schemas passed JSON Schema structural checks; valid and invalid
debugger/JVM/shader examples and new operation permissions were checked in-process.
GUI/core build plans and the actual production cache keep tests disabled; both
plans retain the six bundled plugins. Native contract/integration sources were
added to existing opt-in targets, not new test executables.

No Java/Maven/Gradle/wrapper, shader compiler, debugger/debuggee, native test,
MCP integration suite, generated-project build, GUI acceptance or app window was
launched for these additions. Consequently their actual tool/adapter behavior,
concurrency and graphical acceptance remain **unverified**, despite successful
production compilation. No antivirus settings/quarantine were changed. Linux/macOS,
clean installation, themes/DPI/keyboard acceptance and renderer preview remain
unexecuted. See [Advanced debugging](AdvancedDebugging.md), [JVM builds](JvmBuilds.md),
[Shader compilation](ShaderBuilds.md) and [Workspace sessions](WorkspaceSessions.md)
for exact functionality and remaining scope. Historical executed milestones below
do not establish runtime acceptance for these additions.

New-source whitespace and `git diff --check` passed. No CyCode process was running when the final root executable was refreshed and
verified against the production build: 14,733,824 bytes, SHA-256
`F16BE03E0308565F72C0A016233524D73B2D6A9AF0B77981D2383E0981D4A811`. No application launch, commit, push, archive or release was performed.

Bundled Diversion provider and custom-provider guide (unreleased): Windows
x64/MSVC configured and built the production app, native core/CLI and six bundled
extensions with `BUILD_TESTING=OFF`. The plugin uses documented CLI status and
name-status, common Diff/read-only Review, commits/reset, no-checkout branch
creation, guarded clean checkout/update and non-force locks. It keeps Diversion's
automatic tracking/sync semantics. MSVC `/Zs` checked the client, ABI adapter and
regression source; the three sources were checked again after the final fake-runner
dispatch correction. No test object/DLL/executable was generated or executed.

Source checks passed for 41 Python / 17 JSON files. GUI/core production build plans
include `cycode_diversion` with tests off; the actual production cache also has
tests off, and the installed manifest matches its source. The real CyToolsCore
manifest loader accepted the contract without a runtime/worker. New source/docs
whitespace and `git diff --check` passed.

The runner/production-DLL and updated MCP inventory/permission assertions are
**not executed** during the Kaspersky interruption. No dv process, login, Diversion
cloud request, native/MCP/GUI suite or app window was launched. Actual client/agent/
service versions, CLI text formats, authentication, sync/branch/conflict/lock
operations, large repositories and GUI acceptance remain pending. Linux/macOS and
clean installation remain untested. See [Diversion](Diversion.md) for supported
actions/limits and [Custom providers](CustomVersionControl.md) for the current
generic extension contract; the owner's future backend is not implemented here.

No CyCode process was running when the root executable was refreshed and verified.
The existing host remains byte-identical: 14,513,664 bytes, SHA-256
`015D323CE8A738711F8842A6E1763EB4E11989B1DA6B0EA0614186CE54033794`.
The added `runtime/plugins/cycode_diversion.dll` is 258,560 bytes, SHA-256
`065D3644826AC93ACB7ED66BC7DC8E0E5E6779E4907D2E551EA2C40AD3564225`.
Its manifest is beside the other extensions. No commit, push, archive or release
was created.

Bundled Mercurial provider (unreleased): Windows x64/MSVC configured and built
the production app, native core/CLI and five bundled extensions with
`BUILD_TESTING=OFF`. Final recompilation uses the documented `hgpath` root template,
JSON status/parents/history, exact-file selectors, guarded commit/update,
bookmarks/named branches and configured-alias pull/push. MSVC `/Zs` checked the
client, ABI adapter and regression source after the final root-template correction:
three sources, no test object/DLL/executable generated and no regression executed.

Source checks passed for 41 Python / 16 JSON files. Production GUI/core build plans
include `cycode_mercurial` with tests disabled; the installed manifest matches its
source. The real CyToolsCore manifest loader accepted the contract without starting
a runtime/worker. New source whitespace and `git diff --check` passed.

Runner-injection/production-DLL and existing MCP inventory/permission assertions
are added but **not executed** during the Kaspersky interruption. No hg subprocess,
native/MCP/GUI suite or app window was launched. Real Hg client/local/network
operations, hooks/extensions/authentication, large repositories and GUI acceptance
remain pending. Linux/macOS and clean installation remain untested. See
[Mercurial](Mercurial.md) for guards, supported actions and remaining workflows.

No CyCode process was running when the root executable was refreshed and verified.
The host remains byte-identical to the previous milestone: 14,513,664 bytes, SHA-256
`015D323CE8A738711F8842A6E1763EB4E11989B1DA6B0EA0614186CE54033794`.
The added `runtime/plugins/cycode_mercurial.dll` is 280,064 bytes, SHA-256
`868605D3756096C09ADCBBAECD6775A0209A363B23634385CE34CF20DD6BF1B4`.
Its manifest is beside the bundled extensions. No commit, push, archive or release
was created.

Bundled Perforce provider and typed SDK Git isolation (unreleased): Windows
x64/MSVC configured and built the production app, native core/CLI and four bundled
plugins with `BUILD_TESTING=OFF`. The final build includes tagged JSON parsing,
identity/mapping guards, escaped/case-aware paths, opened-file status, Diff/history/
annotations, checkout/add/reopen/revert/one-file submit/locks and sync preflight.
Three C++ implementation/ABI regression sources passed MSVC `/Zs`, rechecked after
their final mapping assertions. No test object, test DLL or test executable was
generated by that syntax check; no native regression was built or run.

Source checks passed for 41 Python / 15 JSON files. Static generated-schema checks
confirmed Git-only provider constraints on typed SDK operations and unchanged
generic provider support. The actual CyToolsCore manifest loader accepted the
generated contract without starting a runtime/worker. The native SDK facade now
explicitly selects workspace-root Git for typed Git handlers and waits 600 seconds
for generic sequential provider work. GUI/core production build plans include
Perforce with tests off. `git diff --check` passed.

The new P4 runner/production-DLL and existing MCP permission/schema assertions are
**not executed** after the Kaspersky interruption. No p4 process, server login,
native/MCP integration suite or app window was launched. Real P4 client/server,
SSO/charset/triggers/exclusive types/large repositories and GUI acceptance remain
pending; Linux/macOS and clean-machine installation remain untested. See
[Perforce](Perforce.md) for limits and remaining workflows.

No CyCode process was running when the root executable was refreshed and checked
against the production candidate. Its existing host code remains byte-identical
to the SVN milestone: 14,513,664 bytes, SHA-256
`015D323CE8A738711F8842A6E1763EB4E11989B1DA6B0EA0614186CE54033794`.
The added `runtime/plugins/cycode_perforce.dll` is 281,600 bytes, SHA-256
`9A30E5CFC2EE6984C77B3395C7AB4BDA121F2F2028A8FD54A4D5DBC27AD2339E`;
its manifest is installed beside the other bundled extensions. No commit, push,
archive or release was created.

Bundled Subversion provider (unreleased): Windows x64/MSVC configured and built
the production CyCode app, native core/CLI and all three bundled plugins with
`BUILD_TESTING=OFF`. Final recompilation includes named-changelist status and
targeted file-external rejection. Shared process/tool ownership, guarded VCS
routing/disk baselines and alternative-provider Diff/Review tabs compile. No new
dependency is downloaded; SVN uses the already pinned XML and native process code.

Source checks passed for 41 Python / 14 JSON files. Production GUI/core build plans
include `cycode_svn` and keep native tests disabled. MSVC `/Zs` checked six C++
implementation/regression sources without test objects, DLLs or executables. The last source edit only removed an unused test variable. No app window, SVN subprocess, native regression or GUI acceptance was launched. The runner/production-ABI and six-theme/EN/FR/three-DPI GUI assertions are added
but remain **unexecuted** after the Kaspersky interruption. Real SVN client/server,
authentication/conflicts and Linux/macOS acceptance remain pending. See
[Subversion](Subversion.md).

After checking that no CyCode process was running, the root executable was updated
and byte-verified against the production candidate: 14,513,664 bytes, SHA-256
`015D323CE8A738711F8842A6E1763EB4E11989B1DA6B0EA0614186CE54033794`.
The bundled `runtime/plugins/cycode_svn.dll` is 288,768 bytes, SHA-256
`F9A177A818D9D8D2FCCDC294A82D597A8F5B845C3865A7D974340BFFDCFFD331`.
No commit, push, archive or release was created.

Plugin DAP adapters (unreleased): Windows x64/MSVC configured and built CyCode,
native core/CLI and both bundled plugins with `BUILD_TESTING=OFF`. Declarative
registration, explicit profile/provider options, shared native DAP ownership,
queued-launch epochs, revocation, shutdown and the Unreal CodeLLDB contribution
compile. Source checks passed for 41 Python / 13 JSON files. The real CyToolsCore
manifest loader accepted the generated adapter catalogue/profile/state contracts
without starting a runtime or worker. MSVC `/Zs` checked eight implementation and
three test/fixture/UI sources without generating test objects or executables;
the three test sources were rechecked after their final assertions.

New actual-LLDB launch/attach/revocation and GUI/native/MCP assertions are added
but **not executed** after the Kaspersky interruption. The existing 28-method
official MCP suite now also checks read-only adapter metadata and denied debug
operations. No app window, native test, debugger or debuggee was launched. Other
stdio engines, actual UnrealEditor sessions and Linux/macOS remain unverified.
See [Plugin debuggers](PluginDebuggers.md) for protocol and ownership boundaries.

The root executable
was updated without launching it and matches the production candidate byte for
byte: 14,520,832 bytes, SHA-256
`B6DC8A1B332B7358D75F8C7A174DC94F716C2E552AD3AE075736BA26DB34FC0A`. No commit, push or release was created.

Workspace events and editor diagnostics (unreleased): Windows x64/MSVC configured
and built the production CyCode application, native core/CLI and bundled plugins
with `BUILD_TESTING=OFF`. The serial event worker, ABI2 subscriptions, shutdown
ownership, Unreal observer and version-checked CodeEditor annotations compile.
Source checks passed for 41 Python / 13 JSON files; the actual CyToolsCore manifest
loader accepted the generated schemas without starting a runtime/worker. MSVC
`/Zs` checked 18 distinct C++ adapter/test/fixture sources with no test objects,
DLLs or executables generated. The two diagnostics test sources were checked
again after adding theme/DPI and actual clangd-publication assertions.

These are compilation/source checks, **not executed native regression tests**.
Automatic callback mutation/error/disable/shutdown, real diagnostic publication
and graphical keyboard/hover/scroll/Undo/DPI acceptance remain unexecuted after
the Kaspersky interruption. The official MCP suite now contains 28 test methods;
the new events and build-cancellation methods have not been run. Linux/macOS
remain unverified. See [Events](Events.md) and [Editor diagnostics](EditorDiagnostics.md).

Private runtime/data/dependencies and unrelated output were excluded. No push,
release, app window or native regression executable was launched. The updated
root `CyCode.exe` at that milestone was byte-identical to the production build (14,467,584 bytes),
SHA-256 `16C38C68D6E18ACF00ED252616037418FE21DFAB8A7CFBDDF1E6C6126E74450F`.

Configurable build deadlines (unreleased): production application/core/CLI build
passed on Windows with tests disabled. Desktop defaults to 1,800 seconds; explicit
native/MCP/plugin requests accept 1–86,400 seconds and extend their response wait.
Existing native defaults, tool-probe/evaluation budgets and process ownership are
preserved. Boundary/permission/cancellation regressions remain source-only; no
long-build timeout or cancellation was exercised for this addition.

Project formats (unreleased): Windows x64/MSVC configured and built CyCode, core/CLI,
bundled plugins and the pinned TinyXML2 library with `BUILD_TESTING=OFF`. XML
solution mapping/opening and native CMake preset controls compile. Source checks
passed for 41 Python / 13 JSON files; the actual SDK manifest loader accepted the
new preset operation/schema without starting a worker. MSVC `/Zs` checked nine
C++ test/fixture/adapter sources with no object or test executable generation.
New XML/preset assertions have not been executed; real .slnx builds, CMake preset
execution and graphical acceptance remain pending after the Kaspersky interruption.
See [Project formats](ProjectFormats.md).

Language preferences (unreleased): Windows x64/MSVC configured and built CyCode,
its native core/CLI and bundled plugins with `BUILD_TESTING=OFF`. The shared store,
guarded save/forget, GUI controls and MCP/plugin contracts compile. Source checks
passed for 41 Python / 13 JSON files, and the actual CyToolsCore manifest loader
validated the generated schemas without starting a runtime or worker. MSVC `/Zs`
checked five C++ test/fixture sources without generating objects, DLLs or test
executables. New preference assertions and MCP permission/save/forget checks are
source-checked only; reopening, GUI interactions, process launches and POSIX locks
have not been executed for this change. No app window or native test was launched.
See [Language preferences](LanguagePreferences.md) for storage and activation scope.

Native build cancellation (unreleased): the Windows x64/MSVC app/core/CLI build
passed with `BUILD_TESTING=OFF`. CMake, MSBuild and explicit Unreal operations now
share ID-correlated cancellation/status, cancellable probing/lock waits and native
ownership held through process cleanup. GUI controls, shutdown handling, MCP
contracts and permission-checked plugin host exports are compiled. Source checks
passed for 41 Python and 13 JSON files; MSVC `/Zs` also checked four C++ test/fixture
sources without generating objects or executables. The real CyToolsCore manifest
loader validated the generated contract without starting a runtime or worker.
New C++ ownership assertions and an official MCP configure-cancellation test
have been added but not executed during the antivirus interruption. GUI interaction,
process termination under load and Linux/macOS remain unverified; see
[Build cancellation](BuildCancellation.md). No native test binary was generated or
launched for these checks.

Native validation is currently suspended following reported Kaspersky deletion of
test executables. The latest full run finished with 63/65 CTests passing:
`git_hunks` failed its unrelated-index assertion and `recovery_ui` exited with no
diagnostic. Their cause is not attributed to antivirus without detection evidence.
The MCP stage was not run after that failure. Earlier successful runs below are
historical results, not a claim that the latest source has passed the final suite.
The test-workflow changes themselves passed source checks on Windows (41 Python
files and 13 JSON files), build-command planning with tests off/on, and the retired
local runner's source-only path. No native test binary was compiled or launched
for these changes. See [Testing](Testing.md) for the new default and opt-ins.

- Development workflows (unreleased, earlier runs): Windows x64/MSVC Release passed all 65
  native CTests. Actual Git tests stage one of two separated CRLF hunks, reverse
  staged hunks, preserve worktree bytes and reject stale/dirty previews, duplicate
  selections and literal-pathspec ambiguities. Configured CTest projects exercise
  discovery, individual pass/fail results, native process cancellation,
  changed-definition and dirty-buffer guards. Headless ImGui tests drive discovery,
  execution and hunk review/staging across EN/FR, six themes and three DPI values;
  no visible native window is launched. Language tests load a real ABI2 DLL,
  obtain actual clangd hover/symbols/rename/completion for a contributed file type,
  then verify disable/reactivate and stale-proposal rejection. Pyright 1.1.411
  supplies actual Python completion/navigation/rename/type diagnostics. GLSL
  Analyzer 1.7.1 supplies hover/definitions/completion/formatting and explicitly
  rejects unsupported symbol queries. Native regex tests cover unsaved text. All 26 real CyToolsCore/official MCP tests also pass, including CTest discovery,
  selection/cancellation, successive runs and hunk staging, with permissions
  checked against a separate read-only actor. See
  [Development workflows](DevelopmentWorkflows.md) for scope and prerequisites. The final UI acceptance also checks the actual visible Git tab, stable IDs across
  locale changes and a virtualized hunk list beside the common code comparison. Hidden SDL/OpenGL captures inspect readable old/new lines and French controls. Automated idle captures now allow four settled frames after async work, avoiding
  first-frame tab-layout captures.

- Plugin host compatibility/lifecycle (unreleased): Windows x64/MSVC Release
  configured with `BUILD_TESTING=OFF` and compiled CyCode, its CLI and bundled
  plugins. Manifests now reject incompatible host/platform constraints before
  library loading. ABI2 activation notifications and dormant-dependent activation
  are implemented; the bundled Unreal plugin adopts the hook. Cleanup selects
  the manifest's ABI when a library exports both shutdown families. The Extensions
  panel displays host metadata and compatibility/lifecycle errors.
  Source checks passed (41 Python / 13 JSON files). MSVC `/Zs` checked the three
  changed C++ test/fixture sources without creating objects, DLLs or executables.
  New assertions cover compatibility boundaries, dormant dependencies, lifecycle
  notifications, callback host-access refusal and matching-ABI cleanup. They were
  not executed. No native test, MCP integration or GUI capture was launched for
  this change; runtime behavior and Linux/macOS remain unverified.
  The previously failing Git hunk fixture now writes its expected LF bytes in
  binary mode on Windows; its regression has not been rerun. The intermittent
  Recovery UI failure is still unresolved. The root executable was refreshed from
  the app-only build and its SHA-256 checked without opening the app.

- Plugin project templates (unreleased): Windows x64/MSVC Release passed all
  59 CTests and 25 real CyToolsCore/official MCP tests. The final path-validation
  change also passed the 11 focused template/extension tests. Native tests cover
  actual ABI2 registration/inventory, typed defaults/options, unknown values,
  paths/case aliases/file-directory conflicts, exact preview bytes, activation
  revisions, simultaneous callback/native previews and concurrent disable/create.
  A plugin-supplied CMake project was configured and compiled by the existing adapter.
  Headless GUI tests exercise plugin fields, stale-preview removal after disabling,
  re-enabling, create/open and existing editor history; views cover EN/FR, six
  themes and three DPI values. A hidden SDL/OpenGL capture selected the bundled
  Unreal model through the keyboard and inspected its fields, file list and code
  preview without changing the original source.
  The generated Unreal project was inspected for its module and both targets;
  actual UE 5.3 UnrealBuildTool then generated its .sln/vcxproj files and built the
  Editor target with MSVC 14.36. UHT, C++ compilation and DLL linkage completed
  successfully in the isolated validation project. Unreal Editor was not launched;
  further engine versions and Linux/macOS remain unverified.
  The final GUI lifecycle fix passed all eight focused GUI/template/extension
  tests, including an assertion that opening the generated project releases the
  previous Engine and its background services. The UI-free core/CLI rebuilt.
  One Recovery GUI test exited unsuccessfully without a diagnostic in the first
  parallel run; its isolated rerun, eight consecutive runs and the next full suite
  passed. This does not establish the cause or a fix for that intermittent failure.

- Application branding (unreleased): Windows x64 Release compiled with the supplied
  application and document icons. A PE resource inspection compared all ten frames
  of each embedded ICO against the original files, including image payload bytes.
  Six existing GUI CTests passed. A hidden SDL/OpenGL run verified successful native
  window-icon setup and logo texture upload; the top-bar logo capture was inspected
  and project source bytes stayed unchanged. The local Windows archive retained
  all four original PNG/ICO files byte-for-byte; its extracted executable loaded
  the logo/icon successfully in another hidden run. See [Branding](Branding.md).

- Project creation (unreleased): Windows x64/MSVC Release passed all 58 CTests
  and 25 real CyToolsCore/official MCP tests. The six generated C/C++ CMake,
  Rust Cargo, C# .sln/.NET 8, standalone Java and web projects were configured,
  built and checked through native adapters and their smoke/unit tests. .NET 9/10
  selection is present; those targeting/runtime packs were not exercised. Native tests verify exact preview bytes, no writes during preview, unknown/
  consumed/evicted plans, Unicode parents, collisions, protected/traversing paths,
  Windows root-relative path refusal, replaced directory identity and concurrent
  creation. Native plugin host requests and real MCP permissions were exercised;
  generated files survive the SDK runtime closing. The headless wizard test covers file selection, create/open, dirty-buffer
  retention/retry, source Undo/Redo and Escape in EN/FR, six themes and three DPI
  values. A hidden SDL/OpenGL capture opened the actual command-palette action,
  tabbed to Preview and displayed the file list/common CyUI code view; source
  bytes remained unchanged. The generated web app also ran in the native terminal:
  actual HTTP HTML/CSS/JS, HEAD and refused unlisted/traversing paths passed. A separate UI-free core/CLI build passed. See [Project templates](ProjectTemplates.md)
  for the API, required tools and remaining custom/Unreal template gaps. The root `CyCode.exe` was refreshed from
  the tested Release build and its SHA-256 matched. No commit or push was made.

- Filesystem transactions (unreleased): Windows x64/MSVC Release passed all
  50 CTests and 24 real CyToolsCore/official MCP tests. Native resource tests cover
  read-only previews, stale/dirty document rejection, Unicode directory moves,
  stable document identities, immediate index invalidation, exclusive destinations,
  inverse actions, persistent trash/restore after Engine restart, binary bytes,
  protected/traversing paths, the active project entry and a 4,097-entry tree
  rejected without modification. The symbolic-link fixture executes when Windows
  permits its creation. Headless GUI tests cover CyUI Assets/empty folders,
  modal previews, editor Undo after moves, retained deleted buffers, restoration,
  external native moves and a keystroke before the next metadata/event poll. Native
  window IDs remain stable while their visible file names change. Views/modal
  were drawn in EN/FR, six themes and three DPI values without native windows. A separate hidden SDL/OpenGL capture selected view.resources through the actual
  command palette; the common Assets browser, folder entries and French labels
  were inspected and source bytes stayed unchanged. A core/CLI build without
  SDL/ImGui/CyUI also passed. Linux/macOS filesystem primitives remain unverified. These are physical
  operations; semantic file/project/reference rewriting remains pending. See
  [Resources](Resources.md) for exact API bounds and remaining gaps.

- Unsaved-buffer recovery (unreleased): Windows x64/MSVC Release passed all
  48 CTests and 23 real CyToolsCore/official MCP tests. Recovery tests use actual
  abrupt child exits and a killed/restarted IPC service, not a Python document
  model. They verify automatic checkpoints, Unicode/BOM/CRLF, stale revision/disk
  guards, active-session locks, missing-file restoration, corrupt payloads,
  quota retention, unsafe paths and source retention when transfer fails. The
  headless editor test restores a buffer in one Undo transaction, verifies Redo,
  further edits, explicit Save and graceful unsaved shutdown. The Recovery view
  was drawn in EN/FR, six themes and three DPI values. A hidden SDL/OpenGL capture
  of its actual command-palette route was inspected: dates/filter/labels were
  readable and original file bytes remained unchanged. No visible application
  window was opened. The GUI-free core/CLI configuration also rebuilt successfully. POSIX locks and Linux/macOS execution remain unverified; full session/layout
  and historical Undo recovery are not implemented. See [Recovery](Recovery.md).

- Extension/workspace milestone (unreleased): Windows x64/MSVC Release passed all
  46 CTests and 22 real CyToolsCore/official MCP tests. The new tests load actual
  ABI2 libraries, retain ABI1 support, isolate instances, exercise dependencies and
  dormant activation, reject stale document/configuration/model revisions, verify
  VCS root selection and validate callback permissions. Provider file paths and
  required fields are checked before callback dispatch. The alternative VCS is
  strictly a test fixture; no production Perforce/SVN/Mercurial claim is made. Native workspace tests exercise filesystem notifications, pagination, automatic
  clean reload, dirty/deleted/invalid-buffer retention and index invalidation. Headless extension UI tests cover EN/FR, six themes, three DPI values, model
  validation, removal/restoration of syntax and preservation of document Undo. A separate hidden SDL/OpenGL session opened the Extensions panel through the
  real command-palette keyboard route; its capture was inspected, source text was
  unchanged and no visible native window was opened. Standalone CLI delivery under
  a minimal PATH discovered an Unreal plugin in extensions/, inspected a temporary
  .uproject/target and honored --disable-plugins. No user project was built. A new CYCODE_BUILD_GUI=OFF / BUILD_TESTING=OFF configuration also built the core
  CLI successfully without SDL/ImGui/CyUI. Linux cannot run on this host (WSL component absent);
  macOS execution and the non-Windows polling fallback remain unverified.

- Live-index benchmark: 25,000 synthetic source files / 25,975,027 bytes, including
  both pages through the actual native IPC client. Initial path snapshot: 1,279 ms;
  cached median over four subsequent reads: 10.4 ms. Literal search, one result:
  median 341 ms over five reads. Timing includes IPC/JSON, excludes corpus creation
  and initial Engine startup, and was collected while other validation work was
  running. It is a local observation, not an idle-machine or cross-project promise.
  Reproduce with private Python app/scripts/benchmark.py --cli ABSOLUTE_CLI
  --files 25000 --live. The default mode still measures separate process startup.

- GPL licensing update: the identical complete GNU GPL v3 text is installed as
  LICENSE in both projects, with separate GPL-3.0-only project copyright notices.
  Windows builds passed; CyCode's 2 affected headless UI/image tests and all 10
  Reader working-tree tests passed without opening native windows. Reader build
  output and CMake install both contain exact LICENSE/COPYRIGHT copies. The
  CyCode ZIP contains both files and declares GPL-3.0-only in its manifest.
  The shared editor pin advances to Reader's GPL licensing commit; its editor/
  sources are unchanged by that commit.

- Release 0.2.0: Windows x64/MSVC Release compilation, all 42 CTests and all
  20 real CyToolsCore/official MCP integration tests passed with the rebuilt CLI. Windows executable metadata, the UI version badge, native workspace metadata,
  CLI `--version` and MCP descriptor now report 0.2.0. The allow-listed Windows
  ZIP was extracted in an isolated directory: every manifest SHA-256 was checked,
  then CLI version/workspace inspection, file listing, document reads and actual
  packaged-ripgrep search passed with a minimal Windows PATH and no private runtime. A checksum-manifest false positive on the PluginAPI.h hash
  was removed by using separate `path` and `sha256` fields. The CyUI MIT link was
  verified against its pinned private GitHub revision; the license is also local. No IDE window was launched. OpenGL image display and clean-machine installation
  remain unverified. The GitHub Actions matrix requires the currently absent
  `CYCODE_READER_READ_TOKEN` secret; local tests are not a claim of passing CI.

- Image previews: Windows x64/MSVC build passed all 42 CTests, including the
  new `images` test and existing code/Git/project regressions. Real fixtures cover
  PNG alpha, progressive JPEG, lossless WebP, GIF first frame, BMP, TGA,
  composited PSD, Radiance HDR and binary PGM/PPM. Tests exercise asynchronous
  cancellation, Unicode paths, corrupt/oversized inputs, actual app image tabs,
  wheel/pan/100% controls, failed/successful reload, deferred texture retirement,
  text-command routing and explicit external-file read grants without workspace
  write access. View checks run headlessly in six themes, EN/FR and three DPI
  levels. The injected renderer verifies texture handoff/lifetimes; actual OpenGL
  display and multi-monitor image windows were not executed. Decoder-only WebP,
  Images/Canvas and the single ImGui/editor link graph were verified. Core-only
  fetch still downloads only JSON/libvterm. See [Images](Images.md) for format scope.
- Modular CyUI migration: clean Windows x64/MSVC GUI build at the Reader and
  CyUI commits recorded in the source locks. All 41 CTests passed, including the
  actual app's headless module integration test; the independent UI-free core
  build passed all 36 CTests. The actual CyToolsCore runtime/official MCP suite
  passed all 20 tests with the newly built CLI. No native IDE window was launched. The UI integration exercises typing through CodeEditor into Engine, Undo/Redo,
  explicit Save all, shader/log syntax selection, diagnostics/filter identities,
  shared log severity mapping, action dispatch, Ctrl/Cmd+F/Escape and actual
  Inspector draft/cancel/commit gestures. Drawing checks cover Git review/conflict
  versions, refactoring with/without wrapping, build logs, settings, diagnostics
  and documentation in six themes, two densities, 100/150/200% DPI and EN/FR. Link-graph inspection confirms one ImGui library, one TextEditor backend and
  only the selected CyUI modules; core-only has no SDL/ImGui/CyUI targets. The initial shell lacked Windows SDK resource compiler paths; final CTests
  use the full MSVC environment. Native screenshots/multi-monitor acceptance and Linux/macOS
  execution remain unverified for this migration. See [migration details](CyUI-Migration.md).
- Reader separation: the IDE compiles against the independent CyCodeReader editor/
  module, preserving one source for file services, syntax, themes, icons and widget
  adapters. Its core-only suite now has 36 tests (Reader documents moved out); all
  36 native and 20 official MCP regressions passed. Reader has its own build/tests,
  native/data extensions, strict encodings and CyToolsCore/MCP document service. See https://github.com/MrMybal/CyCodeReader for that repository's evidence and
  remaining scope. No GUI was launched and no old root executable restored. Private Reader access in CI needs the CYCODE_READER_READ_TOKEN read-only secret;
  cross-platform CI/desktop acceptance is not inferred from workflow configuration.
- Code-action milestone: all 37 core-only CTests and four headless editor CTests
  passed. Actual clangd typo fixes, TypeScript imports, Java import organization
  and Rust visibility rewrites prepare/apply/undo without saving disk sources. Native fixtures verify lazy resolution, newly discovered targets, atomic
  multi-file changes, stale/forged/evicted tickets, backend restart, protected
  fields, disk conflicts and rejected command/resource/overlapping edits. Percent-encoded Windows URI aliases match diagnostics. Edits invalidate action
  diagnostic context while retaining displayed diagnostics and fast completion. An asynchronous fake-server check was adjusted to wait for the actual new
  diagnostic publication; older context must remain unavailable during that gap.
- All 20 official MCP/CyTools integration tests passed on the final core. The private source snapshot includes untracked additions and excludes
  runtime/data/downloaded dependencies. Windows initially held the CLI executable
  during the MCP run; its final link succeeded after that run released the file.
- Both desktop targets compile with the Code actions panel and Rider Alt+Enter /
  Visual Studio and VS Code Ctrl+. bindings. No desktop application was launched,
  no root executable restored and no protection setting changed. Full graphical
  acceptance remains pending the existing protection issue below. The four ImGui
  tests run without an OS window; these results do not establish desktop or
  Linux/macOS acceptance. Executable commands, resource operations and full
  server-specific action coverage remain pending.
- Interactive-snippet milestone: all 32 core-only CTests and four headless editor
  CTests passed. The shared parser checks numbered/forward/nested defaults,
  linked mirrors, choices/escapes, Unicode byte spans, final carets, indentation
  remapping and bounds. Actual clangd returns two function-argument placeholders;
  the native issued-item fixture combines imports with mirrored field offsets. Actual ImGui typing covers Tab/Shift+Tab, choices, nested replacement, empty
  fields, Unicode, multiline edits, Escape, undo/redo, read-only changes and reload. Exact-text checks verify that files without a final newline keep that property
  through load, replace, undo and redo.
- All 19 official MCP/CyTools integration tests passed. No GUI application was launched or root executable
  restored. Complete desktop visual acceptance remains pending the protection
  issue described below; Linux/macOS remain unverified. Snippet variables,
  transforms, a user catalogue and stacked snippet sessions remain pending.
- Completion/import milestone: 31 core-only CTests and three headless editor
  CTests passed. Actual TypeScript, Java and Rust servers produce imports;
  C++/C#/JS/TS/HTML/CSS/Rust/Java acceptance prepares/applies/undoes live edits. Issued-session tests cover forged/evicted/stale tickets, restart epochs,
  delayed obsolete resolve replies, protected insertion changes, disk conflicts,
  UTF-16/insert-replace ranges, indentation, overlap rejection and list bounds. The real ImGui widget test creates no OS window and verifies Ctrl+Space/Enter,
  native acceptance interception, one undo/redo for symbol/import, tabs and an
  emoji caret. The CMake regression initially lacked rc.exe in the invoking
  environment and passed with the official Visual Studio vcvars environment.
- All 18 official MCP/CyTools integration tests passed. Private runtime/data/dependencies are excluded.
- CyCode and Reader source compiled in runtime/build-vs after the shared widget
  change. No application window was opened, no root GUI executable was restored
  and no security protection setting was changed. The complete desktop accept
  flow remains unexecuted under the existing protection-related limitation;
  headless widget/native/MCP results do not establish desktop or cross-platform
  acceptance. At that milestone interactive snippets remained pending; the newer
  milestone above adds them. Commit characters and C++ automatic includes remain
  pending. See [Languages](Languages.md).
- Code information milestone: all 27 core-only CTests passed. Two new suites
  cover display-content normalization and actual clangd documentation/signatures. Existing Rust/Java/JS/TS/HTML/CSS tests now check documentation and supported
  signature contexts. C# checks real overloads and preserves the provider's missing
  active index. Lifecycle tests reject stale hover/signature replies; command tests
  verify Rider and Visual Studio/VS Code shortcuts. This count excludes the two
  GUI editor/syntax tests that were unchanged from the earlier milestone.
- All 17 official MCP/CyTools tests passed. The scan excludes private data/runtime/dependencies.
- The new Code information UI compiled successfully in runtime/build-vs. It has
  not been launched or visually validated because the existing executable-removal
  investigation remains unresolved. No root executable was restored and no
  protection settings were changed. verify_information.py prepares hidden tests
  for all three keymaps and preserves that distinction.

- Project tasks milestone: all 27 native CTests passed after the Windows javac
  UTF-8 diagnostic fix. Actual Cargo/npm/standalone-Java configure/build/run,
  Cargo/npm tests, Unicode paths/arguments, compiler diagnostics, unsaved-buffer
  refusal and stale-artifact clearing were exercised. A subsequent Cargo native
  acceptance also passed real DAP source breakpoints, locals, step and stop.
- All 16 official MCP/CyTools integration tests passed. The new project test
  checks read-only inspection, process-permission rejection, actual npm build/
  test/terminal run, SDK job cancellation and explicit project cancellation. A minimal hidden IDE
  session produced a report, but the Cargo shortcut scenario exited with code 0
  before its report and the root CyCode.exe disappeared. Kaspersky is installed;
  a new 19,826,534-byte quarantine entry at 12:06 corresponds in time/size to the
  19,825,152-byte executable plus metadata, but the entry's protected contents
  could not be read. The detection name has been requested from the user. Further
  GUI launches/restoration stopped; neither protection settings nor exclusions
  were changed. The six-theme project-panel and GUI Cargo-debug scenarios in
  verify_project_tasks.py are implemented but are not reported as passed.

- Multilingual milestone: all 24 native CTests passed, including actual Rust,
  Java, JavaScript, TypeScript, HTML and CSS servers. Acceptance checks live-buffer
  completion, formatting, document symbols and shutdown; TypeScript adds type
  diagnostics, cross-file definition/references and rename/apply/undo across three
  files, including an initially unopened target. Rust/Java add definition/reference,
  rename/apply/undo and semantic-token checks; CSS adds selector rename. Lifecycle
  fault tests reject stale LSP edit versions and invalid readiness configuration.
  Java also passed from a fresh per-instance configuration without OSGi caches.
- All 15 official MCP/CyTools integration tests passed. The web test rejects
  unauthorized server activation, then validates TypeScript completion and an
  unsaved string-to-number type change through the official MCP SDK.
- Hidden GUI acceptance passed Ctrl+Space/Enter insertion for all six additional
  language entry points, with source files unchanged on disk. Reader parsed eight
  documents (including JSX/TSX and HTML script/style), in graphite and light-grey.
  Seven resulting language/Reader captures were visually inspected. Shared C++/C#
  semantic captures and the Reader's six-theme/edit/save/detach/two-instance suite
  also passed. No visible application windows were opened for these checks.
  See [Languages](Languages.md) for runtime prerequisites and remaining workflows.

- CyCodeReader uses the actual shared editor library. Native document acceptance
  exercises Unicode paths, tabs, BOM, mixed/no-op/CRLF/CR line endings, Save As,
  exclusive creation, overwrite-baseline rejection, external edits/deletions,
  binary/invalid-UTF-8/oversize refusal and temporary-file cleanup. Hidden desktop
  acceptance exercises real editing undo/redo, Ctrl+S/F/N, Save As, closing and
  overwrite confirmations, native detachment and two independent processes. The
  OS hidden flags are asserted, including the detached native window. All six theme
  captures were visually inspected. Scripted file selections use the production
  result handler; interactive native file dialogs are not claimed as automated
  acceptance. The current combined build passes all 24 native CTest suites.
  See [Reader](https://github.com/MrMybal/CyCodeReader).

- Semantic coloration uses actual clangd and Roslyn results through shared Engine
  documents and negotiated LSP legends. Native acceptance checks aliases, methods,
  macros, fields/parameters/enums, inactive branches, Unicode UTF-16/glyph offsets,
  unsaved overlays, revision rejection, header-change invalidation and server restart.
  Fault tests reject malformed tokens/overlaps/surrogate splits and late responses
  after an edit; missing capabilities retain lexical fallback. Widget tests verify
  display-only spans, preserved lexical identifiers/comments, immediate invalidation
  on edits and undo, and atomic rejection of invalid ranges. Native buffer updates
  preserve literal tabs even when keyboard input uses spaces; undo/redo preserve
  those tabs as well. All fifteen current native CTest suites pass.
  The official read-only MCP test passes typed outputs, stale revisions, live overlay
  changes, input validation and refusal to activate disabled C# analysis. All fourteen
  MCP integration suites pass. Hidden desktop captures exercise the complete GUI/
  Engine/clangd pipeline in Graphite EN/light-grey FR and actual cross-project Roslyn
  colors. The OS hidden flag is asserted; no visible IDE windows are launched.
  The existing owned Unreal 5.3 fixture also returns real class/macro/property/type
  spans from its cached generated-header/compilation database, without rebuilding or
  changing source. Broader Unreal versions/frameworks and Linux/macOS remain unverified.

- Editor coloration uses the actual patched TextEditor colorizer, with no IDE
  window required. Tests check split #include paths, directive/macro/attribute/type/
  function roles on Unreal declarations and calls, neutral parameters, numbers,
  comments/strings, Unicode names, incremental replacement, C/C# routing and syntax
  contrast of at least 4.5:1 against both editor grounds in all six themes.
  A 10,000-line Unreal header colors in 173 ms in the Release CTest run on this
  machine (one fixture measurement, not a whole-project performance claim).
  Six real widget captures were generated in one hidden SDL/OpenGL window without
  launching the IDE, and all six themes were visually inspected. All fourteen
  native CTest suites pass after the editor adapter change.

- Managed DAP acceptance uses pinned NetCoreDbg 3.2.0-1092 and a real offline-built
  .NET 8 console assembly with portable PDBs. Automatic managed detection, native
  Windows PDB paths, conditional breakpoints and deferred verification, stack,
  locals, object/array children and paging, evaluation/watches, step into/out,
  continue/output/exit, Unicode quoted arguments and accented environment values,
  pause across consecutive sessions, interactive terminal run/input and attach/detach
  preserving the target are exercised. Unsupported hit-count options preserve the
  saved breakpoint list. Inspection identifiers clear on resume/stop/relaunch.
  All thirteen native CTest suites pass. The official MCP managed test also passes
  process permission checks, typed profile/status, actual stopped-frame evaluation,
  collection paging and Unicode output through the shared service.
  All thirteen official MCP integration suites pass, including the existing native
  debugger, C#/C++ language, MSBuild, Git, terminal and Core lifecycle checks.
  Six desktop scenarios pass: actual source stops, locals/watches, verified markers,
  Rider F8/F9/Ctrl+F2 and terminal Run. Graphite EN and light-grey FR captures were
  inspected. See [Execution](Execution.md) for the .NET 8 scope and adapter limits;
  managed debug stdin, other Windows output code pages, other frameworks and other
  operating systems are not validated.
  Regression checks also pass all six existing C++ debugger desktop scenarios and
  seven C# language/rename scenarios. Scripted-key tests ignore physical keyboard
  text and can wait for real command availability, preventing input contamination
  and stepping before the adapter is ready. Repeated GUI launches were stopped at
  the user's request; keep one interactive window open for subsequent work and
  prefer CLI checks instead of rerunning the full graphical suite during use.

- Native C# acceptance uses the pinned Roslyn/csharp-ls 0.28.0 server and private
  .NET SDK 10.0.403 against an offline-restored .NET 8 solution with two project
  references. Actual definitions/references, types/members, cross-project semantic
  rename/apply/undo, completion from an unsaved referenced document, CS0029 live
  diagnostics, Roslyn formatting, disable/restart with unsaved buffer replay and
  C++ navigation in the same Engine are exercised. Original source files remain
  unchanged on disk. Initial C# loading requires explicit activation in native
  CLI/MCP mode. See [C#](CSharp.md) for prerequisites and remaining scope.
  The official MCP test checks process permissions, typed per-server status,
  cross-project definitions/references and completion from unsaved referenced
  documents. Seven desktop C# scenarios exercise
  definition/reference shortcuts, filtering and insertion of actual completion
  items, dirty-buffer propagation, Roslyn formatting and readable rename previews
  in Graphite EN and light-grey FR. The captures were visually inspected.
  Native CTest coverage includes C# and the existing MSBuild,
  C++/Unreal, terminal, debugger, VCS and document/language lifecycle checks.

- Native MSBuild acceptance: actual two-project solution, selected nested/dotted
  targets, C++ execution, solution Debug-to-project Release mappings, clean/rebuild,
  evaluated artifact paths and clangd navigation using project includes/definitions.
  Changed solution inputs invalidate the analysis cache. Real compiler errors are
  parsed into source diagnostics, including Windows short-directory aliases.
  A .NET 8 C# project is restored, built, evaluated and executed using installed packs
  and no NuGet network sources. The official MCP test checks process permissions,
  typed outputs, managed clean/rebuild and unchanged source files.
  Ten native GUI scenarios exercise solution build shortcuts, index preparation,
  C++ header navigation, evaluated artifacts, repeated evaluation, saving live buffers
  before compilation, clean/rebuild, source diagnostics,
  Graphite/light French rendering and direct SDK C# project builds.

- Native Git acceptance: actual branches, safe rename/deletion, clean-buffer reload,
  revision/dirty-buffer guards, stashes, local bare-remote push/fetch/fast-forward pull,
  tracking divergence, structured history/blame and a real conflicting merge with
  base/ours/theirs and guarded resolution. The official MCP adapter exercises these
  services with read/write permission checks and Unicode workspace paths.
  Seven GUI scenarios cover commit/push shortcuts, branches, history, remotes,
  stashes and read-only text conflicts rendered in Graphite EN and light-grey FR.

- Native terminal acceptance: actual ConPTY PowerShell/cmd, interactive stdin/stdout,
  Unicode/wide cells, ANSI foregrounds, resize, bounded scrollback, independent
  sessions, natural exit codes and bounded teardown. GUI tests type actual commands,
  verify computed output and shell/editor key isolation, and render dark/light EN/FR.
- Native DAP acceptance with bundled CodeLLDB: real MSVC/PDB source breakpoint,
  locals and evaluation, step in/out, continue, program output through a native
  reverse-request terminal, exit, pause/stop and attach/detach preserving the attached
  target. Profile/breakpoint metadata persists only in owned validation workspaces.
  GUI scenarios use Rider keys for debug, source navigation, watches, F8, F9, Ctrl+F2
  and run without debugging. Dark/light EN/FR captures were inspected.
- CTest semantic: real clangd type/member search, cross-file semantic rename across
  three files, preservation of shadowed identifiers/comments, project .clang-format,
  Unicode offsets, overlapping edit rejection, all-or-none revision/disk conflicts,
  and undo both before and after explicit save. Registered SDK headers open through
  issued read-only references; arbitrary external sources and SDK writes are refused.
- Desktop semantic acceptance: real Ctrl+N/Ctrl+F12 navigation, Shift+F6 preview,
  Apply/Undo refactoring through Find Action, preservation of the active editor,
  Ctrl+Alt+L formatting and ordinary editor undo. Preview captures cover all six
  themes plus French; changed-line backgrounds are subtle, long lines wrap and
  syntax contrast is adjusted. All source fixture files remain unchanged on disk.
- Actual Unreal SDK navigation: the owned UE 5.3 project opens AActor's Actor.h
  definition under Engine/Source as a read-only editor tab, without changing project
  source. Test completion now waits for the requested asynchronous navigation.
- Command/keymap native tests: Rider, Visual Studio and VS Code presets, context
  isolation, multi-stroke chords, timeout/Escape, custom overrides, conflicting
  binding rejection and file-result ranking. Real desktop key injection verifies
  Rider duplication/deletion/undo, VS/VS Code comment/uncomment chords, current-file
  versus global search, file lookup/opening, double Shift (including modifier rejection),
  action execution, keyboard settings, document close/reopen and go-to-line/history.
  The twelve desktop scenarios use the minimal Windows system PATH;
  disk source files and saved preferences remain unchanged.
- Original CyTrace_Plugin.sln rendered without --open and without ripgrep in PATH:
  actual sources populate the explorer, no empty-tab assertion. ripgrep is resolved
  from the checksum-pinned managed runtime. Default/migrated text scale is 1.15.
- Fresh Unreal GUI acceptance: a new project with no prior Intermediate tree prepares
  its UHT-generated reflection header and managed compilation database automatically.
  The actual editor popup contains GetActorLocation and other AActor methods. Accepting
  the USTRUCT's Value completion changes the live buffer correctly while leaving the
  source file on disk unchanged. The first completion waits for the initial parse,
  avoiding clangd's unrelated early index-only results.
  Reopening reuses the managed cache; removing an owned generated header invalidates
  it and UHT recreates the header, including when its own timestamps were current.

- Native Release build with MSVC 2022, C++20, SDL3 and the external CyUI checkout.
- OpenGL3/SDL3 native viewports: real detached editor and panel windows, independent
  OS IDs, move/resize, native close, View restore and docking back to one OS window.
  Two simultaneous GUI instances have separate Core endpoints/live buffers; closing
  the first leaves the second and its service operational. Preferences remain unchanged.
- CTest solution_unreal: nested folders/configurations, missing/external references,
  UTF-8/BOM/UTF-16, malformed/cyclic solutions and workspace confinement. Unreal
  target/module/plugin discovery, invalid engine/target/platform/configuration guards.
- Actual Unreal 5.3: generate a .sln with UBT, compile an Editor module to its DLL,
  run UnrealHeaderTool for USTRUCT/UPROPERTY, generate compile_commands.json and query
  a USTRUCT member definition through shared clangd. Uses an owned data/validation
  fixture; the user's CyTrace_Plugin .sln/.uproject is inspected/rendered read-only.
- CTest cmake_project: detect installed tools; configure, build a selected target
  and execute its artifact with MSVC; configure/build Clang with Ninja and use its
  native compilation database. Inspect real File API targets/compiler information,
  derive Visual Studio analysis commands, and resolve a symbol through clangd that
  requires project include paths (including spaces), generated headers and macros.
  Reconfigure changed macros at the same database path and verify clangd reloads.
  Check saved profiles, unknown tools/targets, path/generator guards, configure
  failure retention, generated-tree search exclusion and unchanged user .clangd.
- CTest core: real file edits, stale/reopened revisions, disk-change rejection,
  UTF-8/BOM/CRLF/CR preservation, Unicode exclusive file creation, traversal rejection,
  ignore rules, unsaved-buffer search, Git staging/unstaging, nested repository paths,
  actual child-process cancellation and a dynamically loaded plugin.
- CTest LSP: installed clangd through the shared native Engine; cross-file member
  and function definitions, references on an unsaved overlay, declaration exclusion,
  result limits, completion, Unicode file URI/UTF-16 positions, surrogate/bounds
  validation, stale revision rejection and shutdown.
- CTest language_lifecycle: a controlled delayed LSP child, edit during an in-flight
  query, reject the obsolete reply, then stop the server during another blocked query.
  A burst of 2000 document overlays verifies that transport backpressure retries
  synchronization before querying instead of dropping notifications.
- Python integration tests in CyCode's private runtime: live native documents
  and write permissions, official MCP SDK roundtrip/invalid input, and two MCP
  roles connected to one shared Core with private job visibility between roles;
  read-only semantic MCP operations on live unsaved text, revision/schema/permission
  rejection and an unchanged disk fixture.
  Terminal sessions and real CMake-built C++ debugging, locals and evaluation are
  exercised over MCP, including process permissions and explicit session cleanup.
  Semantic rename previews and formatting apply/undo are exercised over
  the official MCP client; the reader cannot apply changes while the writer can,
  and arbitrary external SDK source requests are rejected.
  CMake/toolchain jobs run over the official MCP client, including configure/build,
  typed project outputs, profile inspection and refusal of unprivileged configuration.
  Unreal operations are discovered through MCP; read-only project inspection passes
  while generation/index/build require process.execute and invalid configurations
  are rejected by the public input schema.
- Desktop acceptance: launch the actual GUI from another cwd, let it start its own
  shared CyToolsCore service, connect the official MCP client, edit its visible live
  buffer without saving, invoke the native plugin, capture the modified editor and
  shut down the GUI/Core. The original fixture file remains unchanged.
  Definition/reference jobs also query that GUI's shared clangd after the live edit.
- CMake example: configure, build and execute the supplied trusted example through
  native IDE operations. Result: Hello, CyCode! No timeout or process failure.
- Render Graphite, all five CyUI themes, French workspace and French Options. Inspected
  captures for contrast, readable syntax, docking and translated controls. Original
  folder/file-type icons appear in the explorer, document tabs and quick file lookup;
  Unreal captures check the icons and controls in dark/light themes.
- Desktop navigation acceptance: actual GUI/shared clangd in an owned project,
  definition jump after a supplementary Unicode character (both UTF-16 and codepoint
  cursor checked), References results in French navy and English light themes,
  screenshots and clean shutdown. The fixture remains unchanged.
- Desktop CMake acceptance: configure/build a real owned project under a Unicode
  workspace path with spaces in the build directory, reopen its profile in the GUI,
  verify detected tools/target/database state and render the CMake panel in all five
  themes with EN/FR. The source fixture remains unchanged. CLI Windows arguments
  use the Unicode command line.

Artifacts are under data/reports: theme BMPs, desktop-mcp-live.bmp,
navigation-*.bmp/json, cmake-*.bmp/json, keys-*.json, keymap-settings.bmp,
unreal-completion-*.bmp/json, minimal-path-solution.bmp, build-example.json,
benchmark.json and test output. Download/source/build caches
remain under runtime/ and are excluded from source control.

## Search baseline

Corpus: 10,000 synthetic C++ files, 10,390,027 bytes; five runs per operation on this
Windows machine. Measurements include native executable startup and JSON output.

| Operation | Median | Maximum |
|---|---:|---:|
| Initial file listing/index response | 561 ms | 570 ms |
| Literal search, one target | 152 ms | 155 ms |

These are local baseline measurements, not a guarantee for other projects or disks.
The GUI retains its path list in memory and performs queries off its UI thread.
Document metadata snapshots cache dirty state rather than comparing full buffers
every frame. File rows are clipped to the visible portion of the explorer.

## Explicit limits

- This is not Rider feature parity. The native terminal and DAP C++/.NET debuggers are
  implemented; complete refactoring coverage, framework-specific test discovery,
  shader/web previews,
  broader debugger tooling and a marketplace are still pending. Advanced Git branches,
  sync, stashes, issued text-hunk staging and ordinary text-conflict resolution are implemented;
  interactive rebase and complex/binary/deletion conflict UI remain pending.
- CMake, MSBuild and UnrealBuildTool are implemented build adapters. Blueprint/asset
  editing, Live Coding and actual UnrealEditor debugging remain pending.
  Unreal 5.3 was exercised on Windows; other versions/platforms remain unverified.
  Other VCS systems have an extension ABI,
  not bundled working providers.
- Local toolchain validation covers MSVC x64/Visual Studio and Clang/Ninja on Windows.
  GCC discovery is implemented but GCC was not installed or executed here. MSVC/Ninja,
  CMake Presets, custom toolchain files, cross compilation, compiler wrappers and
  advanced module/PCH/unity/framework workflows remain unverified or pending.
  File API analysis commands are derived metadata, not a replacement build system.
- UTF-8 editor files are limited to 4 MiB. Shared Core HTTP requests have the SDK's
  1 MiB body limit. Mixed newlines are retained on no-op saves and normalized to the
  detected convention on edits. Legacy text encodings are rejected rather than converted.
- Dirty buffers override disk results for literal and regex search. Unsaved regex
  and Unicode-insensitive literal snapshots are limited to 128 buffers / 64 MiB.
  The Unicode literal route now shares ripgrep's simple-fold semantics; exact
  and all-ASCII literal matching retain the in-memory path. Actual new Unicode
  regression execution remains pending. Search previews/row counts and process
  output are bounded; previews retain complete UTF-8 scalars.
- The path snapshot is capped at 200,000 files/32 MiB of ripgrep output and cached
  in memory, with 20,000-item/8 MiB pages. Windows notifications invalidate structural
  changes; ignored/open files also reconcile periodically. Global Git ignore changes
  require manual refresh. Persistent path/symbol indexing remains pending; see
  [Workspace monitoring](Workspace.md).
- clangd requires correct compilation flags/compile database for real project analysis.
  Reference results depend on its available index and may be incomplete while it builds.
  Definitions/references omit external locations by default; registered SDK sources
  can be requested and opened read-only through issued references. Other external
  sources remain refused. The current C++ rename does not update Blueprint assets,
  serialized Unreal names or every macro/refactoring case. Complete refactoring
  coverage remains pending.
  Semantic positions/ranges are zero-based UTF-16; text-search columns remain one-based
  UTF-8 byte offsets. Published diagnostics are asynchronous and can lag behind typing.
  Semantic requests are capped at 32 outstanding per backend, with a 15-second
  C++ deadline or 60 seconds for C# including project loading, and LSP
  cancellation on expiry. There is no immediate user cancellation/streaming control yet.
- Core cancellation retains reservations until native operations stop. Cargo/npm/
  standalone-Java task cancellation was exercised previously. CMake/MSBuild/explicit
  Unreal controls are now implemented and Windows-compiled; their new runtime
  scenarios remain suspended. Streaming output and semantic-request cancellation
  are pending. See [Build cancellation](BuildCancellation.md).
- Native CMake/Unreal subprocesses default to 180 seconds (MSBuild 150), with
  timeoutSeconds overrides and a separate persisted desktop preference. Long-build
  runtime acceptance is pending. Output remains capped at 8 MiB.
- Native multi-window behaviour was exercised on Windows. Linux/macOS GUI execution
  remains unverified. ImGui platform viewports have window-manager limitations on
  Linux, particularly Wayland window positioning; no Wayland parity is claimed.
- The default shared MCP configurations represent one read identity and one editing
  identity per GUI instance. Reusing a role shares its job visibility.
- Native plugins are trusted platform-specific binaries. ABI2 provides commands,
  menus, model panels, syntax, project/VCS providers and host-owned LSP/DAP
  contributions, with shared build/project-task exports. Process isolation, hot
  reload, installation/update/rollback, signatures and marketplace remain pending.
  Bundled SVN/P4/Hg/Diversion adapters compile, but their real client/server/GUI
  acceptance is unexecuted. Full builtin project extraction remains pending.
- Dependencies/tools are development prerequisites. There is no tested public installer,
  updater, signing workflow or clean-machine runtime package.

## Reproduce

Start with `python app/scripts/verify_sources.py`. An ordinary `app/scripts/build.py`
build does not build or execute tests. Explicit native validation uses
`python app/scripts/build.py --run-tests` in a separate cache; it is currently
suspended locally. See [Testing](Testing.md) before running the integration commands
below, which launch native programs and sometimes compile generated projects.
Set CYCODE_TEST_CLI to the absolute built CLI and
run private Python -m unittest discover -s app/tests -p test_mcp.py -v.
Run private Python app/scripts/verify_desktop.py, Python app/scripts/verify_gui.py,
Python app/scripts/verify_navigation.py and app/scripts/verify_build.py --cli ABSOLUTE_CLI. Run benchmark.py with the same
--cli argument to regenerate measurements. Tests use owned temporary workspaces;
they do not edit the user's existing projects.
Run app/scripts/verify_cmake.py --cli ABSOLUTE_CLI for toolchain/profile GUI acceptance.
Run private Python app/scripts/verify_windows.py for two-instance/window lifecycle
acceptance, and app/scripts/verify_unreal.py --engine ABSOLUTE_ENGINE_ROOT for actual
UBT/UHT/clangd acceptance. See [Unreal integration](Unreal.md).
Run app/scripts/verify_semantic.py for semantic editing and six-theme preview renders.
After the owned Unreal completion fixture exists, verify_unreal_navigation.py checks
actual engine-header navigation. Navigation/window acceptance fixtures stay under
data/validation so they also run within the managed workspace permissions.
Run verify_terminal.py and verify_debugger.py for actual execution/debugging GUI
acceptance. See [Execution](Execution.md) for bounds, lifecycle and remaining scope.
Run verify_managed_debugger.py for the .NET 8 console DAP and PTY acceptance.
Run app/scripts/verify_semantic_highlights.py for C++ and cross-project C# semantic
color acceptance in hidden desktop windows. It checks the actual OS hidden flag,
live source text (including tabs), unchanged disk sources and backend token results;
captures are written to data/reports/semantic-highlights. --managed-only limits this
check to C#. CYCODE_TEST_GUI can select a built executable. This suite does not open
visible IDE windows.

Run verify_vcs.py for Git panel/shortcut/history/stash/conflict GUI checks.
Run verify_msbuild.py on Windows for solution/project build, C++ index, diagnostic
and .NET GUI acceptance. See [MSBuild](MSBuild.md) for bounds and remaining coverage.

Latest C# milestone regression checks: C++ desktop rename/apply and format/undo,
actual Unreal AActor read-only navigation and native detached/two-instance lifecycle
passed after the completion transaction fix. The current root executable also opened
CyTrace_Plugin.sln read-only: 57 projects, 20 configurations and four existing missing
project references; no build or project-source modification was performed.


## Native shared history and atomic receipts — 2026-11-11

The canonical catalogue now exposes 252 operations. Source/data contracts cover
required live history/document guards, noncancellable native preflight, write
permissions, complete commit receipts and nullable history heads/retention.
The production Windows x64 Release Core and TextBridge static libraries compile
with BUILD_TESTING=OFF, CLI/providers/updater/private diagnostics disabled. No
application or native fixture/test executable is built or run by this validation.
Kaspersky remained active; no new detection was observed during that build.

The existing optional cycode_tests suite gains ordinary/paged two-step Undo/Redo,
causal legacy Undo, stable receipts, abandoned/stale replay refusal, disk conflicts,
preview-cache retention, history bounds and close/reopen identity invalidation.
Those new native scenarios are not executed here. Neither schema tests nor library
compilation prove their runtime outcomes. New Windows GUI, SDK/native history
execution, Linux/macOS and concurrent-agent acceptance remain pending. GitHub
Actions stays disabled. See [the native contract](LargeProjects.md#history).

The source/data checker passed 107 Python and 53 JSON files; all 50 contract
unittests passed. The complete offline CyDoc export passed with 664 localized
pages, 6,779 links/routes, 97 reviewed guide mappings, 27 native help topics and
one explicit IDE help route. DOM checks passed routing, search, EN/FR, six themes,
media/Escape and accessible controls. These are source/data/documentation checks,
not native history or desktop runtime acceptance.


## Consumer-specific native update profiles — 2026-11-11

Production Windows x64 Release cycode_updates compiled for both the historical
CyCode identity and CyCodeIDE/MrMybal/CyCodeIDE/0.2.3. BUILD_TESTING, CLI, providers
and private diagnostics stayed OFF; only native production libraries were built.
CMake compiler-identification probes are build-tool configuration artifacts, not
application/native test payloads. No application, helper or native fixture/test
was run or packaged. Kaspersky stayed active; the final monitored build observed
no new detection. An initial report-only assertion incorrectly counted CMake's
compiler-identification executables; it was corrected to check application/test
artifacts. Native compilation itself succeeded in that initial pass as well.

verify_update_profiles.py checks 27 accepted/rejected CMake configurations with
LANGUAGES NONE, no compiler, network or executable. It verifies actual generated
identity headers, legacy/fork distinctions, mandatory host repository/version and
refusal of unsafe product/repository/version inputs. Eleven in-memory package
regressions pass across the old authoring helper and the product-bound helper:
manifest/hash/root checks, foreign products, untouched destination on rejection,
legacy compatibility, host resource requirements and provider/MCP byte preservation.
New native product/foreign-manifest checks are added to the existing suite but
are not executed here. Download, installer execution, Apply/rollback/recovery,
GUI and non-Windows runtime acceptance remain pending; Actions stays disabled.

Source/data verification passed 109 Python and 53 JSON files; the 50 contract
unittests passed. The complete offline manual export passed 664 localized pages,
6,783 links/routes, 97 reviewed guides, 27 native help topics and two explicit IDE
help routes. Configuration/library builds do not establish actual in-app updates.
