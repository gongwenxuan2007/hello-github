#!/usr/bin/env python3
"""A tiny smoke-test program for the GitHub SSH/CLI setup."""

import sys


def main() -> int:
    name = sys.argv[1] if len(sys.argv) > 1 else "world"
    print(f"Hello, {name}! GitHub SSH + CLI setup is working.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
