"""System tests for `rhapsody-cli status` (agent-UX Task 2).

The CLI is invoked as a subprocess against a live Rhapsody instance.
Requires Windows + Rhapsody; auto-skipped elsewhere.
"""

import json

import pytest

from tests.system.cli.conftest import _run_cli


@pytest.mark.system
class TestStatusCLI:
    """`status` reports the session and live Rhapsody details."""

    @pytest.fixture(autouse=True)
    def _require_rhapsody(self, _require_rhapsody: None) -> None:
        """Skip these tests if no Rhapsody instance is available."""

    def test_status_json_reports_connected_session(self, cli_connection: None) -> None:
        """`status --format json` reports connected=true and the Rhapsody version."""
        result = _run_cli("--format", "json", "status")

        assert result.returncode == 0, f"status failed: {result.stderr}"
        payload = json.loads(result.stdout)
        assert payload["connected"] is True
        assert payload["session"] is not None
        assert payload["rhapsody"]["running"] is True
        assert payload["rhapsody"]["version"]

    def test_status_table_keeps_human_readable_output(self, cli_connection: None) -> None:
        """The default table mode still prints the legacy human-readable line."""
        result = _run_cli("status")

        assert result.returncode == 0, f"status failed: {result.stderr}"
        assert "Connected to Rhapsody (instance type:" in result.stdout
