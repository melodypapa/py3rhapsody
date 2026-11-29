# CLI Capability & Agent-UX Improvement Plan

- **Date:** 2026-11-28
- **Status:** Stages 0–3 executed (Tasks 1–10c verified 2026-11-29). Task 11a (P2 commands) and Task 11b (exchange extensions) landed 2026-11-29; Task 12 system-test skeletons landed and collect offline (85 system tests). Open: **Task 13** (local `cli_tools.rst`/AGENTS/README docs update) and **Task 14** (Windows-only live system-test evidence).

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task (Ray's standing preference is direct in-session execution, no subagent fan-out). Steps use checkbox (`- [ ]`) syntax for tracking.
- **Scope:** `src/rhapsody_cli/cli/`, `src/rhapsody_cli/commands/`, `src/rhapsody_cli/actions/`, `src/rhapsody_cli/exceptions/`, their unit tests, and CLI-related docs
- **Predecessor (already landed):** `docs/superpowers/plans/2026-11-28-cli-command-reorg.md` and `docs/superpowers/specs/2026-11-27-cli-command-reorg-design.md`. That plan is the baseline; do not re-do its work.
- **Goal:** Turn rhapsody-cli from a CRUD-only wrapper into a scriptable, self-describing tool: add the *read / diagnose / analyse* commands that the Rhapsody API already supports, and add the structured output + error contract that agent CLIs (Claude Code, Gemini CLI, Aider, Codex CLI) and Lark CLI make standard.

**Architecture:** Keep argparse + registry dispatch (`CliEntry.register()/run()`) + `AbstractCommand` → `AbstractAction` flow exactly as it is after the reorg. New commands are new `RootCommandAction` entries in `build_registry()` or new actions under an existing group. All new commands read `args.format` (the global flag) and route output through `OutputFormatter` / `RhapsodyContextAction._print_formatted_output`. No framework migration, no runtime COM name probing.

**Tech Stack:** Python 3.8+ (`Optional[X]`, no `X | Y`), pytest + `unittest.mock` (no real COM in unit tests), ruff / black / mypy gate per `AGENTS.md`.

**Execution environment:** Work on a feature branch cut from current main (e.g. `feat/cli-agent-ux-improvements`). Commit with explicit paths only, never `git add -A`. Commit messages in English, conventional style.

**Ground truth rules (from `AGENTS.md`):**
1. Whether a member **exists** → `docs/java_api/com/telelogic/rhapsody/core/*.html` (Javadoc).
2. Whether it is a **method or property** → `docs/reports/pywin32_authority.json` (`catalog`).
3. Never discover COM members by runtime name lookup. `schema`/`help` must be **offline** introspection of (1)+(2).
4. `call_com` lives on `ComHelper` in `models/core.py` (former `com_utils.py` was removed); COM helpers are reached as `self.call_com(...)` on wrappers.

---

## 1. Evidence: why these commands

### 1.1 Java API capabilities (authoritative, wrapper verified)

| Capability | Javadoc / wrapper anchor | Python wrapper status |
|---|---|---|
| Model check | `IRPApplication.checkModel()` + `getOutputWindowText()` — `irp_application.py:466`, `:2169` | exists (`checkModel()` returns `None`; results only via output window) |
| Code generation / build / clean | `generate()` `:372`, `generate_entire_project()` `:398`, `build()` `:715`, `build_entire_project()` `:726`, `build_with_dependencies()` `:737`, `clean()` `:811`, `generate_with_dependencies()` `:1450` | all exist |
| Search | `IRPApplication.getSearchManager()` `:235` → `IRPSearchManager.createSearchQuery()` `:420`, `search()` `:434`; `IRPSearchQuery.set_search_text()` `:1593`, `set_search_scope_object()` `:1578`, `set_match_case()` `:1513`, `add_filter_element_type()` `:579` | all exist (`irp_codegen.py`) |
| Report generation | `IRPProject.generate_report(model_scope, template_name, doc_type, file_path, show_document, silent_mode)` — `irp_project.py:412` | exists; **6 args**, not 5 |
| Requirements | `IRPProject.get_requirements_by_id(requirement_id, return_first_found_only)` `:831`, `find_elements_with_oslc_link(link_type, purl)` `:580` | both exist |
| Undo / redo | `IRPApplication.can_undo()` `:762`, `can_redo()` `:748`, `undo()` `:2750`, `redo()` `:2233`, `start_undo_transaction()` `:2617`, `end_undo_transaction()` `:1232` | all exist |
| Connection introspection | `get_application_connection_string()` `:595`, `get_application_status()` `:639`, `active_project()` `:72`, `version()` `:174`, `is_hidden_ui()` `:114` | all exist |

**Not available (do not plan around them):** raster (PNG/JPEG) diagram export — `IRPDiagram` only exports EMF, via `getPicturesWithImageMap(first_file_name, diagram_map)` and `getPictureAsDividedMetafiles(first_file_name)`, both writing files to disk and live-verified in `tests/integration/models/com/telelogic/rhapsody/core/test_irp_diagrams.py`; a generic `diff`/compare API (only `compareSequenceDiagram` narrow semantics); a unified validate/check-model result object. EMF-only export is exposed as the P2 `diagram export` command (Task 11).

### 1.2 Agent CLI / Lark CLI patterns worth porting

| Pattern | Source | rhapsody-cli status after reorg |
|---|---|---|
| Non-interactive result output (`--output-format json`, `{"ok": true, ...}`) | Claude Code CLI reference; Gemini CLI README; Lark CLI README | partial: `--format {table,json,csv}` is global, but `status` ignores it and there is no envelope |
| Structured failure: `category` / `message` / `hint` on stderr, exit-code convention | Lark CLI failure envelope; Claude Code exit codes | absent: `CliExecutionError(message, exit_code)` only, all output via `logger.error` |
| `doctor` / `auth check` style live diagnostics | Claude Code, Lark CLI (`auth login/status/check`) | partial: `status` **already probes Rhapsody live** (`connect(attach_only=True)` → version, or `Warning: Rhapsody not running`; `status.py:55-61`) but ignores `--format` and prints prose; `doctor`-style multi-check aggregation is absent |
| Self-describing commands (`help --json`, schema introspection) | Lark CLI `schema`, `help --json` | absent: argparse help is human-only |
| `config init` / `profile` for repeatable connection settings | Lark CLI `config init`, `profile add/list/use` | absent: only `connect` writes a session file |
| `--dry-run` / `-y` for destructive commands | Claude Code `purge --dry-run -y`, Aider | absent |
| Explicit identity (`--as`) instead of guessing | Lark CLI `--as user|app` | absent: `connect.py:50-61` guesses `instance_type` |
| Session resume/checkpoint | Claude Code `--resume`, Gemini CLI checkpoints, Aider `/undo` | partial: `SessionManager` holds connection only; `history undo/redo` can expose Rhapsody's own transactions |

Sources: Claude Code CLI reference <https://code.claude.com/docs/en/cli-reference>; Gemini CLI <https://github.com/google-gemini/gemini-cli>; Aider usage/commands <https://aider.chat/docs/usage/commands.html>; Codex CLI reference <https://developers.openai.com/codex/cli/reference/>; Lark CLI <https://github.com/larksuite/cli> and Feishu platform doc <https://open.feishu.cn/document/mcp_open_tools/feishu-cli-let-ai-actually-do-your-work-in-feishu?lang=zh-CN>.

---

## 2. Current CLI surface (baseline, do not reorg again)

Root entries from `cli/cli.py::build_registry()`: `connect`, `disconnect`, `status`, `version`, `export`, `import`, `class`, `attribute`, `operation`, `package`, `port`, `project`.
Global flags `--format {table,json,csv}` and `-v/--verbose` are **strictly global** (locked decision 2026-11-27; `rhapsody-cli package list --format json` must stay an argparse error). `export`/`import` are already root commands — no alias, no duplicate.

### Priority matrix

| ID | Item | Priority | Rationale |
|---|---|---|---|
| A | `doctor` + `status --format json` | P0 | diagnostics + scriptability, wrappers already exist, low risk |
| B | Structured error envelope + exit codes | P0 | needed by any agent consumer; pure Python, fully unit-testable |
| C | `help` (JSON via global `--format`) + `schema <Interface>.<member>` | P1 (first item of Stage 1) | self-describing offline introspection, no COM needed |
| D | `config init` | P0 | makes connection settings repeatable, replaces guessed defaults |
| E | `model search` | P1 | most-requested read operation; wrappers complete |
| F | `model check` | P1 | natural CI gate; needs live verification of output-window text |
| G | `codegen generate\|build\|clean` | P1 | high-value write command; wrappers complete |
| H | `connect --as attach\|launch` + connection string | P1 | removes heuristic |
| I | `--dry-run` / `--yes` on destructive commands | P1 | safety, matches agent CLI norms |
| J | `report generate`, `requirement get-by-id`, `history undo\|redo` | P2 | useful but narrower / needs semantic confirmation |
| K | Automated system tests + docs + manual live smoke | P0 (final) | `docs/user_guide/cli_tools.rst` has drifted from code; the new commands need subprocess-level E2E coverage in `tests/system/cli/` |
| L | Exchange result payloads (export/import machine-readable summaries) | P0 (Task 2b) | `--format json` currently emits nothing for export/import; agents only see side effects |
| M | Exchange hardening (atomic write, overwrite guard, import transaction, `--no-save`) | P1 (Task 10b) | silent `--file` overwrite, non-atomic YAML write, untransactional partial import, unconditional `save_all` |
| N | Two-phase import + reference-resolution report | P1 (Task 10c) | single-pass importer silently drops type/connection bindings when the YAML declares a reference before the referenced element (`logger.warning` + continue — verified `importer.py`, 12 `resolve_classifier` call sites) |

---

**Gate convention (binding for every "Gate & commit" step below):** run `scripts/ci-local.sh` — the merged CI-equivalent gate (ruff, black --check, **full-tree** `mypy src/ tests/`, unit tests, integration collect-only). Hand-rolled per-task incantations ending in `mypy src/` are forbidden: CI runs full-tree mypy on its 3.8/3.9 jobs, and `mypy src/` is exactly the scoping that let 30 errors through during the reorg (PR #204 CI failure).

## 3. Implementation tasks (TDD, in order)

### Stage 0 — Structured output & error contract

#### Task 1: Machine-readable result envelope

**Files:**
- Modify: `src/rhapsody_cli/exceptions/__init__.py`, `src/rhapsody_cli/exceptions/core.py`
- Modify: `src/rhapsody_cli/cli/cli.py`
- Create: `tests/unit/cli/test_output_envelope.py`

- [x] **Step 1: Write failing tests**

```python
"""The CLI must expose a stable JSON envelope for agent consumers."""

import json
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.cli.cli import main
from rhapsody_cli.exceptions import CliExecutionError


def test_cli_error_carries_category_and_hint() -> None:
    exc = CliExecutionError(
        "Cannot connect to Rhapsody",
        exit_code=3,
        category="connection",
        hint="Check that Rhapsody is running, then run 'rhapsody-cli connect'.",
    )
    assert exc.category == "connection"
    assert exc.hint.startswith("Check that")


def test_cli_error_defaults_keep_existing_behavior() -> None:
    exc = CliExecutionError("boom")
    assert exc.exit_code == 1
    assert exc.category == "execution"
    assert exc.hint == ""


def test_json_error_is_emitted_on_stderr(capsys: pytest.CaptureFixture) -> None:
    entry = MagicMock()
    entry.run.side_effect = CliExecutionError("boom", exit_code=4, category="validation")
    namespace = MagicMock(format="json", verbose=False, entry=entry)
    with patch("sys.argv", ["rhapsody-cli", "--format", "json", "demo"]):
        with patch("rhapsody_cli.cli.cli.build_registry", return_value={"demo": entry}):
            with patch("rhapsody_cli.cli.cli.build_root_parser") as mock_build:
                parser = MagicMock()
                parser.parse_args.return_value = namespace
                mock_build.return_value = parser
                with pytest.raises(SystemExit) as exc_info:
                    main()
    assert exc_info.value.code == 4
    err = capsys.readouterr().err
    payload = json.loads(err)
    assert payload["ok"] is False
    assert payload["error"]["category"] == "validation"
```

(The entry must be wired through a mocked `build_root_parser`: a bare `MagicMock` registry entry adds no subparser, so the real parser would reject the command word with `SystemExit(2)` before `entry.run` is ever reached — the pattern is `test_cli.py::test_main_runs_selected_entry`.)

- [x] **Step 2: Run to verify FAIL**

`pytest tests/unit/cli/test_output_envelope.py -v` — expected FAIL (`CliExecutionError` has no `category`/`hint`).

- [x] **Step 3: Implement**

Extend `CliExecutionError` with `category: str = "execution"` and `hint: str = ""` (keyword-only after `exit_code`; keep `str(exc)` unchanged). In `main()`'s `except CliExecutionError as e` branch, when `namespace.format == "json"`, write one JSON object to **stderr** and exit with `e.exit_code`; otherwise keep the current `logger.error(str(e))` path unchanged. Use `json.dumps(..., default=str)`; never mix log lines into stdout. The generic `except Exception` branch gets the same treatment with `category="internal"`.

    **Exit-code convention (binding for every task; extend only with new values):** `0` success · `1` generic execution failure (unchanged default) · `2` usage/validation error (argparse and `category="validation"`) · `3` diagnostics failed critical checks (`doctor`) · `130` interrupt (Ctrl+C, unchanged).

- [x] **Step 4: Verify & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/exceptions/core.py src/rhapsody_cli/cli/cli.py tests/unit/cli/test_output_envelope.py
git commit -m "feat(cli): structured error envelope for JSON output"
```

#### Task 2: `status` honours `--format` and reports live state

**Files:**
- Modify: `src/rhapsody_cli/actions/session/status.py`, `tests/unit/actions/test_session_action.py` (existing `TestStatusAction` asserts the current table lines)
- Create: `tests/unit/actions/test_status_output.py`

- [x] **Step 1: Failing tests** — `status --format json` returns a JSON object with keys `connected`, `session` (dict or null), `rhapsody` (`running`, `version`, `active_project`, `hidden_ui`); with no session, `{"connected": false, ...}` still parses. Mock `SessionManager.load` and `RhapsodyApplication.connect`; never touch COM.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — first promote the shared renderer: move `_render_output` / `_print_formatted_output` (and the `output_format` default) from `RhapsodyContextAction` to `AbstractAction`, so `RootCommandAction` children (`status`, `doctor`, `version`, `help`) inherit formatted output with no MRO tricks. Then `execute()` builds one `payload` dict and calls `self._print_formatted_output(payload, ["Field", "Value"], rows`). **The live probe already exists** (`status.py:55-61`: `connect(attach_only=True)`, fail-soft via `except RhapsodyConnectionError`) — Task 2 restructures it into payload keys (`rhapsody.running`, `rhapsody.version`), it does not add a probe. Keep the exact human-readable text for `table` mode byte-identical: `test_session_action.py::TestStatusAction` asserts those lines (it already patches `session.status.RhapsodyApplication.connect`), so that file is updated in this task. Success outputs stay **bare payloads** — the `{ok: ...}` envelope is error-only (see decision log); `status` must keep not failing on a stopped server.
- [x] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/actions/session/status.py src/rhapsody_cli/actions/abstract_action.py tests/unit/actions/test_status_output.py tests/unit/actions/test_session_action.py
git commit -m "feat(cli): status supports JSON output and live probes"
```

#### Task 2b: exchange result payloads (export/import machine-readable summaries)

**Pre-existing ground truth (verified):** `RhapsodyExporter.export()` supports **14 metaclasses** and silently drops unsupported ones (`exporter.py:64-68` — warning log only, no YAML trace); `RhapsodyImporter.import_template()` returns `None`, and mid-import failures are `logger.warning` + continue (`importer.py:233-351`) — an agent sees no summary and no loss report. Neither command prints anything to stdout today.

**Files:**
- Modify: `src/rhapsody_cli/exchange/exporter.py`, `src/rhapsody_cli/exchange/importer.py`, `src/rhapsody_cli/actions/transfer/export.py`, `src/rhapsody_cli/actions/transfer/importer.py`, `src/rhapsody_cli/actions/project/export.py`, `src/rhapsody_cli/actions/project/importer.py`
- Modify: `tests/unit/exchange/test_exporter.py`, `tests/unit/exchange/test_importer.py`
- Create: `tests/unit/actions/test_exchange_payload.py`

- [x] **Step 1: Failing tests** — `export()` keeps returning the YAML dict **unchanged in shape** (file schema stays version 1 — stats live in command output, never in the file) but the exporter also exposes stats: `element_count` and `skipped: [{name, meta_class}]` for every dispatch miss; `import_template()` returns `{"created": int, "found": int, "skipped": int, "warnings": [str]}` — each `find_or_create_*` records which happened (created vs found-by-name; the merge is already idempotent). CLI payloads: export → `{file, scope_path, elements, skipped}`; import → `{file, target_path, created, found, warnings, saved}`. Table mode renders the same data as summary rows; `--format json` emits the bare payload (decision log).
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — the 14 `find_or_create_*` methods each record created-vs-found (mechanical one-liners); `_process_element` collects per-element warnings instead of only logging them; both transfer and project actions render the payload through the shared renderer (Task 2's `AbstractAction` promotion is a prerequisite — execute Task 2 first).
- [x] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/exchange/ src/rhapsody_cli/actions/transfer/ src/rhapsody_cli/actions/project/ tests/unit/exchange/ tests/unit/actions/test_exchange_payload.py
git commit -m "feat(cli): machine-readable exchange result payloads and fidelity reports"
```

#### Task 3: `doctor` command

**Files:**
- Create: `src/rhapsody_cli/actions/session/doctor.py`
- Modify: `src/rhapsody_cli/actions/session/__init__.py`, `src/rhapsody_cli/cli/cli.py`
- Create: `tests/unit/actions/test_doctor.py`

- [x] **Step 1: Failing tests** — checks dict has keys `python`, `session_file`, `session_valid`, `rhapsody_running`, `version`, `active_project`, `license_hint`; each check is `{ok: bool, detail: str}`; exit code 0 when all critical checks pass, 3 otherwise; deterministic under mocked `SessionManager` / `RhapsodyApplication`.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — `DoctorAction(RootCommandAction)`, `command_id="doctor"`, registered in `build_registry()`. Reuse `get_application_status()` / `active_project()` / `version()` / `is_hidden_ui()` wrappers; report a `license_hint` derived from connection failure text (do not guess a licence-specific HRESULT). No COM calls on non-Windows are attempted in unit tests because everything is injected.
- [x] **Step 4: Gate & commit**

```bash
git add src/rhapsody_cli/actions/session/doctor.py src/rhapsody_cli/actions/session/__init__.py src/rhapsody_cli/cli/cli.py tests/unit/actions/test_doctor.py
git commit -m "feat(cli): add doctor command for environment diagnostics"
```

### Stage 1 — Self-describing interface

#### Task 4: `help` (JSON via the global `--format`) and `schema <Interface>.<member>`

**Files:**
- Decide first (Step 0): package the authority catalog — move/copy `docs/reports/pywin32_authority.json` to `src/rhapsody_cli/data/pywin32_authority.json`, declare it in `pyproject.toml` `package-data`, loader reads it via `importlib.resources` (risk #5 is resolved HERE, not after the task ships; `docs/reports/` keeps the authoring copy and a sync note points at the packaged one)
- Create: `src/rhapsody_cli/cli/schema.py`, `src/rhapsody_cli/data/pywin32_authority.json`, `tests/unit/cli/test_schema.py`, `src/rhapsody_cli/actions/session/help.py`
- Modify: `src/rhapsody_cli/cli/cli.py`, `pyproject.toml`, `docs/reports/` sync note

- [x] **Step 0: Catalog packaging** — make the decision above real (move + `package-data` + loader swap) with its own failing test (`lookup` works with `docs/` absent, simulating an installed wheel). Gate & commit before any command work.
- [x] **Step 0b: schema scope** — the loader exposes not only `catalog` but `documented_unavailable` (JavaDoc members the registered pywin32 interface does not expose — the runtime stubs raise `NotImplementedError`) and `documented_aliases`. `lookup_member` reports `kind: "unavailable"` for the former so agents never discover a stub by calling it.
- [x] **Step 0c: `help` reads the global flag** — the command is `help`; JSON output is selected by `rhapsody-cli --format json help`. No per-subcommand `--json` flag (locked global-flag decision, 2026-11-27).

- [x] **Step 1: Failing tests** — `build_command_catalog(registry)` returns sorted `{name, help, arguments}` entries from the real root parser; `lookup_member("IRPApplication", "checkModel")` returns `{"interface": ..., "member": ..., "kind": "method", "source": "pywin32_authority.json"}`; `lookup_member("IRPClass", "setIsAbstract")` (a documented-unavailable stub) returns `kind: "unavailable"`; unknown interface/member raises `CliExecutionError(category="validation", exit_code=2)`; works with no pywin32 / no COM installed and with `docs/` deleted (packaged catalog).
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — pure-offline functions reading the **packaged** catalog (`src/rhapsody_cli/data/pywin32_authority.json`) via `importlib.resources` — never a project-root-relative path, which breaks in installed wheels (no runtime COM probing, per `AGENTS.md`). `help` prints the command catalog, JSON selected by the global `--format json`; `schema` is a root command printing `OutputFormatter.json_format(...)`. Parse `<Interface>.<member>` strictly; document that existence is from Javadoc, method/property kind from the authority JSON, and that `kind: "unavailable"` rows are runtime stubs.
- [x] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/cli/schema.py src/rhapsody_cli/data/ src/rhapsody_cli/cli/cli.py src/rhapsody_cli/actions/session/help.py pyproject.toml tests/unit/cli/test_schema.py
git commit -m "feat(cli): add offline help and schema introspection over the packaged authority catalog"
```

#### Task 5: `config init` — consolidate the EXISTING config resolution into `config.py`

**Pre-existing ground truth (verified):** `connect.py::_get_timeout` (`connect.py:78-121`) already resolves timeout as **CLI flag > `~/.rhapsody-cli/config.json` (via `SessionManager.SESSION_DIR`) > `RHAPSODY_CLI_TIMEOUT` env var > default 5** — the same path and priority this plan proposed. Only `timeout_minutes` is consumed from `config.json` today. There is **no `prog_id` plumbing**: the facade is `RhapsodyApplication.connect(attach_only, show_gui)` and `_PROG_ID` is a module constant (`application.py:23`).

**Files:**
- Create: `src/rhapsody_cli/config.py`, `tests/unit/test_config.py`
- Modify: `src/rhapsody_cli/cli/cli.py`, `src/rhapsody_cli/actions/session/connect.py` (`_get_timeout` delegates to the shared loader; behaviour-identical)

- [x] **Step 1: Failing tests** — `load_config()` returns keys from `SessionManager.SESSION_DIR / "config.json"`, ignores unknown keys, and **preserves the documented priority chain** (flag > file > `RHAPSODY_CLI_TIMEOUT` env > default) as a pure, injectable function; `init_config(...)` writes valid JSON, refuses to overwrite without `--force`, rejects `default_format` outside `{table,json,csv}`. Keys: `attach_only`, `timeout_minutes`, `hidden_ui`, `default_format` — **no `prog_id`** (no facade plumbing; revisit only with an explicit `RhapsodyApplication.connect(prog_id=...)` change). Use `tmp_path`/monkeypatched `SESSION_DIR`; no COM.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — extract the resolution chain from `_get_timeout` into `config.py` verbatim (all four tiers, warnings included), then generalize to all keys; `connect` keeps its CLI flags and calls the loader; `config init` is a root action writing the same file the chain already reads. Keep the session file format untouched and `RHAPSODY_CLI_TIMEOUT` working (it is load-bearing today).
- [x] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/config.py src/rhapsody_cli/cli/cli.py src/rhapsody_cli/actions/session/connect.py tests/unit/test_config.py
git commit -m "feat(cli): consolidate config resolution and persist connection defaults with config init"
```

### Stage 2 — New read/write commands (wrappers already exist)

> Pattern for Tasks 6–8: one new action module + `__init__` re-export + group `get_actions()` / root `build_registry()` entry + fake-based tests. All use `session` gating via `SessionAwareAction` and `args.format` for output. **Every Step 1 must produce concrete, runnable failing-test code** (full arrange/act/assert, exact mock member names, following Task 1's granularity) — prose-only test descriptions are not acceptable; the executor writes the code before the implementation exists.
>
> Verified wrapper anchors for Task 6 (mock these exact names): `get_search_manager()` (`irp_application.py:235`), `create_search_query()` (`irp_codegen.py:420`), `search(p_search_query)` → `IRPCollection` (`irp_codegen.py:434`), `set_search_text` (`:1593`), `set_search_scope_object` (`:1578`), `add_filter_element_type` (`:579`), `set_match_case` (`:1513`).

#### Task 6: `model search <text> [--scope <element>] [--type <metaClass>]`

**Files:** Create `src/rhapsody_cli/actions/model/{__init__,search}.py`, `tests/unit/actions/test_model_search.py`; modify `src/rhapsody_cli/commands/` (new `ModelCommand`) and `src/rhapsody_cli/cli/cli.py`.

- [x] **Step 1: Failing tests** — mock `app.get_search_manager()`, `create_search_query()`, `set_search_text()`, `search()` → `IRPCollection` fake; assert query configured before search, results rendered as `{name, meta_class, guid}` rows, `json` output parses, empty collection gives `[]`.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — `query.set_search_text(text)`; optional `set_search_scope_object()` / `add_filter_element_type()`; `results = manager.search(query)`; iterate `IRPCollection` (1-based) using existing wrapper. No `search_and_show_results()` (would open a GUI dialog).
- [x] **Step 4: Gate & commit**

```bash
git add src/rhapsody_cli/actions/model/ src/rhapsody_cli/commands/ src/rhapsody_cli/cli/cli.py tests/unit/actions/test_model_search.py
git commit -m "feat(cli): add model search command"
```

#### Task 7: `model check [--wait]`

**Files:** `src/rhapsody_cli/actions/model/check.py`, `tests/unit/actions/test_model_check.py`, group + registry updates.

- [x] **Step 1: Failing tests** — `app.check_model()` called once; `get_output_window_text()` parsed into `{errors: [...], warnings: [...], raw: str}`; exit code 1 when errors found, 0 otherwise; `--format json` payload stable.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — snapshot is solved: `clear_output_window(title)` exists (`irp_application.py:822`, unit-tested in `test_irp_application.py::test_clear_output_window`), so the sequence is clear → `check_model()` → `get_output_window_text()`. Parse lines with a conservative pattern (e.g. `error:`/`warning:`); keep `raw` for unrecognised output. **Live gate required** (Tasks 12–13): `model check`'s automated system test asserts exit-code behaviour on a real project, and Task 13's manual smoke validates the parsed line shapes against real check output — the parse reliability of live output is still the open risk, not the snapshot mechanics.
- [x] **Step 4: Gate & commit**

```bash
git add src/rhapsody_cli/actions/model/check.py src/rhapsody_cli/actions/model/__init__.py src/rhapsody_cli/commands/ src/rhapsody_cli/cli/cli.py tests/unit/actions/test_model_check.py
git commit -m "feat(cli): add model check command backed by checkModel"
```

#### Task 8: `codegen generate|build|clean [--scope element|project]`

**Files:** `src/rhapsody_cli/actions/codegen/{__init__,generate,build,clean}.py`, `tests/unit/actions/test_codegen.py`, `src/rhapsody_cli/commands/codegen_command.py`, `src/rhapsody_cli/cli/cli.py`.

- [x] **Step 1: Failing tests** — each subcommand calls the exact wrapper (`generate` / `generate_entire_project`, `build` / `build_entire_project`, `clean`); `--scope element` uses `generate_elements` for generate only and raises `CliExecutionError` for build/clean if no element-level equivalent exists; `--dry-run` prints the planned call without invoking it.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — thin dispatch only; no new COM logic. Add `--dry-run` here and in Task 10 as the first destructive commands to adopt it.
- [x] **Step 4: Gate & commit**

```bash
git add src/rhapsody_cli/actions/codegen/ src/rhapsody_cli/commands/codegen_command.py src/rhapsody_cli/cli/cli.py tests/unit/actions/test_codegen.py
git commit -m "feat(cli): add codegen generate/build/clean commands"
```

### Stage 3 — Safety and connection clarity

#### Task 9: `connect --as attach|launch` using the connection string

**Files:** Modify `src/rhapsody_cli/actions/session/connect.py`, `tests/unit/actions/test_session_action.py` (the real home of the connect tests — `test_connect.py` does not exist; every existing test constructs `Namespace(timeout=…, attach_only=…, no_gui=…)` and must gain the new attribute or it will `AttributeError`).

- [x] **Step 1: Failing tests** — `--as attach` never calls `Dispatch`; `--as launch` never calls `GetActiveObject`; omitting `--as` keeps the current behaviour (attach-first fallback); `--as` composes with `--no-gui`; **`--as attach` and `--attach-only` are accepted together as synonyms (same target state), and `--as` defaults to `None` so every existing `Namespace` keeps working via `getattr(args, "as", None)`**; `get_application_connection_string()` is recorded in the session payload when available.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — add `--as {attach,launch}` (dest `connect_as`, mutually exclusive within itself; `--attach-only` remains accepted and maps to the same resolved intent — document the alias in `--help`); replace the heuristic comment at `connect.py:50-61` with explicit selection. Keep the fallback when `--as` is omitted to avoid a breaking change.
- [x] **Step 4: Gate & commit**

```bash
git add src/rhapsody_cli/actions/session/connect.py tests/unit/actions/test_session_action.py
git commit -m "feat(cli): explicit connect --as attach|launch"
```

#### Task 10: `--dry-run` / `--yes` on destructive commands

**Files:** Modify `src/rhapsody_cli/actions/{classifier,package,attribute,operation,port}/delete.py`, `create.py`, `update.py`, `src/rhapsody_cli/actions/transfer/importer.py`, `src/rhapsody_cli/actions/project/importer.py` (imports YAML into the active project then `save_all()` — destructive), and `src/rhapsody_cli/actions/project/close.py`; add `tests/unit/actions/test_dry_run.py`. (The `project` group has no `delete` action — `close` and `import` are its destructive candidates.) `package create` keeps its `--input`/positional contract intact — `tests/system/cli/test_package_cli.py` drives `--input` via subprocess — and its dry-run plan prints the resolved input source.

- [x] **Step 1: Failing tests** — with `--dry-run`, no COM mutation call occurs and the plan is printed; with `--yes`, no confirmation prompt; without both on a destructive command: **interactive TTY** (`sys.stdin.isatty()`) raises the confirmation prompt through the single shared helper (never `input()` deep in an action); **non-interactive** (piped/agent) refuses immediately with `CliExecutionError(category="validation", exit_code=2)` and hint `re-run with --yes` — an agent must never be left hanging on a prompt.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — one shared helper in `src/rhapsody_cli/actions/support.py`, e.g. `confirm_or_dry_run(args, description) -> bool`; register flags on each destructive subparser. `delete` and `import` first; `create`/`update` only if the confirmation is meaningful.
- [x] **Step 4: Gate & commit**

```bash
git add src/rhapsody_cli/actions/ tests/unit/actions/test_dry_run.py
git commit -m "feat(cli): dry-run and confirmation for destructive commands"
```

#### Task 10b: exchange hardening (atomic write, overwrite guard, import transaction, `--no-save`)

**Dependency:** execute after Task 10 — reuses its `confirm_or_dry_run` helper, and after Task 2b — the payload reports `saved` and `skipped`.

**Files:**
- Modify: `src/rhapsody_cli/exchange/yaml_utils.py`, `src/rhapsody_cli/actions/transfer/export.py`, `src/rhapsody_cli/actions/transfer/importer.py`, `src/rhapsody_cli/actions/project/export.py`, `src/rhapsody_cli/actions/project/importer.py`
- Modify: `tests/unit/exchange/test_yaml_utils.py`, `tests/unit/actions/test_transfer.py`

- [x] **Step 1: Failing tests** — (a) **atomic write**: a write failure mid-serialization leaves the previous file intact (`yaml_utils.write` writes to a sibling temp file then `os.replace`); (b) **overwrite guard**: `export --file existing.yaml` refuses with `CliExecutionError(category="validation")` and hint `use --force` unless `--force` is passed; (c) **import transaction**: `import_template` runs inside `start_undo_transaction()`/`end_undo_transaction()` (wrappers exist, `irp_application.py:2617/:1232`), with `end_undo_transaction` in a `finally` so a mid-import failure still closes the transaction; (d) **`--no-save`**: the import actions' unconditional `app.save_all()` is skipped and the payload reports `saved: false` (default stays save, compatibility preserved); (e) `--dry-run` on import validates the YAML against the packaged schema and prints created-vs-found counts **without touching COM** (reuses Task 10's helper; Task 10c upgrades this into a full reference-resolution report).
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — per (a)–(e). The undo-transaction semantics must be confirmed live (Task 14): if Rhapsody's transaction API proves unsuitable for programmatic wrapping, the documented fallback is fail-loud — on any `import_template` exception the command raises (in-memory partial state is never auto-saved today because `save_all` is skipped on failure; the risk is a later unrelated save persisting it, which the transaction prevents).
- [x] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/exchange/yaml_utils.py src/rhapsody_cli/actions/transfer/ src/rhapsody_cli/actions/project/ tests/unit/exchange/test_yaml_utils.py tests/unit/actions/test_transfer.py
git commit -m "feat(cli): atomic YAML writes, overwrite guards and transactional import"
```

#### Task 10c: two-phase import + reference-resolution report

**Pre-existing ground truth (verified):** the importer is **single-pass in YAML file order** (`_process_element`: create → apply extras immediately, no second pass). **12 extras call sites** resolve references by name across the whole project via `resolve_classifier` (`exchange/core.py:196-200` → `_find_element_by_name(self.project, name)`): Operation `return_type`; Argument/Attribute `data_type`; Object `classifier`; Dependency `depends_on`; Generalization `base_class`; Relation `from_name`/`to_name`; Port `contract`/provided/required interfaces; EventReception `base_event_name`. An unresolved name is `logger.warning` + continue — the import **"succeeds" while silently losing the binding**. Three aggravators: the 14-metaclass export dispatch may have dropped the referenced type entirely; subtree exports omit types living in other packages; and same-file forward references (Type declared after its user) fail on ordering alone. `_export_container` child order does not guarantee types-first.

**Dependency:** execute after Task 2b (payload) and Task 10b (dry-run skeleton, transaction) — Task 10c upgrades 10b's dry-run into a full resolution report.

**Files:**
- Modify: `src/rhapsody_cli/exchange/importer.py`, `src/rhapsody_cli/exchange/exporter.py`, `src/rhapsody_cli/actions/transfer/importer.py`, `src/rhapsody_cli/actions/project/importer.py`
- Modify: `tests/unit/exchange/test_importer.py`, `tests/unit/exchange/test_exporter.py`, `tests/unit/actions/test_transfer.py`

- [x] **Step 1: Failing tests** — (a) **shuffled-order YAML**: `Type MyType` declared AFTER the Operation referencing it → after import, the operation's return type **is bound** (today it is silently lost); (b) same for Relation endpoints declared before the target class; (c) a name that exists nowhere → import completes, payload carries `unresolved: [{element, field, name}]`, exit 0; with `--strict` → `CliExecutionError` listing ALL unresolved references (not just the first); (d) Task 10b's dry-run now reports would-create/would-find **plus the full resolution report** (`unresolved` included) without mutating the model; (e) exporter ordering mitigation: `_export_container` emits Type children before Attribute/Operation children (verified by asserting the exported YAML child order).
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — split `_process_element` into `_create_element` (phase 1: dispatch `find_or_create_*`, no extras) and `_wire_element` (phase 2: the 12 `_apply_*_extras` calls); `import_template` walks the whole tree in phase 1, then phase 2; phase 2 returns unresolved entries instead of warning-and-continue; `unresolved` joins the Task 2b payload; `--strict` flag on both import commands (root + `project import`); exporter Type-children-first ordering. Cross-package references keep working unchanged — `resolve_classifier` already searches the whole project, and after phase 1 everything the file declares exists.
- [x] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/exchange/importer.py src/rhapsody_cli/exchange/exporter.py src/rhapsody_cli/actions/transfer/importer.py src/rhapsody_cli/actions/project/importer.py tests/unit/exchange/ tests/unit/actions/test_transfer.py
git commit -m "fix(exchange): two-phase import preserves forward type references; resolution report"
```

### Stage 4 — P2 commands (only after the P0 and P1 stages are green)

#### Task 11a: `report generate`, `requirement get-by-id`, `history undo|redo`, `diagram export`

**Files:** `src/rhapsody_cli/actions/report/`, `src/rhapsody_cli/actions/requirement/`, `src/rhapsody_cli/actions/history/`, `src/rhapsody_cli/actions/diagram/`, their tests, command groups + registry.

- [x] **Step 1: Failing tests per command** — `report generate` passes all **6** args of `generate_report()` in order (`show_document=0`, `silent_mode=1` by default for CI); `requirement get-by-id` passes `return_first_found_only=0` for list and `1` for `--first`; `history undo|redo` checks `can_undo()`/`can_redo()` before calling and reports a clear error when unavailable; `diagram export --file out.emf [--path pkg]` uses `getPicturesWithImageMap` / `getPictureAsDividedMetafiles` (EMF-only — live-verified file-writing members; no raster export exists, see evidence §1.1).
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — thin actions over existing wrappers. Confirm transaction semantics of Rhapsody undo before exposing `start_undo_transaction`/`end_undo_transaction`; if unclear, ship `undo`/`redo` only. `report generate` and `diagram export` reuse the Task 10 `confirm_or_dry_run` helper for their file-writing side effects.
- [x] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/actions/report/ src/rhapsody_cli/actions/requirement/ src/rhapsody_cli/actions/history/ src/rhapsody_cli/actions/diagram/ src/rhapsody_cli/commands/ src/rhapsody_cli/cli/cli.py tests/unit/actions/
git commit -m "feat(cli): add report, requirement, history and diagram commands"
```

#### Task 11b: exchange coverage extensions (P2)

**Dependency:** after Task 11a (shares registry/command-group changes) and Task 10c (two-phase import).

**Files:**
- Modify: `src/rhapsody_cli/exchange/exporter.py`, `src/rhapsody_cli/exchange/importer.py`, `src/rhapsody_cli/exchange/schema.py`, `src/rhapsody_cli/actions/transfer/{export,importer}.py`, `docs/user_guide/cli_tools.rst`
- Modify: `tests/unit/exchange/test_exporter.py`, `tests/unit/exchange/test_importer.py`, `tests/unit/actions/test_transfer.py`

- [x] **Step 1: Failing tests** — (a) **metaclass coverage**: actor, use case, statechart, requirement and constraint round-trip through export→import (Statechart is the highest-value addition); (b) **`--file -`**: export writes YAML to stdout with no log lines mixed in, import reads YAML from stdin; (c) **version policy**: bumping `SCHEMA_VERSION` makes an older file/CLI combination fail with the existing version-mismatch error, not a silent partial import; (d) **scope documentation**: `project export|import` (whole active project) vs root `export|import` (subtree) is either documented or unified behind `--scope project`.
- [x] **Step 2: Run to verify FAIL.**
- [x] **Step 3: Implement** — one `_export_*` + one `find_or_create_*` per new metaclass; `-` handling in the transfer actions; bump `SCHEMA_VERSION`; document the two scopes (no alias). Deviations: `SCHEMA_VERSION` bumped to 2 with `MIN_SCHEMA_VERSION = 1` so existing v1 files stay importable; also closed the Task 10b/10c gap for `project import` (`--dry-run`/`--no-save`/`--strict` + undo transaction) and the `project export` overwrite guard.
- [x] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add src/rhapsody_cli/exchange/ src/rhapsody_cli/actions/transfer/ tests/unit/exchange/ tests/unit/actions/test_transfer.py docs/user_guide/cli_tools.rst
git commit -m "feat(exchange): extend metaclass coverage, stdin/stdout pipes and scope docs"
```

### Stage 5 — Verification and documentation

#### Task 12: Automated system tests for the new commands (`tests/system/cli/`)

**Files:**
- Create: `tests/system/cli/test_doctor_cli.py`, `test_status_cli.py`, `test_schema_cli.py`, `test_model_cli.py`, `test_codegen_cli.py`, `test_transfer_cli.py`, `test_registry_cli.py`
- Modify: `tests/system/cli/conftest.py` (only if a shared helper is genuinely missing — the existing `_run_cli` / `_unique_name` / session-scoped live project suffice for most cases)

- [x] **Step 1: Follow the established pattern** — these are **subprocess** tests via `_run_cli(...)` (like every existing `tests/system/cli/test_*_cli.py`), asserting on `returncode`, `json.loads(stdout)`, and stderr when relevant. They invoke the real CLI binary, so they are contract-agnostic to internals; they need Windows + Rhapsody and are auto-skipped elsewhere (`@pytest.mark.system`). Run with the hidden-UI option per `AGENTS.md` when driving codegen.
- [x] **Step 2: Write the failing system tests** (collect-only must pass on macOS; execution is Windows-only):

    | File | Asserts |
    |---|---|
    | `test_doctor_cli.py` | exit 0 with a live instance; `--format json` stdout parses; `rhapsody.running is True`; `active_project` non-null |
    | `test_status_cli.py` | `--format json` stdout parses with `connected: true`, non-empty `rhapsody.version`; table mode unchanged (assert a known human-readable line) |
    | `test_schema_cli.py` | `schema IRPApplication.checkModel` exits 0 with `kind: method`; unknown member exits 2; runs **offline** (no COM — also exercises the packaged catalog) |
    | `test_model_cli.py` | `model search <fixture name>` returns the element created via the session project; `model check` exits 0 on the clean test project (the seeded-error case needs a live model defect and moves to the Task 14 Windows pass) |
    | `test_codegen_cli.py` | `codegen generate --dry-run` prints the plan and exits 0 **without** invoking COM (no generated artifacts); a real `codegen generate` on the scratch project exits 0. Step 2 surfaced that `--dry-run` was never registered on `generate`/`build`/`clean`; the flag is now declared and unit-covered. |
    | `test_transfer_cli.py` | the strongest E2E available: `export` a package to YAML → `import` it back under a new name → assert the imported element exists via the session project API; also assert the Task 2b payloads (`elements`/`skipped` on export, `created`/`found`/`saved` on import), the Task 10b behaviour (`--force` overwrite guard, `--no-save` reports `saved: false`, dry-run validates without COM), and the Task 10c guarantee: a shuffled-order YAML (Type declared after its referencing Operation) imports with the type binding intact and `unresolved` empty |
    | `test_registry_cli.py` | sanity pass: all pre-existing groups still respond via subprocess after the registry growth (`class --help`-style invocations exit 0) |

- [x] **Step 3: Gate & commit** — locally only `--collect-only` runs; full execution is the Windows live pass (Task 14 records the run). `.venv-ci/bin/python` exists only after `scripts/ci-local.sh --setup-only`; run that first on a fresh checkout.

```bash
.venv-ci/bin/python -m pytest tests/system --collect-only -q   # offline contract: imports + markers resolve
scripts/ci-local.sh
git add tests/system/cli/
git commit -m "test(system): subprocess E2E for doctor/status/schema/model/codegen/transfer"
```

#### Task 13: CLI guide docs update (local, no Rhapsody)

**Files:** Modify `docs/user_guide/cli_tools.rst`, `AGENTS.md`, `README.md`.

- [x] **Step 1: Fix drift** — `docs/user_guide/cli_tools.rst` still documents the pre-reorg surface (`--format` placement, `status` behaviour, timeout defaults). Regenerate the command list from `build_registry()`; document the JSON envelope, exit codes, `help`/`schema`, `doctor`, `config init`, `--dry-run`, `--as`, the global-flag rule, the root-vs-project exchange scopes, and that `tests/system/cli/` covers every command end-to-end. Done 2026-11-29: the guide was rewritten from live `--help` output, and the stale command lists/global-flag advice in `README.md` and `AGENTS.md` were corrected.
- [x] **Step 2: Final gate & commit**

```bash
scripts/ci-local.sh
git add docs/user_guide/cli_tools.rst AGENTS.md README.md
git commit -m "docs: update CLI guide for agent-friendly commands and output contract"
```

---

#### Task 14: Windows live system-test evidence (licensed Rhapsody)

**Dependency:** after Task 13 (docs land first so the evidence links stable sections). Cannot run on macOS/Linux.

**Files:** Modify `tests/system/cli/` (only if a live failure exposes a test-contract bug), add captured output under `docs/reports/`.

- [ ] **Step 1: Automated live run** — `pytest tests/system/cli -v --rhapsody-hidden-ui` on Windows with a licensed instance; capture stdout/stderr per test into `docs/reports/` (the automated evidence; replaces the old hand-run smoke).
- [ ] **Step 2: Seeded `model check` error** — seed a real model defect (e.g. duplicate name) and assert `model check` exits 1 with a populated `errors` list; keep the clean-project case passing. Skeleton landed 2026-11-29 in `test_model_cli.py::test_check_seeded_error_exits_one` (skipped; duplicate-name seed waits for live confirmation).
- [ ] **Step 3: Manual observations only** — the two things automation cannot judge: (a) no modal dialogs block any invocation (watch the full Task 12 run with hidden UI per `IRPApplication.setHiddenUI`); (b) the `doctor` `license_hint` text matches real connection-failure wording. Anything else discovered goes into a follow-up task, not this one.
- [ ] **Step 4: Gate & commit**

```bash
scripts/ci-local.sh
git add tests/system/cli/ docs/reports/
git commit -m "test(system): record Windows live evidence for the agent-UX CLI"
```

If no Windows host is available, leave this task open as an explicit blocker in the PR.

---

## 4. Decision log

- **No raw `api` command.** Lark CLI's raw-call escape hatch would require runtime COM name probing; `AGENTS.md` forbids it. Full coverage must come from offline code generation against `pywin32_authority.json` + Javadoc.
- **Do not reopen `--format` placement.** The 2026-11-27 design locked it as strictly global; post-group `--format json` stays an argparse error (exit 2). All new commands read `args.format`.
- **Do not add aliases for `export`/`import`.** The reorg moved them cleanly to root; no `package export` alias.
- **No message filter / EnsureDispatch / early binding.** Out of scope; the previous COM-binding plan was discarded. `ComHelper` stays the single COM boundary.
- **No orchestration framework, no REPL.** Commands stay one-shot and scriptable; session resume means a connection session, not a conversational one.
- **`doctor`/`status` must not fail on a stopped Rhapsody** — they report `running: false` and exit 0/3 per checks, rather than throwing `RhapsodyConnectionError`.
- **Error envelope stays backward compatible** — `str(CliExecutionError)` and default `exit_code=1` unchanged; JSON envelope is additive, selected by `--format json`.
- **Success outputs stay bare payloads.** The `{ok: ...}` envelope wraps errors only; success output is the command's normal payload (Claude Code style). Decided 2026-11-28 review.
- **`help` takes no per-subcommand `--json`.** JSON comes from the global `--format json` flag — the 2026-11-27 locked global-flag decision applies to every new command.
- **The authority catalog ships as package data** (`src/rhapsody_cli/data/`, Task 4 Step 0) so `schema` works from an installed wheel; `docs/reports/` remains the authoring copy.
- **Confirmation prompts are interactive-only.** Non-interactive destructive commands refuse with a `--yes` hint instead of blocking on a prompt an agent cannot answer.
- **Diagram EMF export exists and is exposed** (`diagram export`, P2) — the earlier "no diagram image export" claim was wrong; only raster export is absent.
- **Every new command ships with an automated system test** in `tests/system/cli/` (subprocess pattern) — manual live passes are reserved for what automation cannot judge (modal dialogs, licence-hint wording). The export→import roundtrip is the canonical end-to-end proof.
- **`status`'s live probe pre-exists** (`status.py:55-61`, fail-soft) — Task 2 restructures it into payload keys; it does not add a probe.
- **Config consolidation preserves the existing chain** — CLI flag > `~/.rhapsody-cli/config.json` > `RHAPSODY_CLI_TIMEOUT` > default (already implemented for `timeout_minutes` in `connect._get_timeout`); generalized verbatim to all keys. `prog_id` is dropped from config (no facade plumbing; `_PROG_ID` is a module constant).
- **Exchange stats live in command output, never in the YAML file** — the file schema stays `{version, project, rhapsody-model}` at version 1; fidelity/summary data is command payload only (decided 2026-11-28 exchange review).
- **Exchange hardening defaults**: atomic YAML write always; `--file` overwrite requires `--force`; import default saves (`--no-save` to opt out) and runs inside an undo transaction pending live verification (Task 14), with fail-loud as the documented fallback.
- **Adding exchange metaclasses bumps `SCHEMA_VERSION`** — additive types are a version change by definition (old CLIs must refuse newer files with the existing clear version-mismatch error rather than silently skip).
- **Import is two-phase; unresolved references are reported, never silent.** Phase 1 creates structure, phase 2 wires references; unresolved names land in the payload's `unresolved` list (import completes) or fail under `--strict`. Export additionally emits Type children before Attribute/Operation children. Decided 2026-11-28 exchange review (Ray flagged the forward-reference failure mode).

## 5. Risks / open questions

1. `checkModel()` returns `void`; the parse of `getOutputWindowText()` must be validated live before claiming CI-gate reliability. (The snapshot mechanics are solved: `clear_output_window` exists at `irp_application.py:822`.)
2. `generate_report()` takes 6 args in the Python wrapper but the Javadoc summary earlier suggested 5 — use the wrapper signature; confirm argument order once live.
3. Rhapsody undo/redo transaction semantics need confirmation before exposing `start_undo_transaction` / `end_undo_transaction`.
4. Windows integration tests must run in an interactive desktop session; modal dialogs need `setHiddenUI(True)` before other API calls (see `IRPApplication` Javadoc / IBM support note).
5. ~~Catalog packaging~~ — resolved: Task 4 Step 0 ships the catalog as package data (`src/rhapsody_cli/data/`) with a failing test that deletes `docs/` to simulate an installed wheel.
