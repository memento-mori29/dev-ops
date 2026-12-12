"""A tiny command-line check used by the GitHub Actions lab."""

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Pass when x equals 1; fail intentionally when x equals 0."
    )
    parser.add_argument(
        "x",
        type=int,
        choices=(0, 1),
        help="Value to check: 1 passes, 0 fails.",
    )
    args = parser.parse_args()

    if args.x == 1:
        print("PASS: x=1")
        return 0

    print("FAIL: x=0 (expected x=1)", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
