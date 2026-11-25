#!/usr/bin/env python3
"""Validate the installed CMake package layout."""

from __future__ import annotations

import argparse
from pathlib import Path


def check_install(prefix: Path) -> None:
    required = [
        prefix / "include/yasl",
        prefix / "lib/libyasl.a",
        prefix / "lib/cmake/yasl/yaslConfig.cmake",
        prefix / "lib/cmake/yasl/yaslTargets.cmake",
    ]
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        raise AssertionError("missing installed paths: " + ", ".join(missing))
    for forbidden in (prefix / "include/yasl/test", prefix / "include/yasl/bench"):
        if forbidden.exists():
            raise AssertionError(f"forbidden installed directory: {forbidden}")
    for cmake_file in (prefix / "lib/cmake/yasl").glob("*.cmake"):
        text = cmake_file.read_text()
        if "/home/" in text or "/tmp/" in text:
            raise AssertionError(f"non-relocatable path in {cmake_file}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prefix", type=Path, required=True)
    args = parser.parse_args()
    check_install(args.prefix)
    print("INSTALLED CMAKE PACKAGE OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
