"""Agent Handoff Check | single-result demonstration. Python 3.10+, no dependencies."""

import argparse
import sys


def example(current):
    recorded = "demo-v18"
    print("Agent Handoff Check  /  single-result demo")
    print(f"Recorded: checkout.total passed on {recorded}")
    print(f"Current:  {current}")
    if current == recorded:
        print("MATCH    The recorded pass belongs to the selected version.")
    else:
        print("STALE    The previous pass does not cover this version.")
        print(f"Next:    Repeat checkout.total on {current}.")
    print("Human approval remains a separate decision.")
    return 0 if current == recorded else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--current", choices=["demo-v18", "demo-v19"], help="pick one example version")
    args = parser.parse_args()
    if args.current:
        sys.exit(example(args.current))
    example("demo-v18")
    print()
    example("demo-v19")
