"""System tests for `rhapsody-cli schema` (agent-UX Task 4).

These lookups are fully offline: they read the packaged pywin32 authority
catalog, so no Rhapsody instance is required.
"""

import json

import pytest

from tests.system.cli.conftest import _run_cli


@pytest.mark.system
class TestSchemaCLI:
    """`schema <Interface>.<member>` resolves members from the packaged catalog."""

    def test_known_method_reports_kind_method(self) -> None:
        """A real COM method resolves to kind=method."""
        result = _run_cli("--format", "json", "schema", "IRPApplication.checkModel")

        assert result.returncode == 0, f"schema failed: {result.stderr}"
        payload = json.loads(result.stdout)
        assert payload["interface"] == "IRPApplication"
        assert payload["member"] == "checkModel"
        assert payload["kind"] == "method"

    def test_unknown_member_exits_two(self) -> None:
        """An unknown member is a usage/validation error (exit 2)."""
        result = _run_cli("schema", "IRPApplication.notARealMember")

        assert result.returncode == 2
        assert "Unknown member" in result.stderr

    def test_malformed_target_exits_two(self) -> None:
        """A target without a '.' is rejected with exit 2."""
        result = _run_cli("schema", "IRPApplication")

        assert result.returncode == 2
        assert "<Interface>.<member>" in result.stderr
