"""System tests for the `model` CLI command group (agent-UX Tasks 6-7).

The CLI is invoked as a subprocess against a live Rhapsody instance.
Requires Windows + Rhapsody; auto-skipped elsewhere.
"""

import json

import pytest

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
