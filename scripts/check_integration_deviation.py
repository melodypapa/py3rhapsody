"""Check the share of approved skips in mirrored integration test files.

A "deviation" is an integration test that carries ``@pytest.mark.skip``. The
overall share and, with ``--per-class``, each interface's share must stay
below ``--max-percent`` (default 10). This is a read-only gate: it never edits
tests or ledgers, so removing a skip to improve the number is not possible.
"""

from __future__ import annotations

import argparse
import ast
from pathlib import Path

TEST_ROOT = Path("tests/integration/models")


def _is_skip(decorator: ast.expr) -> bool:
    """True for ``@pytest.mark.skip`` / ``@pytest.mark.skipif`` decorators."""
    target = decorator.func if isinstance(decorator, ast.Call) else decorator
    if not isinstance(target, ast.Attribute) or target.attr not in {"skip", "skipif"}:
        return False
    owner = target.value
    return isinstance(owner, ast.Attribute) and owner.attr == "mark" and getattr(owner.value, "id", None) == "pytest"


def _count(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    total = 0
    skipped = 0
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) or not node.name.startswith("test_"):
            continue
        total += 1
        if any(_is_skip(decorator) for decorator in node.decorator_list):
            skipped += 1
    return total, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-percent", type=float, default=10.0, help="maximum allowed deviation percentage")
    parser.add_argument("--per-class", action="store_true", help="also fail when any single interface exceeds the cap")
    args = parser.parse_args()

    rows: list[tuple[str, int, int, float]] = []
    for path in sorted(TEST_ROOT.rglob("test_*.py")):
        total, skipped = _count(path)
        if total == 0:
            continue
        percent = skipped * 100.0 / total
        rows.append((path.stem, total, skipped, percent))

    total_all = sum(row[1] for row in rows)
    skipped_all = sum(row[2] for row in rows)
    overall = skipped_all * 100.0 / total_all if total_all else 0.0

    print(f"{'interface':<34} {'tests':>6} {'skips':>6} {'deviation':>10}")
    for name, total, skipped, percent in rows:
        print(f"{name:<34} {total:>6} {skipped:>6} {percent:>9.1f}%")
    print(f"{'OVERALL':<34} {total_all:>6} {skipped_all:>6} {overall:>9.1f}%")

    violations: list[str] = []
    if overall >= args.max_percent:
        violations.append(f"overall deviation {overall:.1f}% >= {args.max_percent:.1f}%")
    if args.per_class:
        violations.extend(f"{name} deviation {percent:.1f}% >= {args.max_percent:.1f}%" for name, _, _, percent in rows if percent >= args.max_percent)
    for violation in violations:
        print(f"FAIL: {violation}")
    return 1 if violations else 0


if __name__ == "__main__":
    raise SystemExit(main())
