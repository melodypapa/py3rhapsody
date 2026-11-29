"""Registry sanity tests for the expanded CLI surface.

Every command group must still register and render help after the
agent-UX additions. These invocations are offline (argparse only) but
remain marked `system` alongside the rest of `tests/system/cli/`.
"""

import pytest

from tests.system.cli.conftest import _run_cli

_GROUPS = ("class", "attribute", "operation", "package", "port", "project", "codegen", "model", "config", "report", "requirement", "history", "diagram")


@pytest.mark.system
class TestRegistryCLI:
    """All pre-existing and newly added groups respond to `--help`."""

    @pytest.mark.parametrize("group", _GROUPS)
    def test_group_help_exits_zero(self, group: str) -> None:
        """`<group> --help` prints usage and exits 0."""
        result = _run_cli(group, "--help")

        assert result.returncode == 0, f"{group} --help failed: {result.stderr}"
        assert "usage:" in result.stdout.lower()

    def test_help_catalog_lists_new_groups(self) -> None:
        """The root `help` catalog includes the agent-UX command groups."""
        result = _run_cli("--format", "json", "help")

        assert result.returncode == 0, f"help failed: {result.stderr}"
        for group in ("doctor", "schema", "model", "codegen", "report", "requirement", "history", "diagram"):
            assert group in result.stdout
