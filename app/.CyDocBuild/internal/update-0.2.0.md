# CyDoc 0.2.0 application update

Date: 2026-11-27. Scope: documentation/reader only in the current Core checkout.
No desktop control, Core/Manager/native test launch, GitHub workflow, push or deployment.

- Built official CyDoc 0.2.0 from exact Git commit 9837f815cdaa67e3206f68e15d04f4700f040dbf.
- Kept the existing application version/branding/personal-data namespace, image/gallery modules and full offline packaging.
- Added two bilingual guides: `host-workflows` and `troubleshooting`. Retained all 341 previous page IDs and 126 aliases, their heading anchors and named media.
- Reworked Core overview/first search/installation/agents and update explanations; grouped historical host interfaces separately; retained public API/schema imports.
- Introduced explicit learning paths, results/failure hints in steps, breadcrumbs and readable component/transaction diagrams. Static diagrams require no graph or Three.js runtime.
- Removed audit/benchmark runner histories from the human reader. Source/developer histories remain in app/Docs and Git. Assistant-specific guidance comes from assistant.md and appears only in generated DocAI.md.

## Verification

`python -B app/scripts/build_documentation.py` passes: 686 localized pages,
7076 links/routes, 100 reviewed developer guide mappings, 27 native help topics,
complete EN/FR and only public API imports. `route-contract.json` is checked for
both editions. Both supported media modules and all local assets/notices are present.

`node app/.CyDocBuild/verify_dom.mjs` passes routing, aliases, translations,
current API examples, hierarchy/path links, keyboard focus, search, six themes,
media/Escape and reading positions. It does not launch a browser/native app.

`node app/.CyDocBuild/verify_browser.mjs --browser <Chrome>` passes 12 real
file:// checks in isolated Chrome 158 headless on Windows, with network blocked:
boot, clicked tutorial link, language/anchor, old alias, diagrams/text alternatives,
focus restoration/Escape, image module, both language searches and 1366/390px layout.
No external runtime requests or reader JS errors. Captures/report are private in
`.cache/browser-020-lmMaal/`. Gitleaks finds no leaks in the 75.77 MB reader export.

## Limits and delivery

No new native F1, physical touch/DPI, embedded WebView, Linux or macOS browser
acceptance. No binary/installer rebuild or publication: existing packages and
public Pages keep their previously published contents until separately updated.
New README routes are validated against this export; publication must deploy this
same complete export, not Markdown. Generate with the build command above.
