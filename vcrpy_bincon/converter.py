import argparse
import gzip
import json
import os

from ruamel.yaml import YAML

from vcrpy_bincon._version import __version__


def _decode_binary_json(value: bytes) -> str | None:
    """Returns the JSON text of a gzip-compressed binary value, or None if it isn't one."""
    converted_string = None

    try:
        decompressed_data = gzip.decompress(value)
        converted_string = json.dumps(json.loads(decompressed_data.decode()))
    except (EOFError, OSError, UnicodeDecodeError, json.decoder.JSONDecodeError):
        pass

    return converted_string


def convert_binary(cassette_dir: str) -> None:
    """Converts compressed, binary VCR responses into human-readable strings."""
    for filename in os.listdir(cassette_dir):
        if filename.endswith((".yaml", ".yml")):
            yaml = YAML()
            filepath = os.path.join(cassette_dir, filename)

            with open(filepath, "r") as file:
                yaml_content = yaml.load(file) or {}

            interactions = yaml_content.get("interactions") or []
            converted = False
            for interaction in interactions:
                response = interaction.get("response") or {}
                body = response.get("body") or {}
                string_key = body.get("string")

                if isinstance(string_key, bytes):
                    converted_string = _decode_binary_json(string_key)
                    if converted_string is not None:
                        body["string"] = converted_string
                        converted = True
                        print(f"Converted binary string for {filepath}")

            if converted:
                with open(filepath, "w") as file:
                    yaml.dump(yaml_content, file)


def _cli() -> None:
    """Runs the tool from the CLI."""
    parser = argparse.ArgumentParser(
        description="Convert binary Python VCR cassette responses to human-readable strings."
    )
    parser.add_argument(
        "cassette_path",
        type=str,
        help="The path to the VCR cassette directory.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    args = parser.parse_args()
    convert_binary(args.cassette_path)


if __name__ == "__main__":
    _cli()
