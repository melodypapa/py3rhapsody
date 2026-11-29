# Getting Started Guide, `demo` Command, and Example Verification — Design

- **Date:** 2026-11-29
- **Branch:** `feature/getting-started-demo`
- **Status:** Approved

## Goal

Turn the IBM PDF tutorial `docs/java_api/rational_rhapsody_api_getting_started.pdf`
(39 pages, Feb 2015) into three deliverables, with the example logic implemented
exactly once:

1. **RST guideline** — a Python-first translation of the PDF's Q&A tutorial in
   `docs/user_guide/getting_started_with_the_api.rst`.
2. **`demo` root command** — one subcommand per runnable PDF example, runnable
   live by anyone with Windows + Rhapsody.
3. **Integration tests** — thin tests that invoke the same demo code, so CI
   (`windows-latest`) verifies every PDF example keeps working.

## Decisions (user-approved)

| Question | Decision |
| --- | --- |
| Guideline language | **(a)** Python-first translation using `rhapsody_cli`; Java names mentioned only where mapping is non-obvious |
| Test placement | **(a)** `tests/integration/getting_started/` (wrapper-level live tests; repo's `tests/system/` is CLI-subprocess only, not a fit) |
| Env-dependent steps | **(a)** graceful skip with clear reasons; no hard failures on unequipped boxes |
| Tests vs demo | **(C)** demo command is the single source of truth; tests invoke the same action code |

## 1. RST guideline

- File: `docs/user_guide/getting_started_with_the_api.rst`.
- Mirrors the PDF's Q&A section flow (18 sections), each with:
  short prose → Python code block using `rhapsody_cli` → a
  "Run it live: ``rhapsody-cli demo <name>``" pointer.
- The PDF's Java/Eclipse setup section becomes Python setup
  (`pip install`, `RhapsodyApplication.connect()`).
- Property-vs-method mapping noted per COM wrapping rules
  (e.g. `getGeneralizations()` → `generalizations` property;
  `setIsConstant(1)` → `is_constant = 1`).
- Wired into `docs/index.rst` User Guide toctree, after `quickstart`.

## 2. `demo` root command

- New root command `demo` registered in `build_registry()`
  (`src/rhapsody_cli/cli/cli.py`), subcommand-per-example, actions under
  `src/rhapsody_cli/actions/demo/<name>.py`, exported via
  `actions/demo/__init__.py`, listed in the command's `get_actions()`.
- Each action prints step-by-step progress
  (`[1/7] Adding package Vehicles ... OK`) and **returns a structured result
  dict**; `execute()` renders it, tests assert on it.

| Subcommand | PDF source | Notes |
| --- | --- | --- |
| `demo model-elements` | §3–6 snippets | create/open project, `add_package`, `find_nested_element`, `add_new_aggr` |
| `demo collections` | §7 snippet | meta-class/interface-name map via `get_nested_elements_recursive` |
| `demo properties` | §9 snippet | `get_property_value` / `set_property_value` / `get_property_value_explicit` |
| `demo collection-tricks` | `CollectionHandler` | `empty`/`add_item`/`set_size`/`set_model_element` + diagram populate |
| `demo diagrams` | §12 two snippets | `populate_diagram` incl. `fromto` pulling in CoolJeep |
| `demo codegen` | §13 | `generate_elements` + `generate` |
| `demo build-run` | §14 | `build_type`/`build_set`/`add_initial_instance`/`initialization_code`/`generate`/`build`/`run_application` — Java target; skips without toolchain |
| `demo save-close` | `HelloWorldModel` | `save`/`close` |
| `demo statechart` | `StatechartDesigner` | full statechart build; JOptionPane block becomes assertions on extracted info (no dialog) |
| `demo reports` | `ExtractInfo` | `report` + `get_picture`/`get_picture_as`; ReporterPLUS step skips when templates absent |
| `demo class-demo` | `ClassDemo` | generalizations, attributes, operations, ctor/dtor, bodies, return types |

- Common behavior:
  - Each demo creates a throwaway project under
    `%TEMP%\rhapsody-cli-demo\<example>\`; never touches an open user project.
  - Uses the session app (attach-or-launch, same as tests).
  - Cleans up artifacts unless `--keep` is passed.
- Shared prerequisite helpers (in `actions/demo/support.py`):
  - ReporterPLUS template discovery with env override
    `RHAPSODY_REPORTERPLUS_TEMPLATES`.
  - Toolchain availability check for build/run (Java target first — this
    machine has the bundled JDK; C++ requires an external compiler).
  - Skips print `SKIP: <reason>` lines; tests convert them to `pytest.skip`.

## 3. Tests

- `tests/integration/getting_started/test_<name>.py` — one module per demo
  subcommand. Calls the demo action's core runner directly with the session
  `rhapsody_instance` fixture; asserts on structured results. Auto-skip
  without Rhapsody (existing fixture behavior).
- `tests/unit/actions/test_demo_*.py` — argument registration, registry
  wiring, result-shape tests with `make_fake_element`/`make_fake_collection`
  fakes (no COM).

## 4. Wrapper gaps (strict TDD, unit tests first)

- `IRPAttribute.default_value` — property get/set
  (catalog: `defaultValue: property`).
- `IRPAttribute.set_type_declaration(...)` — method
  (catalog: `setTypeDeclaration: method`).
- Nothing else is missing: verified all ~90 API members used by the PDF
  against `docs/reports/pywin32_authority.json` and the existing wrappers.

## 5. Risks

- `create_graphics()` / `getPictureAs("JPG")` under hidden-UI mode may render
  nothing or prompt. Demos run with visible UI by default; per AGENTS.md any
  remaining modal prompt is recorded as a blocker, not silently hidden.
- `run_application()` spawns a real executable: only called after the
  toolchain check; we assert on clean COM return, never on its output.

## Out of scope

- Re-drawing the PDF's interface-inheritance diagram (link to
  `docs/java_api` / `api/elements.rst` instead).
- Per-class wrapper sync work (this is not a `rhapsody-sync` run).
- CLI-subprocess (`tests/system/`) coverage of `demo` — parsing-only checks
  live in unit tests.
