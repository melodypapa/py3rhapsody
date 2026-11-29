"""System tests for `rhapsody-cli doctor` (agent-UX Task 3).

The CLI is invoked as a subprocess against a live Rhapsody instance.
Requires Windows + Rhapsody; auto-skipped elsewhere.
"""

import json

import pytest

from tests.system.cli.conftest import _run_cli


@pytest.mark.system
class TestDoctorCLI:
    """`doctor` reports the environment and exits 0 when critical checks pass."""

    @pytest.fixture(autouse=True)
    def _require_rhapsody(self, _require_rhapsody: None) -> None:
        """Skip these tests if no Rhapsody instance is available."""

    def test_doctor_json_reports_live_instance(self, cli_project: str) -> None:
        """`doctor --format json` parses and reports a running instance."""
        result = _run_cli("--format", "json", "doctor")

        assert result.returncode == 0, f"doctor failed: {result.stderr}"
        payload = json.loads(result.stdout)
        checks = payload["checks"]
        assert checks["rhapsody_running"]["ok"] is True
        assert checks["version"]["ok"] is True
        assert checks["active_project"]["ok"] is True

    def test_doctor_table_lists_every_check(self, cli_project: str) -> None:
        """The default table output lists the diagnostic checks."""
        result = _run_cli("doctor")

        assert result.returncode == 0, f"doctor failed: {result.stderr}"
        assert "rhapsody_running" in result.stdout
        assert "active_project" in result.stdout
