 <div align="center">

# OX-EXEC-T

### `Track. Inspect. Understand.`

**A lightweight Python execution tracker.**

<br>

<img src="https://img.shields.io/badge/PYTHON-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/PLATFORM-CROSS--PLATFORM-303030?style=for-the-badge" />
<img src="https://img.shields.io/badge/LICENSE-MIT-8A63D2?style=for-the-badge" />

<br>

**[GitHub Repository](https://github.com/oxcodexx/OX-EXEC-T)**

</div>

---

## About

Running a Python script only shows you what it outputs. But what happens behind that output?

**OX-EXEC-T** lets you inspect that.

It tracks Python execution, records function calls, line events, local variables, return values, and exceptions. Once execution finishes, it generates a readable report so you can look back at what happened inside your code.

It also supports project directories, allowing you to track an entry file along with project-local modules executed during the run.

Built with Python's standard library.

## Features

- **Execution Tracking** — Capture Python execution events.
- **Function Inspection** — Track function names, line numbers, and execution depth.
- **Variable Capture** — Record local variables during execution.
- **Return Values** — Keep track of function return values.
- **Exception Records** — Capture exception details.
- **Multi-file Support** — Track executed project-local Python modules.
- **Folder Tracking** — Run a project using a specified entry file.
- **Text Reports** — Save execution history in readable `.txt` files.
- **CLI Support** — Simple command-line interface with built-in help.

## Requirements

- Python 3.12 or newer recommended.
- Git.

No third-party Python packages are required by the current implementation.

---

## Installation

Choose the installation method that suits your system.

### Windows

**Using PowerShell**

```powershell
git clone https://github.com/oxcodexx/OX-EXEC-T.git
cd OX-EXEC-T
```

Check Python:

```powershell
py --version
```

**Without a virtual environment:**

```powershell
py -m pip install .
```

**With a virtual environment:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install .
```

If PowerShell blocks environment activation, you can use Command Prompt instead:

```cmd
.venv\Scripts\activate.bat
```

### Linux

```bash
git clone https://github.com/oxcodexx/OX-EXEC-T.git
cd OX-EXEC-T
```

Check Python:

```bash
python3 --version
```

**Without a virtual environment:**

```bash
python3 -m pip install .
```

**With a virtual environment:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
```

If your Linux distribution restricts global Python package installation, use the virtual environment method.

### macOS

```bash
git clone https://github.com/oxcodexx/OX-EXEC-T.git
cd OX-EXEC-T
```

Check Python:

```bash
python3 --version
```

**Without a virtual environment:**

```bash
python3 -m pip install .
```

**With a virtual environment:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
```

### Android — Termux

Install the required packages:

```bash
pkg update
pkg install python git
```

Clone the repository:

```bash
git clone https://github.com/oxcodexx/OX-EXEC-T.git
cd OX-EXEC-T
```

**Without a virtual environment:**

```bash
python -m pip install .
```

**With a virtual environment:**

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install .
```

---

## Usage

Once installed, you can run OX-EXEC-T from your terminal.

### 1. Track a single Python file

```bash
python -m ox_exec_t.main sample.py
```

Replace `sample.py` with the path to your Python file.

### 2. Track a project directory

For a project containing multiple Python files, specify its entry file using `--entry`.

Example project:

```text
my_project/
├── src/
│   ├── app.py
│   └── utils.py
└── config.py
```

Run:

```bash
python -m ox_exec_t.main my_project/ --entry src/app.py
```

OX-EXEC-T executes the specified entry file and tracks project-local Python files that actually execute during that run.

It does not independently execute every Python file in the directory.

### 3. View available commands

```bash
python -m ox_exec_t.main --help
```

### Command-line arguments

| Argument | Description |
|---|---|
| `PATH` | Python file or project directory |
| `--entry FILE` | Entry file inside a project directory |
| `-h, --help` | Show help information |

---

## Execution Reports

After a run, OX-EXEC-T automatically generates a text report in the target project directory.

For example:

```text
sample_record.txt
```

The report includes execution events, source files, line numbers, function names, local variables, return values, and captured exceptions.

Each execution produces a fresh report, replacing an existing report with the same name.

---

## Project Structure

```text
OX-EXEC-T/
│
├── src/
│   └── ox_exec_t/
│       ├── __init__.py
│       ├── main.py
│       ├── tracker.py
│       └── recorder.py
│
├── .gitignore
├── pyproject.toml
├── LICENSE
└── README.md
```

## Under the Hood

OX-EXEC-T uses Python's built-in `sys.settrace()` function to observe execution events.

It collects information from Python frames, including the current file, line number, function, and local variables.

The collected history is then passed to the recorder, which writes it into a text report.

No external tracing library is needed.

## Current Limitations

- Tracing currently applies to the executing thread.
- Only project-local Python files are tracked.
- Files that never execute are not included.
- Package-relative imports are not yet reliably supported by the current execution approach.
- This is an inspection tool, not a security sandbox. Only run scripts you trust.

---

<div align="center">

### OX-CODEX

**Built by OmneX.**

*Understand what happens beyond the output.*

[Repository](https://github.com/oxcodexx/OX-EXEC-T) · [Report a Bug](https://github.com/oxcodexx/OX-EXEC-T/issues)

</div>
