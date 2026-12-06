from __future__ import annotations

import argparse
from pathlib import Path

from .ingest import ingest_directory


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="nav-ai",
        description="NAV TXT ingestion and first-pass parser",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    ingest = sub.add_parser("ingest", help="Ingest NAV exports incrementally or rebuild from scratch")
    ingest.add_argument("company", type=Path)
    ingest.add_argument(
        "--input-dir",
        type=Path,
        default=None,
        help="Optional verified source directory; defaults to data/input/<company>",
    )
    ingest.add_argument(
        "--mode",
        choices=("incremental", "full"),
        default="incremental",
        help="incremental reuses unchanged source files (default); full reparses every source file",
    )
    args = parser.parse_args()

    if args.command == "ingest":
        input_directory = args.input_dir or Path(f"data/input/{args.company}")
        output_directory = Path(f"data/parsed/{args.company}")
        snapshots_directory = Path(f"data/snapshots/{args.company}")
        result = ingest_directory(
            input_directory,
            output_directory,
            snapshots_directory,
            mode=args.mode,
        )
        delta = result["incremental"]
        print(f"Mode: {result['mode']}")
        print(f"Parsed objects: {result['object_count']}")
        print(f"Added: {len(delta['added_objects'])}")
        print(f"Changed: {len(delta['changed_objects'])}")
        print(f"Removed: {len(delta['removed_objects'])}")
        print(f"Unchanged: {len(delta['unchanged_objects'])}")
        print(f"Reused source files: {len(delta['reused_files'])}")
        print(f"Reparsed source files: {len(delta['parsed_files'])}")
        print(f"Output: {output_directory.resolve()}")


if __name__ == "__main__":
    main()
