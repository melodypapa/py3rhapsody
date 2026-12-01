"""Unit tests for the demo command group and registry wiring."""

import argparse

import pytest

from rhapsody_cli.actions.demo import DEMO_ACTIONS
from rhapsody_cli.cli.cli import build_registry
from rhapsody_cli.commands.demo_command import DemoCommand


def test_registry_contains_demo() -> None:
    assert "demo" in build_registry()


@pytest.mark.skip(reason="examples land in Tasks 4-14; unskip in Task 14")
def test_demo_command_lists_all_eleven_examples() -> None:
    command_ids = [action.command_id for action in DemoCommand().get_actions()]
    assert command_ids == [
        "model-elements",
        "collections",
        "properties",
        "collection-tricks",
        "diagrams",
        "codegen",
        "build-run",
        "save-close",
        "statechart",
        "reports",
        "class-demo",
    ]


@pytest.mark.skip(reason="examples land in Tasks 4-14; unskip in Task 14")
def test_demo_actions_module_exports_match_command() -> None:
    assert len(DEMO_ACTIONS) == 11


def test_every_demo_action_registers_its_subcommand() -> None:
    for action in DEMO_ACTIONS:
        parser = argparse.ArgumentParser()
        sub = parser.add_subparsers(dest="subcommand")
        action.init_arguments(sub)
        args = parser.parse_args([action.command_id])
        assert args.keep is False
