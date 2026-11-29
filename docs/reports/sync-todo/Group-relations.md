# Sync todo — `relations`

**8 classes** · ✅ 2 archived · ⚠️ 6 complete with deviation · ⬜ 0 open

**Deviation audit (2026-11-29):** every `⚠️ complete with deviation` row in this group is driven by user-approved skips or blocked getters (issue #202), not by confirmed `NotImplementedError` stubs. The Java API probe found no `RhapsodyRuntimeException: Not implemented` member in this group: `setExtensionPoint` reports "Can't modify generalization. This is not a use case inheritance.", `setDescriptionAndHyperlinks` reports "The parameter is incorrect.", and `changeTo("AssociationRole")` fails with "Can't modify". None of these are stub-eligible under the new rule.

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

## Step legend

| Step | Meaning |
| --- | --- |
| ① §1 | publish the per-run checklist with a subtask per target-owned JavaDoc member |
| ② §2 | resolve the wrapper, inheritance, exports, and tests; move to the canonical package |
| ③ §3 | reconcile every owned member against JavaDoc, pywin32, and the Python wrapper |
| ④ §4 | failing fake-COM unit tests first, then migrate the legacy sites |
| ⑤ §5 | integration coverage on the mirrored path; live run on Windows |
| ⑥ §6 | update the per-class requirement document |
| ⑦ §7 | update the per-class RST page and its toctree entry |
| ⑧ §8 | run the validator, `verify_sync.py`, skill tests, both suites, and the quality gate |

`[x] §2` on every row records the 2026-11-24 bulk package move; other steps show their evidence inline when it differs from the legend.

## At a glance

| # | Class | Interface | Legacy source | Sites | Owned | Steps | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `irp_instance_api_report` | IRPInstance | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 2 | `irp_relation_api_report` | IRPRelation | `elements/relations/model_relation.py` | 27 | 31 | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 3 | `irp_dependency_api_report` | IRPDependency | `rhapsody_cli/models/elements/relations/model_dependency.py` | 2 | 7 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 4 | `irp_generalization_api_report` | IRPGeneralization | `rhapsody_cli/models/elements/relations/model_generalization.py` | 5 | 10 | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 5 | `irp_association_role_api_report` | IRPAssociationRole | `rhapsody_cli/models/elements/relations/model_association_role.py` | 3 | 3 | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 6 | `irp_hyper_link_api_report` | IRPHyperLink | `rhapsody_cli/models/elements/relations/model_hyperlink.py` | 2 | 5 | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 7 | `irp_port_remediation` | IRPPort | — | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 8 | `irp_port_api_report` | IRPPort | `models/elements/relations/model_port.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |

## Row details

<details>
<summary><code>irp_instance_api_report</code> · IRPInstance · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-03-19):** API sync is complete with deviation; `verify_sync.py IRPInstance --strict-getters` passes; issue #202 remains open for two live blockers. This is not a live-green claim.
- **Note:** the wrapper moved to the canonical package. `IRPInstance.__init__` casts a generic pywin dispatch to the concrete wrapper interface; integration fixtures use documented `IRPPackage.add_global_object` to create authentic typed objects. The `add_relation_to_the_whole` fixture now creates a Composition association, links whole/part objects, and verifies the part's incoming link before calling the target method. The `instantiated_by` fixture uses a same-class `void()` constructor. Both live readbacks still return `None`; `get_all_nested_elements` and `update_contained_diagrams_on_server` are documented-unavailable stubs.
- [x] ① §1 — 13-member JavaDoc inventory published in the wrapper checklist and the report.
- [x] ② §2 — canonical wrapper and mirrored unit test confirmed; report Java package line present; no compatibility shim.
- [x] ③ §3 — typelib catalog merged for IRPInstance only; validator 0 actionable; 12 Python members vs 13 Java members (2 stubs documented unavailable).
- [x] ④ §4 — added test-first pywin dispatch casting (red then green); `test_irp_instance.py` unit module: 17 passed. The constructor casts to the concrete wrapper's exact Java interface; Ruff, Black, and mypy are clean.
- [x] ⑤ §5 — focused live tests: 6 passed, 2 explicitly user-approved skips. Using `addGlobalObject` and real class attributes verifies attribute-value round-trip, in/out links, initializer arguments, and explicit/implicit transitions. A follow-up live probe verified the `addRelationToTheWhole` precondition with a real Composition link (visible through `getInLinks`), but the method still returned `None`. The `instantiatedBy` probe now uses `addConstructor("void()")`; setter call completes but getter readback remains `None`. Both live deviations are P0 rows and remain tracked in issue #202; not live-green.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_instance.md` holds SWR_ELEM_00009 (moved from the legacy monolith, which no longer contains it).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_instance.rst` documents all 12 public members; toctree entry added in `docs/api/elements.rst`.
- [x] ⑧ §8 — `verify_sync.py IRPInstance --strict-getters`, the skill harness (90 passed), focused integration (6 passed / 2 approved skips), unit module (17 passed), subclass regression modules (31 passed), Ruff, Black, and mypy pass. The skipped live behavior is still an open P0 and issue #202; no live-green claim.

