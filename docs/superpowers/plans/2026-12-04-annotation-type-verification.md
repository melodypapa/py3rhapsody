# Wrapper Type-Annotation Verification Implementation Plan

**Goal:** Extend the rhapsody-sync Step 8 gate (`verify_sync.py`) with machine verification of wrapper **type annotations** — method parameter types, return types, and property types — checked against both evidence sources: the JavaDoc signatures (`docs/java_api/**/<INTERFACE>.html` `<PRE>` blocks) and the pywin32 authority catalog (`docs/reports/pywin32_authority.json` `signatures` section, the "pywin32 COM type"). Fix every finding in the existing tree in the same change; the skill documents the rule (SKILL.md 0.4.0 → 0.5.0).

**Architecture:** New `verify_wrapper_annotations(root, interface, wrapper_source)` in `.agents/skills/rhapsody-sync/scripts/sync_tools.py`, wired into `verify_sync_artifacts` beside `verify_wrapper_bindings`. AST-based, py3.8-safe (no `ast.unparse`). Skill edit tested machine-gate-style in-session (no subagents, per standing preference).

**Tech Stack:** stdlib `ast`/`re`/`html`/`json`, pytest (skill test suite `.agents/skills/rhapsody-sync/tests/test_sync_tools.py`), JavaDoc HTML parsing, pywin32 catalog JSON.

## Global Constraints

- Follows the existing sync law: JavaDoc is authoritative for the Python-facing contract; pywin32/COM is authoritative for the COM call shape; the catalog arbitrates conflicts.
- No `Any` annotations; ruff/black/mypy/unit gates must stay green; `scripts/ci-local.sh` before any push.
- Branch: `feature/annotation-type-verification` (created).
- Findings on already-synced wrappers are **fixed in this change** (user decision: "fix everything now").

## Checker rules (machine-enforced, all fail Step 8)

