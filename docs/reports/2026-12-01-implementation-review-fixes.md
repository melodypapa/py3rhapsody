# Implementation Code Review and Fixes — 2026-12-01

## Scope and method

- **Scope:** entire implementation tree `src/rhapsody_cli/` — 242 Python files, ~36,203 lines.
- **Method:**
  - Automated cross-check of all 126 canonical `IRP*` wrappers against `docs/java_api/` and `docs/reports/pywin32_authority.json` (COM names, property/method shape, parameter order).
  - Manual review of the CLI, session, actions, exchange, core wrapper machinery, and a broad sample of element wrappers.
  - Pattern scans: direct `self._com` calls, legacy probe helpers, `Any` annotations, swallowed exceptions, dead code.
  - Every reported issue was independently re-verified by two review sub-agents before being fixed.
- **Baseline:** `main` at `0068d14b` (merge of PR #243).
- **Fix branch:** `fix/review-findings`.
- **Fix commit:** `d6221c28` — `fix(review): correct exchange bindings, session instance tracking, and relation dispatch`.

The automated binding cross-check found **no COM name, property/method shape, argument order, or `register_wrapper` collision defects** in the 127 committed interface reports. All findings below are behavior/logic defects.

## Summary

| # | Severity | Area | Finding | Status |
| --- | --- | --- | --- | --- |
| 1 | Critical | Exchange / import | Importer calls non-existent setters (`set_type`, `set_classifier`, `set_base_event`, `set_super_event`, `set_visibility`, `set_body`) | Fixed |
| 2 | Critical | Exchange / export | Exporter reads non-existent getters (`get_type`, `get_classifier`, `get_base_event`, `get_super_event`, `get_body`) and silently drops data | Fixed |
| 3 | Critical | Session | Non-`--attach-only` connections are always labelled `launched`; `disconnect` then quits a user-owned Rhapsody | Fixed |
| 4 | Major | Wrapper / cast | `IRPRequirement` and `IRPInteractionOperand` are re-cast to a parent interface by `IRPModelElement.__init__` | Fixed |
| 5 | Major | Wrapper / registry | No registry key maps to `IRPRelation`, so `add_relation_to()` returns `IRPModelElement` at runtime | Fixed |
| 6 | Major | Connection UX | `connect(show_gui=False)` never hides a launched Rhapsody window; `--no-gui` is ineffective | Fixed (Windows live check pending) |
| 7 | Major | CLI / export | `export --file` without `--path` fails despite the documented "defaults to root" behavior | Fixed |
| 8 | Minor | Core | Legacy `_get_method_or_property` / `_set_method_or_property` probes remain with zero call sites | Fixed (deleted) |

## Finding details

### 1. Importer called setters that do not exist — Critical

**Evidence:** `src/rhapsody_cli/exchange/importer.py` previously called `arg.set_type(...)`, `attr.set_type(...)`, `obj.set_classifier(...)`, `event.set_base_event(...)`, `event.set_super_event(...)`, `relation.set_visibility(...)`, and `requirement.set_body(...)`. The wrappers expose Python properties instead (`IRPVariable.type`, `IRPEvent.base_event/super_event`, `IRPAnnotation.body`), and `IRPRelation.visibility` is read-only in the catalog. `_wire_element()` has no try/except, so any typed import raised `AttributeError` and aborted with "Import failed".

**Modification:**

- `arg.type = classifier`, `attr.type = classifier` (property setters).
- `obj.of_class = classifier` (catalog-backed; `IRPInstance` extends `IRPRelation`).
- `event.base_event = target`, `event.super_event = target`.
- `requirement.body = cast(str, spec["body"])`.
- Relation `visibility` cannot be written through pywin32; the importer now records a warning instead of crashing.

### 2. Exporter silently dropped references — Critical

**Evidence:** `src/rhapsody_cli/exchange/exporter.py` used `_safe_get(element, "get_type")` and similar names. `_safe_get()` returns `None` when the attribute is missing, so `data_type`, `classifier`, `base_event`, `super_event`, and `body` were always omitted from exported YAML without any warning.

**Modification:**

- `_safe_prop(arg, "type")`, `_safe_prop(attr, "type")`.
- `_safe_prop(obj, "of_class")`.
- `_safe_prop(event, "base_event")`, `_safe_prop(event, "super_event")`.
- `_safe_prop(requirement, "body")`.
- `IRPEventReception.get_event()` is a real COM method and was correctly left on `_safe_get`.

### 3. Session instance tracking could kill a user-owned Rhapsody — Critical

**Evidence:** `RhapsodyApplication.connect()` tries `_attach()` first when `launch_only` is false. `ConnectAction` nevertheless wrote `instance_type = "attached" if effective_attach_only else "launched"`, so a successful attach was recorded as `launched`. `DisconnectAction` calls `app.quit()` for every session marked `launched`.

**Modification:**

- `RhapsodyApplication` now exposes `connected_via_attach`: `True` after `_attach()`, `False` after `_launch()`.
- `ConnectAction` records `instance_type` from that flag.
- `disconnect` therefore quits only instances this tool actually launched.

### 4. Base constructor overwrote the concrete interface cast — Major

**Evidence:** `IRPRequirement.__init__` cast a generic dispatch to `IRPRequirement`, then `IRPModelElement.__init__` re-cast it using the inherited `_PYWIN_INTERFACE = "IRPAnnotation"`, so `requirementID` was requested from the wrong interface. `IRPInteractionOperand` inherited `"IRPCollaboration"` and lost `containedMessages` / `interactionConstraint` the same way.

**Modification:**

- `IRPRequirement` declares `_PYWIN_INTERFACE = "IRPRequirement"`; the custom cast helper and `__init__` were removed.
- `IRPInteractionOperand` declares `_PYWIN_INTERFACE = "IRPInteractionOperand"`.

### 5. `add_relation_to()` returned the wrong runtime type — Major

**Evidence:** `IRPClassifier.add_relation_to()` / `add_relation()` wrap the COM result and cast it statically to `IRPRelation`, but no `register_wrapper` key mapped to `IRPRelation`. `wrap()` therefore returned `IRPModelElement`, and relation members such as `inverse`, `of_class`, and `other_class` were unavailable. Integration tests already documented the `AssociationEnd` meta class returned by COM.

**Modification:** `irp_relation.py` now registers:

```python
IRPModelElement.register_wrapper("Association", IRPRelation)
IRPModelElement.register_wrapper("AssociationEnd", IRPRelation)
```

### 6. `--no-gui` was a no-op on launch — Major (Windows live check pending)

**Evidence:** `RhapsodyApplication.connect()` called `set_hidden_ui(False)` only when `show_gui` was true; with `show_gui=False` it never hid the newly launched window, so the documented "controls whether its GUI window is visible" contract was not honored.

**Modification:** after `_launch()` the facade now always applies the requested state:

```python
app.set_hidden_ui(not show_gui)
```

The unit test was updated to assert `set_hidden_ui(True)` for `show_gui=False`. The visible result must still be confirmed on Windows with Rhapsody; on macOS only the contract is tested.

### 7. `export` without `--path` always failed — Major

**Evidence:** the help text says the path "defaults to root", but `ExportAction.execute()` unconditionally called `_resolve_and_validate_package(args.path)`. With `--path` omitted, the resolver returns the project root (`meta_class == "Project"`), which `AbstractPackageAction._resolve_and_validate_package()` rejects because it requires `"Package"`.

**Modification:** export now mirrors import:

```python
package = self._get_active_root() if not args.path else self._resolve_and_validate_package(args.path)
```

### 8. Dead legacy probe helpers — Minor

**Evidence:** `ComHelper._get_method_or_property()` / `_set_method_or_property()` had zero call sites in `src/` after every wrapper migrated to the single-member rule.

**Modification:** both methods were deleted from `models/core.py`, and the legacy note in `docs/CODE_GUIDELINES.md` now states that the pair has been removed and no runtime name probing remains.

## Test and gate results

| Gate | Result |
| --- | --- |
| Unit suite | **2732 passed** |
| Integration suite | **1004 collected** (macOS: collection only) |
| `verify_sync.py` for changed wrappers | IRPRelation, IRPRequirement, IRPAnnotation, IRPInteractionOperand — all pass |
| Ruff | clean |
| Black | clean (595 files unchanged) |
| mypy (`src/`, 242 files) | clean |

New or updated tests:

- `tests/unit/test_application.py` — attach flag, `show_gui=False` hides the window.
- `tests/unit/actions/test_session_action.py` — records `attached` vs `launched`, plus a launched-path case.
- `tests/unit/actions/test_exchange_payload.py` — export without `--path` uses `_get_active_root()`.
- `tests/unit/exchange/test_importer.py` — property-assignment assertions and the read-only visibility warning.
- `tests/unit/exchange/test_exporter.py` — property-based `type` / `of_class` / `base_event` / `super_event` / `body` mocks.
- `tests/unit/models/com/telelogic/rhapsody/core/test_irp_relation.py` — `Association` and `AssociationEnd` wrap to `IRPRelation`.

## Residual risks and follow-ups

1. **Windows live verification:** findings 1–7 are validated by fakes and unit tests only. The exchange round-trip, relation dispatch, attach/launch tracking, and `--no-gui` behavior must be exercised against a real Rhapsody instance (`pytest tests/integration --rhapsody-hidden-ui`).
2. **Relation visibility:** pywin32 exposes `IRPRelation.visibility` read-only. Imports now emit a warning and skip the value; a supported write path is not available in the catalog.
3. **Object classifier import:** the importer now writes `of_class`; whether that produces the same model shape as the removed hypothetical `setClassifier` must be confirmed live.
4. **CI environment:** the full Python 3.8/3.9 `mypy src/ tests/` gate and Windows matrix were not run locally on macOS; only the local gate above was executed.