</details>

<details>
<summary><code>irp_relation_api_report</code> · IRPRelation · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-29):** the 2026-11-26 ledger note was stale — canonical wrapper, committed package-path report, mirrored tests, requirement doc, and RST page all exist. All eight steps pass; one member-level getter blocker stays open, so the class is complete with deviation, not archived.
- [x] ① §1 — 31 owned JavaDoc members inventoried; report Summary declares `- Java package: com.telelogic.rhapsody.core`; getter matrix has one row per owned property.
- [x] ② §2 — canonical wrapper `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_relation.py` and mirrored tests confirmed; no shim needed.
- [x] ③ §3 — report regenerated from authority; validator 0 actionable deviations; 20 MATCH bindings; no unavailable stubs for this interface.
- [x] ④ §4 — focused unit 27 passed with `PYTHONPATH=src python -m pytest tests/unit/models/com/telelogic/rhapsody/core/test_irp_relation.py --cov=rhapsody_cli.models.com.telelogic.rhapsody.core.irp_relation --cov-report=term-missing -q -o addopts=` → 95 statements, 18 branches, 0 missing/partial, 100.00%; full unit suite 2422 passed.
- [x] ⑤ §5 — Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_relation.py --rhapsody-hidden-ui -q -o addopts=` → **18 passed** in 28.17s, 0 failed / 0 skipped / 0 xfail. Added `test_qualifier_returns_name_of_attached_qualifier_element`: creates a real attribute on the association's source class, attaches it with the documented `add_qualifier`, and asserts the `qualifier` property returns that attribute's name (identity/value). Open member-level blocker: `object_as_object_type` — `IRPClassifier.addRelationTo` requires `IRPClassifier` endpoints so no object-typed relation fixture exists, and a live class-to-class association returns `None`; P0 row added, exact catalog binding retained.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_relation.md` present.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_relation.rst` present with the verifier-recognized anchor and all public members.
- [x] ⑧ §8 — `verify_sync.py IRPRelation --strict-getters` green (2 advisory inherited-member-only notes); skill harness 90 passed; full unit 2422 passed; live 18 passed; ruff/black/mypy clean. Files changed this run: generated report, getter matrix, P0 index, group ledger, and the mirrored integration test only — no wrapper change was needed.

</details>

<details>
<summary><code>irp_dependency_api_report</code> · IRPDependency · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** the 2026-11-26 ledger note was stale — the canonical wrapper, committed package-path report, mirrored tests, requirement doc, and RST page all exist on current `main`. All eight steps verified and archived.
- [x] ① §1 — 7 owned JavaDoc members inventoried; report Summary declares `- Java package: com.telelogic.rhapsody.core`; getter matrix rows present.
- [x] ② §2 — canonical wrapper `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_dependency.py`, mirrored unit/integration tests, and docs confirmed; no shim needed.
- [x] ③ §3 — `validate_interface.py IRPDependency --source authority`: 0 actionable deviations; 3 MATCH bindings (`dependent`, `depends_on`, `set_owner_without_changing_dependent`), 2 `UNAVAILABLE_DOCUMENTED` stubs (`is_need_to_migrate`, `set_link_type`).
- [x] ④ §4 — focused unit 12 passed with `PYTHONPATH=src python -m pytest tests/unit/models/com/telelogic/rhapsody/core/test_irp_dependency.py --cov=rhapsody_cli.models.com.telelogic.rhapsody.core.irp_dependency --cov-report=term-missing -q -o addopts=` → 20 statements, 2 branches, 0 missing/partial, 100.00%; full unit suite 2422 passed.
- [x] ⑤ §5 — Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_dependency.py --rhapsody-hidden-ui -q -o addopts=` → **7 passed** in 28.28s, 0 failed / 0 skipped / 0 xfail. Two advisory inherited-member-only notes (`name`, `owner`) remain; no exception assertions.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_dependency.md` present.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_dependency.rst` present with the verifier-recognized anchor and all public members.
- [x] ⑧ §8 — `verify_sync.py IRPDependency --strict-getters` green; skill harness 90 passed; full unit 2422 passed; live 7 passed; ruff/black/mypy clean. No wrapper, test, report, requirement, or RST changes were needed — this run records evidence and closes the row.

