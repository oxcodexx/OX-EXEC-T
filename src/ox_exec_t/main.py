import os
import argparse

from .tracker import track_file
from .recorder import save_record


def main():
    parser = argparse.ArgumentParser(
        prog="ox-exec-t",
        description="Track and record Python code execution.",
        epilog=(
            "Examples: ox-exec-t sample.py | "
            "ox-exec-t my_project/ --entry src/app.py"
        )
    )

    parser.add_argument(
        "path",
        metavar="PATH",
        help="Python file or project folder to track"
    )

    parser.add_argument(
        "--entry",
        metavar="FILE",
        help="Entry Python file inside the project folder"
    )

    args = parser.parse_args()

    filepath = os.path.abspath(args.path)

    if not os.path.exists(filepath):
        parser.error(f"Path not found: {args.path}")

    if not os.path.isfile(filepath) and not os.path.isdir(filepath):
        parser.error(f"Invalid path: {args.path}")

    # Decide the entry file and project directory
    if os.path.isdir(filepath):
        project_dir = os.path.realpath(filepath)

        if not args.entry:
            parser.error(
                "Please specify an entry file using --entry!"
            )

        if os.path.isabs(args.entry):
            parser.error("Entry file must be relative to the project folder!")

        entry_file = os.path.abspath(
            os.path.join(project_dir, args.entry)
        )

        try:
            if os.path.commonpath(
                [project_dir, entry_file]
            ) != project_dir:
                parser.error("Entry file must be inside the project folder!")

        except ValueError:
            parser.error("Invalid entry file path!")

        filepath = entry_file

    else:
        if args.entry:
            parser.error("--entry can only be used with a folder!")

        project_dir = os.path.dirname(filepath)

    if not os.path.isfile(filepath):
        parser.error(f"Entry file not found: {filepath}")

    if not filepath.lower().endswith(".py"):
        parser.error("Please provide a Python file!")

    try:
        history, execution_error = track_file(
            filepath,
            project_dir
        )

        record_path = save_record(
            filepath,
            history,
            project_dir,
            execution_error
        )

    except (OSError, SyntaxError, ValueError) as error:
        parser.error(str(error))

    tracked_files = set()

    for record in history:
        tracked_files.add(record["filename"])

    print("\nExecution completed!")
    print(f"Tracked files: {len(tracked_files)}")
    print(f"Total tracked events: {len(history)}")
    print(f"Record saved: {record_path}")

    if execution_error:
        print(
            f"\nExecution stopped: "
            f"{execution_error['type']}: "
            f"{execution_error['message']}"
        )


if __name__ == "__main__":
    main()
