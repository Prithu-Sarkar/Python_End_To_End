"""Command-line interface. The only place where logging is configured."""

import argparse
import logging

from .converter import convert_file
from .errors import ConverterError

logger = logging.getLogger(__name__)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="csv_to_json",
        description="Convert a CSV file of student scores into JSON.",
    )
    parser.add_argument("--input", required=True, help="path to the input CSV file")
    parser.add_argument("--output", required=True, help="path to the output JSON file")
    parser.add_argument("--strict", action="store_true", help="stop at the first invalid row")
    parser.add_argument("--log-level", default="INFO",
                        choices=["DEBUG", "INFO", "WARNING", "ERROR"], help="how much detail to log")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=getattr(logging, args.log_level),
                        format="%(levelname)s | %(name)s | %(message)s")
    try:
        summary = convert_file(args.input, args.output, strict=args.strict)
    except ConverterError as exc:
        logger.error("Conversion failed: %s", exc)
        return 1
    print(f"Done: {summary['valid']} valid, {summary['skipped']} skipped")
    return 0