1. `MISSING_ANNOTATION` — every own public member (method, `@property` getter/setter) carries a return annotation and fully annotated parameters. Presence is absolute; not waivable.
2. `RETURN_TYPE_MISMATCH` / `PARAMETER_TYPE_MISMATCH` — annotations must conform to the JavaDoc signature via the Java→Python mapping (`String`→`str`, `int`/`long`→`int`, `boolean`→`bool`, `double`/`float`→`float`, `void`→`None`, `IRP*`→same-named wrapper, `Enumeration`→`IRPCollection`; unknown Java types → no opinion; `Optional[X]`/`X | None` conforms to JavaDoc `X`). Overloads accumulate — an annotation conforming to **any** declared overload conforms.
3. `PARAMETER_COUNT_MISMATCH` — stub or JavaDoc-only member arity must match JavaDoc; for catalog-bound members the pywin32 signature stays authoritative (count not re-judged).
4. `COM_PARAMETER_TYPE_MISMATCH` — parameter annotations must agree with the catalog's recorded COM parameter types; numeric/bool variants mutually convertible (validator precedent `_NUMERIC_VARIANTS`).
5. Property evidence: getter → JavaDoc `getX()` or bare-name accessor; setter → `setX()` only (bare name would resolve to the getter's signature).
6. `NotImplementedError` stubs are checked like any member via their docstring `Reference:` line — machine-enforces "stub must preserve the Java method signature".

### Conformance allowances (principled, not waivers)

- **Body-conversion contracts**: a member whose body converts the COM result (`return bool(self.get_com_property(...))` etc.) defines the Python-facing type; the annotation must match the conversion. Param-side `1 if x else 0` / `int(x)` conversions likewise define what callers pass (actor setter pattern, AGENTS.md-documented).
- **Covariant returns**: a wrapper annotation naming a registered project subclass of the JavaDoc type conforms (`RhapsodyApplication` ⊂ `IRPApplication`), via the `src/rhapsody_cli` class base index.
- **COM-authoritative params**: when the catalog records a primitive (`str`/`int`/`bool`/`float`) where JavaDoc declares an object type (e.g. `setActiveConfiguration(java.lang.String)` in pywin32 vs `IRPConfiguration` in JavaDoc), COM wins. A catalog slot recorded as `object` (VT_BYREF, e.g. `IRPCollection.setString`) is outside the JavaDoc type system entirely — no JavaDoc judgment.

### Waiver ledger

`docs/reports/sync-todo/annotation-waivers.md` — one `## <INTERFACE>` section per wrapper, rows `| Member | Code | Evidence |`; a waiver suppresses exactly that (member, code) finding. Missing ledger = no waivers. Reviewed, evidence-required deviations only.

## Sweep dispositions (93 raw findings → 31 after checker upgrades → target 0)

**Fixed in wrappers (annotations tightened / bodies corrected):**

- `IRPPackage`: `add_panel_diagram`→`IRPPanelDiagram`, `add_event`/`find_event`/`delete_event`→`IRPEvent`, `add_node`/`find_node`→`IRPNode`, `add_module`→`IRPModule`, `add_type`/`find_type`/`delete_type`→`IRPType`, `delete_class`→`IRPClass`, `delete_actor`→`IRPActor`, `delete_use_case`→`IRPUseCase`, `delete_global_function`→`IRPOperation`, `find_global_object`/`delete_global_object`→`IRPRelation` (JavaDoc authority; stale `IRPGlobalObject` Reference lines corrected), `add_global_variable`/`find_global_variable`/`delete_global_variable`→`IRPAttribute`, `re_calculate_events_base_id` now returns `int`.
- `IRPClass`: `add_link`/`add_link_to_part_via_port` params→`IRPInstance`/`IRPRelation`/`IRPPort`; `is_abstract` setter `bool`→`int` (JavaDoc `setIsAbstract(int)`).
- `IRPPort`: `port_contract` setter + 4 provided/required-interface params→`IRPClass`.
- `IRPProject`: `delete_component`→`IRPComponent`, `add_profile`→`IRPProfile`, `highlight_from_code` now returns the wrapped `IRPModelElement`, custom-view params→`IRPPackage`, `apply_roundtrip_diff_merge`→`IRPProject`, `get_roundtrip_shadow_model`→`IRPProject | None`, `remove` now returns `int`, `set_object_explicit`/`set_object_implicit`→`IRPInstance`.
- `IRPApplication`: `compare_sequence_diagram` params→`IRPSequenceDiagram`, `create_domain_from_profile`→`IRPProfile`, `open_diagram_view` param→`IRPDiagram`, `get_the_code_generator_interface`→`IRPCodeGenerator`, `get_the_external_code_generator_invoker`→`IRPExternalCodeGeneratorInvoker`, `get_the_integrator_interface`→`IRPIntegrator`, `get_the_java_plugins_interface`→`IRPJavaPlugins`, `get_the_roundtrip_interface`→`IRPRoundTrip` — the five `get_the_*` members previously leaked raw COM dispatches; now wrapped + cast per §5's return-conversion rule.
- `IRPRhapsodyServer.initialize_application` / `IRPInternalOEMPlugin.rhp_plugin_set_application`: param widened to `IRPApplication` (bodies only use `._com`; JavaDoc-conformant).

**Waived (documented deliberate deviations, ledger rows with evidence):**

- `IRPApplication.create_new_project` → `IRPProject | None` vs JavaDoc `void` — documented Python improvement (returns the created project).
- `IRPProject.import_package_from_rose` → `IRPPackage` vs JavaDoc `void` — documented Python improvement.
- `IRPAssociationRole.role_type` → `IRPClassifier` vs JavaDoc `String` — COM property returns an element; body wraps it.
- `IRPHyperLink.get_display_option` / `set_display_option` count vs JavaDoc 2-param accessor — COM exposes `displayOption` property-shaped; the shape gate mandates `@property`.
- `IRPApplication.open_active_x_view` / `open_diagram_view` / `get_plug_in_window` → `object` vs `IRPAXViewCtrl`/`IRPPlugInWindow` — no Python wrapper exists for those types yet; wrapper creation is its own future sync run.

## Tasks

- [x] RED baseline: defect fixture (`/tmp/annot-baseline/repo`) passes the current gate — documented (exit 0 with wrong return, missing param annotation, wrong COM param type).
- [x] RED: 13 failing tests for the annotation check in `test_sync_tools.py`.
- [x] GREEN: `verify_wrapper_annotations` implemented + wired into `verify_sync_artifacts`; defect fixture now fails with the three seeded codes.
- [x] Checker upgrades (TDD): body-conversion contracts, covariant returns, COM-authoritative params, VT_BYREF `object` slots, overload-aware JavaDoc parsing, waiver ledger — 110 skill tests green.
- [x] Sweep fixes: IRPPackage, IRPClass, IRPPort, IRPProject, IRPApplication (5 `get_the_*` wraps), IRPRhapsodyServer, IRPInternalOEMPlugin.
- [x] Write `docs/reports/sync-todo/annotation-waivers.md` with the seven waiver rows + evidence (committed in `b90f1de9`).
- [x] Update SKILL.md §3/§8 for the new semantics (conversion contracts, covariance, COM-authoritative params/overloads, waiver ledger) + red-flags row; keep skill-text test green (v0.5.0, committed in `b90f1de9`).
- [x] Follow-up sweep caught 11 findings missed by the first pass — all fixed in wrappers, no new waivers: IRPApplication ×6 (`create_progress_bar`/`get_progress_bar` → `IRPProgressBar`, `remove_progress_bar` param → `IRPProgressBar`, three `n_handle` params → `int`), IRPUnit ×5 (4 returns → `IRPUnit`; `set_read_only` resolved by the checker fix below).
- [x] Checker gap fix (TDD): `_param_conversions` now sees `1 if x else 0` / `int(x)` inside `call_com(lambda: ...)`, the documented actor-setter shape — skill suite now 111 tests.
- [x] Unit-test call-site updates for tightened params (mypy full-tree gate): `cast(IRPProgressBar, ...)` at the unit and integration `remove_progress_bar` call sites; full-tree mypy clean.
- [x] Full verification: sweep reports 0 findings, skill suite green, unit suite green, `ruff`/`black` clean, full CI gate green on the Python 3.9 venv.

## Verification

```bash
python /tmp/annotation_sweep.py                        # offline sweep across all 127 wrappers → TOTAL: 0 finding(s)
python -m pytest -o addopts= .agents/skills/rhapsody-sync/tests -q              # 111 passed
PYTHONPATH=src python -m pytest tests/unit -q -o addopts=                       # 2738 passed
ruff check src/ tests/ && black --check src/ tests/                            # clean
python -m mypy src/ tests/                                                     # 596 files, no issues

# Full CI gate. scripts/ci-local.sh hardcodes the macOS venv bin/ path; on
# Windows run its exact steps against .venv-ci/Scripts/ (Python 3.9.6):
.venv-ci/Scripts/ruff.exe check src/ tests/
.venv-ci/Scripts/black.exe --check src/ tests/
.venv-ci/Scripts/mypy.exe src/ tests/
.venv-ci/Scripts/python.exe -m pytest tests/unit -q                            # 2738 passed, 93.54%
.venv-ci/Scripts/python.exe -m pytest tests/integration --collect-only -q      # 1005 collected
```
