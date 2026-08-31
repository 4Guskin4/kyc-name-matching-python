"""Command line entry point: python -m name_match ..."""
import argparse
import json
import sys

from . import match_names


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="name-match", description='KYC name matching: ID document vs form')
    parser.add_argument('name_a')
    parser.add_argument('name_b')
    args = parser.parse_args(argv)

    result = match_names(_text(args.name_a), _text(args.name_b))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