</details>

<details>
<summary><code>irp_generalization_api_report</code> · IRPGeneralization · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-29):** wrapper migrated to COM-shaped properties, docs/tests/regenerated report landed, live integration passes; one `extension_point` blocker stays open, so the class is complete with deviation.
- [x] ① §1 — 10 owned JavaDoc members inventoried; report Summary declares `- Java package: com.telelogic.rhapsody.core`; getter matrix rows seeded for all 5 owned properties.
- [x] ② §2 — canonical wrapper and mirrored unit/integration tests confirmed; no shim needed.
- [x] ③ §3 — report regenerated from authority; validator 0 actionable deviations. All five JavaDoc accessor pairs are COM properties (`baseClass`, `derivedClass`, `extensionPoint`, `isVirtual`, `visibility`), all writable per the generated typelib's `_prop_map_put_`.
- [x] ④ §4 — new fake-COM property tests written first (5 red), then the five legacy `_get_method_or_property` sites replaced with `get_com_property` / `set_com_property` bindings; focused unit 7 passed with `PYTHONPATH=src python -m pytest tests/unit/models/com/telelogic/rhapsody/core/test_irp_generalization.py --cov=rhapsody_cli.models.com.telelogic.rhapsody.core.irp_generalization --cov-report=term-missing -q -o addopts=` → 36 statements, 0 branches, 0 missing/partial, 100.00%; full unit suite 2427 passed. Exchange exporter/importer and their unit tests migrated to the property surface; test_irp_class.py updated.
- [x] ⑤ §5 — Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_generalization.py --rhapsody-hidden-ui -q -o addopts=` → **4 passed** in 27.59s, 0 failed / 0 skipped / 0 xfail. Populated identity assertions for `base_class` / `derived_class` on a real class generalization; `visibility` / `is_virtual` round-trip live. Open member-level blocker: `extension_point` — JavaDoc and COM both type it as `String` (not `IRPExtensionPoint`); a fresh generalization reads `""` and Rhapsody 10.03 rejects every string write with `-2147221494`, so no populated value is obtainable. P0 row added; exact catalog binding retained.
- [x] ⑥ §6 — created `docs/requirements/com/telelogic/rhapsody/core/irp_generalization.md` with `SWR_ELEM_00063`.
- [x] ⑦ §7 — created `docs/api/com/telelogic/rhapsody/core/irp_generalization.rst` with the verifier-recognized anchor, five `autoproperty` directives, and an entry in the `elements.rst` toctree.
- [x] ⑧ §8 — `verify_sync.py IRPGeneralization --strict-getters` green (1 advisory inherited-member-only note); skill harness 90 passed; full unit 2427 passed; live 4 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_association_role_api_report</code> · IRPAssociationRole · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-29):** wrapper migrated, docs/tests/report landed; all three owned members are user-approved live skips (no authentic fixture), so the class is complete with deviation, not archived.
- [x] ① §1 — 3 owned JavaDoc members inventoried; report Summary declares `- Java package: com.telelogic.rhapsody.core`; getter matrix row seeded for `role_type`.
- [x] ② §2 — canonical wrapper and mirrored unit/integration tests confirmed; no shim needed.
- [x] ③ §3 — report regenerated from authority; validator 0 actionable deviations. `getClassifierRoles` / `getFormalRelations` are COM methods; `roleType` is a read-only COM property.
- [x] ④ §4 — new fake-COM tests written first (property test red), then the three legacy `_get_method_or_property` sites replaced with one `call_com` method binding each and one `get_com_property` binding; focused unit 5 passed with `PYTHONPATH=src python -m pytest tests/unit/models/com/telelogic/rhapsody/core/test_irp_association_role.py --cov=rhapsody_cli.models.com.telelogic.rhapsody.core.irp_association_role --cov-report=term-missing -q -o addopts=` → 15 statements, 4 branches, 0 missing/partial, 100.00%; full unit suite 2430 passed.
- [x] ⑤ §5 — new mirrored integration file created; run `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_association_role.py --rhapsody-hidden-ui -q -o addopts=` → **3 skipped** in 0.07s, 0 passed / 0 failed. All three skips are user-approved (2026-11-29), carry evidence-based reasons, and are recorded in the P0 blocker ledger with issue #202; no unskipped target failure remains. Evidence: no COM/JavaDoc factory creates an `AssociationRole` (`changeTo("AssociationRole")` → `-2147221494` on Class and Object), and explicitly wrapping a real association's COM object faults with `-2147352573` (Member not found) for all three members.
- [x] ⑥ §6 — created `docs/requirements/com/telelogic/rhapsody/core/irp_association_role.md` with `SWR_ELEM_00064`.
- [x] ⑦ §7 — created `docs/api/com/telelogic/rhapsody/core/irp_association_role.rst` with the verifier-recognized anchor, two `autofunction` and one `autoattribute` directives, plus an entry in the `elements.rst` toctree.
- [x] ⑧ §8 — `verify_sync.py IRPAssociationRole --strict-getters` green; skill harness 90 passed; full unit 2430 passed; integration 3 approved skips; ruff/black/mypy clean. No live-green claim.

</details>

<details>
<summary><code>irp_hyper_link_api_report</code> · IRPHyperLink · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-29):** wrapper migrated to COM-shaped properties and method pair, docs/tests/report landed; all four owned members are user-approved live skips (no authentic fixture), so the class is complete with deviation, not archived.
- [x] ① §1 — 5 owned JavaDoc members inventoried (3 deprecated Java members intentionally omitted); report Summary declares `- Java package: com.telelogic.rhapsody.core`; getter matrix rows seeded for `url` and `target`.
- [x] ② §2 — canonical wrapper and mirrored unit/integration tests confirmed; no shim needed.
- [x] ③ §3 — report regenerated from authority; validator 0 actionable deviations. `URL` and `target` are writable COM properties; `getDisplayOption` / `setDisplayOption` are COM methods. The unexposed `setURL` direct call is replaced by the `URL` property setter, and the legacy `_get_method_or_property` sites are gone.
- [x] ④ §4 — new fake-COM tests written first (3 red), then the two accessor pairs and the missing `get_display_option` method implemented with exact catalog bindings; focused unit 6 passed with `PYTHONPATH=src python -m pytest tests/unit/models/com/telelogic/rhapsody/core/test_irp_hyperlink.py --cov=rhapsody_cli.models.com.telelogic.rhapsody.core.irp_hyperlink --cov-report=term-missing -q -o addopts=` → 21 statements, 4 branches, 0 missing/partial, 100.00%; full unit suite 2434 passed.
- [x] ⑤ §5 — new mirrored integration file created; run `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_hyperlink.py --rhapsody-hidden-ui -q -o addopts=` → **4 skipped** in 0.07s, 0 passed / 0 failed. All four skips are user-approved (2026-11-29), carry evidence-based reasons, and are recorded in the P0 blocker ledger with issue #202; no unskipped target failure remains. Evidence: no COM hyperlink factory exists; `setDescriptionAndHyperlinks` rejects the available RTF/collection combinations with `-2147024809`; `setDescriptionHTML` is a JavaDoc "Not implemented" stub.
- [x] ⑥ §6 — created `docs/requirements/com/telelogic/rhapsody/core/irp_hyperlink.md` with `SWR_ELEM_00065`.
- [x] ⑦ §7 — created `docs/api/com/telelogic/rhapsody/core/irp_hyperlink.rst` with the verifier-recognized anchor, two `autoproperty` and two `autofunction` directives, plus an entry in the `elements.rst` toctree.
- [x] ⑧ §8 — `verify_sync.py IRPHyperLink --strict-getters` green; skill harness 90 passed; full unit 2434 passed; integration 4 approved skips; ruff/black/mypy clean. No live-green claim.

</details>

<details>
<summary><code>irp_port_remediation</code> · IRPPort · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-29):** all non-skipped live tests and all gates pass; the two populated-collection getters stay blocked in the P0 table, so the class is complete with deviation, not archived.
- **Baseline:** both failures came from a generic `IRPModelElement` dispatch lacking `isBehavioral` / `providedInterfaces`; `IRPInstance.__init__` now casts to the concrete `IRPPort` interface. Focused integration is 2 passed. The separate mutator/populated-collection limitation remains tracked in the requirement and P0 index.
- [x] ① §1 — member checklist and getter matrix published.
- [x] ② §2
- [x] ③ §3 — five property bindings and both dispatch failures reconciled against JavaDoc/catalog; no IRPPort binding change was needed.
- [x] ④ §4 — fake-COM unit module: 17 passed; `irp_port.py` coverage is 100% statements and branches.
- [x] ⑤ §5 — Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_port.py --rhapsody-hidden-ui -q -o addopts=` → **2 passed** in 28.42s, 0 failed / 0 skipped / 0 xfail. `is_behavioral`, `is_reversed`, and `port_contract` round-trip with real ports. Open member-level blockers: no documented fixture populates `provided_interfaces` / `required_interfaces` — the four interface mutators return `E_FAIL` for Class and Interface arguments on this build; both getter rows stay `MISSING` in the getter matrix and are recorded in the P0 table with issue #202. No skip, xfail, or exception assertion was substituted.
- [x] ⑥ §6 — `irp_port.md` checked; the mutator deviation remains explicit.
- [x] ⑦ §7 — `irp_port.rst` checked for every public member.
- [x] ⑧ §8 — validator has 0 actionable deviations; `verify_sync.py IRPPort --strict-getters`, skill harness (90 passed), focused integration (2 passed), unit/coverage, Ruff, Black, and mypy pass. The P0 getter/mutator blocker remains open.
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/relations-api-sync`, Windows) — `validate_interface.py IRPPort --source authority`: no actionable deviations; `verify_sync.py IRPPort --strict-getters` green (`provided_interfaces` / `required_interfaces` MISSING recorded in the P0 table). Focused unit 17 passed → 42 statements, 8 branches, 0 missing/partial, 100.00%; skill harness 90 passed; full unit suite 2422 passed; live integration 2 passed / 0 failed / 0 skipped. No wrapper, test, report, requirement, or RST changes were needed — this run records evidence and closes §5 with deviation.

</details>

<details>
<summary><code>irp_port_api_report</code> · IRPPort · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived.
- **Note:** `getContract`/`setContract` ↔ `contract` — absent from every catalog: blocker unless Windows typelib regen resolves it.
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPPort --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — add/update integration coverage for owned behavior (mirrored test path); Windows = live run, macOS = collection-only noted
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPPort:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>
