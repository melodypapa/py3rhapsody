"""Generate fake-COM unit tests for a synced support wrapper (temporary tool).

Usage: python .gen_tests.py <InterfaceName> <canonical_module> [overrides]
"""
import ast
import json
import re
import sys
from pathlib import Path

IFACE, MOD = sys.argv[1], sys.argv[2]
ROOT = Path(".")
SRC = ROOT / f"src/rhapsody_cli/models/com/telelogic/rhapsody/core/{MOD}.py"
OUT = ROOT / f"tests/unit/models/com/telelogic/rhapsody/core/test_{MOD}.py"
catalog = json.loads((ROOT / "docs/reports/pywin32_authority.json").read_text(encoding="utf-8"))["catalog"][IFACE]

# explicit Python member -> (COM member, shape) overrides for legacy aliases
overrides = {}
for arg in sys.argv[3:]:
    py, com, shape = arg.split(":")
    overrides[py] = (com, shape)


def snake(s):
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", s)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    return s.lower()


cmap = {snake(k): (k, v) for k, v in catalog.items() if not (k[0].islower() and (k[0].upper() + k[1:]) in catalog)}

tree = ast.parse(SRC.read_text(encoding="utf-8"))
cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == IFACE)

lines = [
    f'"""Unit tests for {IFACE}."""',
    "",
    f"from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement",
    f"from rhapsody_cli.models.com.telelogic.rhapsody.core.{MOD} import {IFACE}",
    "from tests.unit.models.fakes import make_fake_element",
    "",
    "",
    f"class Test{IFACE}:",
    "",
]
for node in cls.body:
    if not isinstance(node, ast.FunctionDef) or node.name.startswith("_"):
        continue
    decs = [ast.unparse(d) for d in node.decorator_list]
    target = overrides.get(node.name) or cmap.get(node.name)
    if target is None:
        raise SystemExit("no target for " + node.name)
    com, shape = target
    args = [a.arg for a in node.args.args[1:]]
    ann = {a.arg: (ast.unparse(a.annotation) if a.annotation else "") for a in node.args.args[1:]}
    conv = "raw"
    for st in node.body:
        if isinstance(st, ast.Return) and isinstance(st.value, ast.Call) and isinstance(st.value.func, ast.Name):
            conv = st.value.func.id
    tname = ("get_" if "property" in decs else "") + node.name
    lines.append(f"    def test_{tname}_binding(self) -> None:")
    if shape == "method":
        lines.append("        fake = make_fake_element('X')")
        val = {"int": "1", "str": '"v"'}.get(conv, "None")
        if conv not in ("raw", "None"):
            lines.append(f"        fake.{com}.return_value = {val}")
        vals, exp = [], []
        for a in args:
            t = ann.get(a, "")
            if "int" in t:
                vals.append("1")
                exp.append("1")
            elif "IRP" in t:
                lines.append(f"        arg_{a} = make_fake_element('Y')")
                vals.append(f"IRPModelElement.wrap(arg_{a})")
                exp.append(f"arg_{a}._com")
            else:
                vals.append('"x"')
                exp.append('"x"')
        callargs = ", ".join(vals)
        expected = ", ".join(exp)
        call = f"{IFACE}(fake).{node.name}({callargs})"
        if conv in ("raw", "None"):
            lines.append(f"        {call}")
        else:
            lines.append(f"        result = {call}")
            lines.append("        assert result is not None")
        lines.append(f"        fake.{com}.assert_called_once_with({expected})")
    else:
        val = {"int": "1", "str": '"v"'}.get(conv, '"v"')
        lines.append(f"        fake = make_fake_element('X', properties={{'{com}': {val}}})")
        lines.append(f"        assert {IFACE}(fake).{node.name} == {val}")
    lines.append("")

OUT.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
print("generated", len([l for l in lines if l.startswith("    def test_")]))
