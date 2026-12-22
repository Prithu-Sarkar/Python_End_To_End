import argparse
from pathlib import Path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Count lines in a text file.")
    parser.add_argument("--path", required=True, help="path to a text file")
    args = parser.parse_args(argv)

    try:
        with Path(args.path).open(encoding="utf-8") as file:
            count = sum(1 for _ in file)
    except FileNotFoundError:
        print(f"Error: file not found: {args.path}")
        return 1

    print(f"{count} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
