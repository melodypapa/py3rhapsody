"""Offline introspection over the packaged pywin32 authority catalog (Task 4).

Ground truth per AGENTS.md: member existence from JavaDoc (captured in the
authority snapshot), COM method/property shape from the packaged catalog.
No runtime COM probing. The catalog ships as package data
(``rhapsody_cli/data/pywin32_authority.json``) so lookups work from an
installed wheel, not just a source checkout; ``docs/reports/`` keeps the
authoring copy.
"""

import json
from importlib import resources
from typing import Any, Dict, List

from rhapsody_cli.exceptions import CliExecutionError


def load_authority_catalog() -> Dict[str, Any]:
    """Load the packaged pywin32 authority catalog.

    Returns:
        The full authority document: ``catalog`` (interface -> member ->
        ``method``/``property``), ``documented_unavailable``,
        ``documented_aliases`` and ``signatures``.
    """
    text = resources.files("rhapsody_cli").joinpath("data/pywin32_authority.json").read_text(encoding="utf-8")
    document: Dict[str, Any] = json.loads(text)
    return document


def lookup_member(interface: str, member: str) -> Dict[str, str]:
    """Look up one COM member's existence and kind, fully offline.

    Args:
        interface: Java interface name (e.g. ``IRPApplication``).
        member: COM member name (e.g. ``checkModel``).

    Returns:
        ``{interface, member, kind, source}`` where ``kind`` is ``method``,
        ``property`` or ``unavailable`` (a JavaDoc member the registered
        pywin32 interface does not expose — the wrapper stub raises
        ``NotImplementedError``).

    Raises:
        CliExecutionError: ``category="validation"``, ``exit_code=2`` for an
            unknown interface or member.
    """
    data = load_authority_catalog()
    catalog = data.get("catalog", {})
    if interface not in catalog:
        raise CliExecutionError(
            f"Unknown interface '{interface}'",
            exit_code=2,
            category="validation",
            hint="Run 'schema' with an interface from the catalog, e.g. IRPApplication.checkModel.",
        )
    if member in catalog[interface]:
        return {"interface": interface, "member": member, "kind": catalog[interface][member], "source": "pywin32_authority.json"}
    if member in data.get("documented_unavailable", {}).get(interface, []):
        return {"interface": interface, "member": member, "kind": "unavailable", "source": "pywin32_authority.json"}
    raise CliExecutionError(
        f"Unknown member '{member}' for interface '{interface}'",
        exit_code=2,
        category="validation",
        hint="Check the spelling against the Java API docs for this interface.",
    )


def build_command_catalog(registry: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Build the sorted command catalog from the real root parser.

    Args:
        registry: The command registry from ``cli.cli.build_registry()``.

    Returns:
        Sorted ``{name, help, arguments}`` entries; ``arguments`` lists the
        option strings and positional destinations of each command parser
        (help flags excluded).
    """
    import argparse

    from rhapsody_cli.cli.cli import build_root_parser

    parser = build_root_parser(registry)
    subparsers = next(action for action in parser._actions if isinstance(action, argparse._SubParsersAction))
    helps = {action.dest: action.help for action in subparsers._choices_actions}
    catalog: List[Dict[str, Any]] = []
    for name, sub in sorted(subparsers.choices.items()):
        nested = next((a for a in sub._actions if isinstance(a, argparse._SubParsersAction)), None)
        if nested is not None:
            # Command group: the useful signature is its subcommand list.
            arguments: List[str] = sorted(nested.choices.keys())
        else:
            arguments = []
            for action in sub._actions:
                if action.dest == "help":
                    continue
                arguments.extend(action.option_strings or [action.dest])
        catalog.append({"name": name, "help": helps.get(name) or "", "arguments": sorted(arguments)})
    return catalog
