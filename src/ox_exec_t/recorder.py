import os


def safe_repr(value):
    try:
        return repr(value)
    except Exception:
        return "<unable to display>"


def save_record(filepath, history, project_dir, execution_error=None):
    filename = os.path.basename(filepath)
    name = os.path.splitext(filename)[0]

    record_name = f"{name}_record.txt"
    record_path = os.path.join(project_dir, record_name)

    ignored_vars = {
        "__builtins__",
        "__name__",
        "__file__"
    }

    with open(record_path, "w", encoding="utf-8") as f:
        f.write("OX-EXEC-T | Execution History\n")
        f.write(f"Entry File: {filename}\n")
        f.write(f"Total Events: {len(history)}\n")
        f.write("-" * 35 + "\n\n")

        for index, record in enumerate(history, start=1):
            event = record.get("event", "unknown").upper()

            event_file = record.get("filename", filepath)

            try:
                event_file = os.path.relpath(event_file, project_dir)
            except ValueError:
                event_file = os.path.basename(event_file)

            f.write(f"[{index}] {event}\n")
            f.write(f"File: {event_file}\n")
            f.write(f"Line: {record.get('line', 'N/A')}\n")
            f.write(f"Function: {record.get('function', 'N/A')}\n")
            f.write(f"Depth: {record.get('depth', 'N/A')}\n")

            # Show variables available at this point
            local_vars = record.get("locals", {})

            visible_vars = {}

            for key, value in local_vars.items():
                if key not in ignored_vars:
                    visible_vars[key] = value

            if visible_vars:
                f.write("Variables:\n")

                for key, value in visible_vars.items():
                    f.write(f"  {key} = {safe_repr(value)}\n")

            if "return_value" in record:
                f.write(f"Returned: {record['return_value']}\n")

            if "exception" in record:
                error = record["exception"]

                f.write(
                    f"Exception: {error['type']}: "
                    f"{error['message']}\n"
                )

            f.write("\n")

        # Save an uncaught runtime error, if one occurred
        if execution_error:
            error_file = execution_error.get("filename", filepath)

            try:
                error_file = os.path.relpath(error_file, project_dir)
            except ValueError:
                error_file = os.path.basename(error_file)

            f.write("-" * 35 + "\n")
            f.write("Execution Error\n")
            f.write(f"File: {error_file}\n")
            f.write(f"Line: {execution_error['line']}\n")
            f.write(
                f"Exception: {execution_error['type']}: "
                f"{execution_error['message']}\n"
            )

    return record_path
