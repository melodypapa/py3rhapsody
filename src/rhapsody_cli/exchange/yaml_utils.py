"""YAML file I/O helper for the exchange package.

SWR_XCH_005: YAML Schema (version 2) — file I/O layer
"""

import os
from pathlib import Path
from typing import Dict, cast

import yaml

from rhapsody_cli.exceptions import CliExecutionError


class RhapsodyYaml:
    """YAML file I/O helper. Translates PyYAML errors to CliExecutionError.

    Stateless: instances are cheap to create. Wraps PyYAML's safe_load /
    safe_dump so callers never see raw YAMLError or OSError.
    """

    def read(self, path: str) -> Dict[str, object]:
        """Read and parse a YAML file.

        Args:
            path: Path to the YAML file.

        Returns:
            Parsed YAML mapping as a dict.

        Raises:
            CliExecutionError: If file is missing, YAML is invalid, or top-level
                value is not a mapping.
        """
        try:
            with open(path, encoding="utf-8") as f:
                data = yaml.safe_load(f)
        except FileNotFoundError as e:
            raise CliExecutionError(f"Input file not found: {path}") from e
        except yaml.YAMLError as e:
            raise CliExecutionError(f"Invalid YAML in {path}: {e}") from e
        if not isinstance(data, dict):
            raise CliExecutionError(f"Expected YAML mapping at top level of {path}, got {type(data).__name__}")
        return cast(Dict[str, object], data)

    def loads(self, text: str, source: str = "<stdin>") -> Dict[str, object]:
        """Parse YAML text (used for ``--file -`` stdin input).

        Args:
            text: YAML document text.
            source: Label used in error messages.

        Returns:
            Parsed YAML mapping as a dict.

        Raises:
            CliExecutionError: If YAML is invalid or the top-level value is not
                a mapping.
        """
        try:
            data = yaml.safe_load(text)
        except yaml.YAMLError as e:
            raise CliExecutionError(f"Invalid YAML in {source}: {e}") from e
        if not isinstance(data, dict):
            raise CliExecutionError(f"Expected YAML mapping at top level of {source}, got {type(data).__name__}")
        return cast(Dict[str, object], data)

    def dumps(self, data: Dict[str, object]) -> str:
        """Serialize a dict to YAML text (used for ``--file -`` stdout output)."""
        try:
            return cast(str, yaml.safe_dump(data, sort_keys=False, default_flow_style=False, allow_unicode=True))
        except yaml.YAMLError as e:
            raise CliExecutionError(f"Failed to serialize YAML: {e}") from e

    def write(self, path: str, data: Dict[str, object]) -> None:
        """Write a dict to a YAML file.

        Args:
            path: Output file path.
            data: Dict to serialize.

        Raises:
            CliExecutionError: If the file cannot be written.
        """
        # Atomic write: serialize in memory, write a sibling temp file, then
        # os.replace — a failure never leaves a truncated file behind.
        text = self.dumps(data)
        temp = Path(path).with_name(Path(path).name + ".tmp")
        try:
            with open(temp, "w", encoding="utf-8") as f:
                f.write(text)
            os.replace(temp, path)
        except OSError as e:
            try:
                os.unlink(temp)
            except OSError:
                pass
            raise CliExecutionError(f"Failed to write {path}: {e}") from e
