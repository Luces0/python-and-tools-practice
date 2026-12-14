import json
import argparse
from pathlib import Path

def json_merge(*args):
    merged_json = {}
    for value in args:
        merged_json |= value
    return merged_json


def open_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "files",
        nargs="+",
        type=Path,
        help="Input JSON files"
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("merged.json"),
        help="Output JSON file (default: merged.json)"
    )
    args = parser.parse_args()

    try:
        data = [open_json(path) for path in args.files]

        result = json_merge(*data)

        with args.output.open("w", encoding="utf-8") as file:
            json.dump(result, file, ensure_ascii=False, indent=4)

    except FileNotFoundError as error:
        parser.error(f"File not found: {error.filename}")
    except json.JSONDecodeError as error:
        parser.error(f"Invalid JSON: {error}")


if __name__ == "__main__":
    main()
