"""System tests for the `codegen` CLI command group (agent-UX Task 8).

`--dry-run` must be COM-free; a real run executes against the scratch
project. Requires Windows + Rhapsody; auto-skipped elsewhere.
"""

import json

import pytest

from tests.system.cli.conftest import _run_cli


@pytest.mark.system
class TestCodegenCLI:
    """`codegen generate` prints a plan under --dry-run and runs for real otherwise."""

    @pytest.fixture(autouse=True)
    def _require_rhapsody(self, _require_rhapsody: None) -> None:
        """Skip these tests if no Rhapsody instance is available."""

    def test_generate_dry_run_prints_plan(self, cli_project: str) -> None:
        """`codegen generate --dry-run` prints the planned call and exits 0."""
        result = _run_cli("--format", "json", "codegen", "generate", "--dry-run")

        assert result.returncode == 0, f"codegen dry-run failed: {result.stderr}"
        payload = json.loads(result.stdout)
        assert payload["planned"] == "generate_entire_project()"

    def test_generate_runs_on_scratch_project(self, cli_project: str) -> None:
        """A real `codegen generate` succeeds on the session project."""
        result = _run_cli("codegen", "generate")

        assert result.returncode == 0, f"codegen generate failed: {result.stderr}"
