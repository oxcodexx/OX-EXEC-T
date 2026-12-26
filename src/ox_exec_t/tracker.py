import os
import sys

history = []
target_dir = None


def is_project_file(filename):
    try:
        return (
            os.path.commonpath([target_dir, filename]) == target_dir
            and filename.lower().endswith(".py")
        )
    except ValueError:
        return False


def tracker(frame, event, arg):
    filename = os.path.normcase(
        os.path.realpath(frame.f_code.co_filename)
    )

    # Ignore files outside the target project
    if not is_project_file(filename):
        return None

    depth = 0
    parent = frame.f_back

    while parent:
        parent_file = os.path.normcase(
            os.path.realpath(parent.f_code.co_filename)
        )

        if is_project_file(parent_file):
            depth += 1

        parent = parent.f_back

    # Save the current execution details
    record = {
        "event": event,
        "filename": filename,
        "line": frame.f_lineno,
        "function": frame.f_code.co_name,
        "depth": depth,
        "locals": frame.f_locals.copy()
    }

    # Capture the value returned by a function
    if event == "return":
        record["return_value"] = repr(arg)

    # Save exception information
    elif event == "exception":
        exc_type, exc_value, _ = arg

        record["exception"] = {
            "type": exc_type.__name__,
            "message": str(exc_value)
        }

    history.append(record)

    return tracker


def track_file(filepath, project_dir=None):
    global target_dir

    filepath = os.path.normcase(
        os.path.realpath(os.path.abspath(filepath))
    )

    if project_dir is None:
        project_dir = os.path.dirname(filepath)

    target_dir = os.path.normcase(
        os.path.realpath(os.path.abspath(project_dir))
    )

    history.clear()

    # Read and compile the entry file before starting the tracker
    with open(filepath, "r", encoding="utf-8") as f:
        src = f.read()

    code = compile(src, filepath, "exec")

    namespace = {
        "__name__": "__main__",
        "__file__": filepath
    }

    # Add project paths so local imports can be found
    import_paths = [target_dir, os.path.dirname(filepath)]
    added_paths = []

    for path in import_paths:
        if path not in sys.path:
            sys.path.insert(0, path)
            added_paths.append(path)

    previous_trace = sys.gettrace()
    execution_error = None

    # Start tracking execution
    sys.settrace(tracker)

    try:
        exec(code, namespace, namespace)

    except Exception as error:
        execution_error = {
            "type": type(error).__name__,
            "message": str(error)
        }

        # Find where the uncaught error occurred
        tb = error.__traceback__

        while tb.tb_next:
            tb = tb.tb_next

        execution_error["filename"] = tb.tb_frame.f_code.co_filename
        execution_error["line"] = tb.tb_lineno

    finally:
        # Restore tracing and import paths
        sys.settrace(previous_trace)

        for path in added_paths:
            if path in sys.path:
                sys.path.remove(path)

    return history.copy(), execution_error
