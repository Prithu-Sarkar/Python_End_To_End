import argparse


def main(argv=None):
    parser = argparse.ArgumentParser(description="Greet someone.")
    parser.add_argument("--name", required=True, help="Name to greet")
    parser.add_argument("--shout", action="store_true", help="Use capital letters")
    args = parser.parse_args(argv)

    message = f"Hello, {args.name}!"
    print(message.upper() if args.shout else message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
