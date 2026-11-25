#!/usr/bin/env python3
"""Check installed consumer compile commands for forbidden propagation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def _command_text(entry: dict) -> str:
    command = entry.get("command")
    if isinstance(command, str):
        return command
    arguments = entry.get("arguments")
    if isinstance(arguments, list):
        return " ".join(str(argument) for argument in arguments)
    return ""


def check_compile_commands(path: str, forbidden: tuple[str, ...]) -> list[str]:
    entries = json.loads(Path(path).read_text())
    violations = []
    for entry in entries:
        command = _command_text(entry)
        if any(token in command for token in forbidden):
            violations.append(command)
    return violations


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("compile_commands")
    parser.add_argument("-f", "--forbidden", action="append", default=[])
    args = parser.parse_args()
    violations = check_compile_commands(args.compile_commands, tuple(args.forbidden))
    if violations:
        for command in violations:
            print(f"FORBIDDEN CONSUMER FLAG: {command}")
        return 1
    print("CONSUMER FLAGS OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
