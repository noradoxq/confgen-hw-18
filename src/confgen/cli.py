"""Command line interface of the translator."""
import argparse
import sys

import yaml

from confgen.errors import ConfigError
from confgen.parser import parse_text

EXIT_OK = 0
EXIT_ERROR = 1


def build_arg_parser():
    """Create the command line argument parser."""
    parser = argparse.ArgumentParser(
        prog="confgen",
        description="Translate configuration language text to YAML.",
    )
    parser.add_argument(
        "-i", "--input", required=True, help="path to the input file"
    )
    parser.add_argument(
        "-o", "--output", required=True, help="path to the YAML file"
    )
    return parser


def to_yaml(data):
    """Serialize data to a YAML string."""
    return yaml.safe_dump(
        data, allow_unicode=True, sort_keys=False, default_flow_style=False
    )


def translate_file(input_path, output_path):
    """Translate the input file and write YAML to the output file."""
    with open(input_path, encoding="utf-8") as source:
        text = source.read()
    result = to_yaml(parse_text(text))
    with open(output_path, "w", encoding="utf-8") as target:
        target.write(result)


def main(argv=None):
    """Run the tool and return a process exit code."""
    args = build_arg_parser().parse_args(argv)
    try:
        translate_file(args.input, args.output)
    except (ConfigError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return EXIT_ERROR
    return EXIT_OK
