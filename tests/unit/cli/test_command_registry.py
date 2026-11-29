"""Root registry includes every agent-UX command group (Task 11a)."""

from rhapsody_cli.cli.cli import build_registry


def test_p2_command_groups_are_registered() -> None:
    registry = build_registry()

    for name in ("report", "requirement", "history", "diagram"):
        assert name in registry


def test_model_group_exposes_search_and_check() -> None:
    registry = build_registry()
    model_group = registry["model"]

    subcommands = [action.command_id for action in model_group.get_actions()]  # type: ignore[attr-defined]
    assert subcommands == ["search", "check"]
