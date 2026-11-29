"""System tests for the `model` CLI command group (agent-UX Tasks 6-7).

The CLI is invoked as a subprocess against a live Rhapsody instance.
Requires Windows + Rhapsody; auto-skipped elsewhere.
"""

import json

import pytest

from rhapsody_cli import RhapsodyApplication
from tests.system.cli.conftest import _run_cli, _unique_name


@pytest.mark.system
class TestModelCLI:
    """`model search` and `model check` report the live model state."""

    @pytest.fixture(autouse=True)
    def _require_rhapsody(self, _require_rhapsody: None) -> None:
        """Skip these tests if no Rhapsody instance is available."""

    @staticmethod
    def _create_package(name: str) -> str:
        """Create a package at project root via CLI and return its path."""
        result = _run_cli("package", "create", "--input", json.dumps({"name": name}))
        assert result.returncode == 0, f"Failed to create package: {result.stderr}"
        return name

    @staticmethod
    def _create_class(pkg_path: str, name: str) -> None:
        """Create a class under a package via CLI."""
        result = _run_cli("class", "create", "--path", pkg_path, "--input", json.dumps({"name": name}))
        assert result.returncode == 0, f"Failed to create class: {result.stderr}"

    def test_search_finds_created_element(self, cli_project: str) -> None:
        """`model search <name>` returns the class created through the CLI."""
        pkg_name = _unique_name("SearchPkg")
        cls_name = _unique_name("SearchCls")
        self._create_package(pkg_name)
        self._create_class(pkg_name, cls_name)

        try:
            result = _run_cli("--format", "json", "model", "search", cls_name)

            assert result.returncode == 0, f"model search failed: {result.stderr}"
            rows = json.loads(result.stdout)
            assert any(row["name"] == cls_name for row in rows)
        finally:
            _run_cli("package", "delete", "--path", pkg_name, "--yes")

    def test_check_clean_project_exits_zero(self, cli_project: str) -> None:
        """`model check` on the clean session project reports no errors."""
        result = _run_cli("--format", "json", "model", "check")

        assert result.returncode == 0, f"model check failed: {result.stderr}"
        payload = json.loads(result.stdout)
        assert payload["errors"] == []

    @pytest.mark.skip(
        reason="Task 14 live gate: confirm on Windows that a duplicate class name is reported as an Error: line before asserting exit 1",
    )
    def test_check_seeded_error_exits_one(self, cli_project: str) -> None:
        """`model check` exits 1 when the model contains a real defect.

        Skeleton for the Task 14 Windows pass. The seed deliberately bypasses
        the CLI (``add_new_aggr`` twice) so two same-named classes exist in one
        package; the live run must confirm Rhapsody reports that as an
        ``Error:`` line before this marker is removed.
        """
        pkg_name = _unique_name("CheckPkg")
        cls_name = _unique_name("DupCls")
        self._create_package(pkg_name)

        try:
            app = RhapsodyApplication.connect(attach_only=True)
            project = app.active_project()
            assert project is not None, "The CLI fixture must leave an active project open"
            package = project.find_nested_element_recursive(pkg_name, "Package")
            assert package is not None, f"Could not find package {pkg_name}"
            package.add_new_aggr("Class", cls_name)
            package.add_new_aggr("Class", cls_name)

            result = _run_cli("--format", "json", "model", "check")

            assert result.returncode == 1, f"expected exit 1, got {result.returncode}: {result.stderr}"
            payload = json.loads(result.stdout)
            assert payload["errors"], "checkModel should report the seeded duplicate class"
        finally:
            _run_cli("package", "delete", "--path", pkg_name, "--yes")
