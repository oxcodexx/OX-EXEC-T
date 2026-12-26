&#x20;\<div align="center">

\<img src="[https://capsule-render.vercel.app/api?type=venom&height=220&text=OX-EXEC-T&fontSize=65&fontColor=ffffff&stroke=8A63D2&strokeWidth=1&animation=fadeIn&desc=TRACK%20%2F%20INSPECT%20%2F%20UNDERSTAND&descSize=15&descAlignY=72&color=0:09090b,50:171329,100:09090b](https://capsule-render.vercel.app/api?type=venom\&height=220\&text=OX-EXEC-T\&fontSize=65\&fontColor=ffffff\&stroke=8A63D2\&strokeWidth=1\&animation=fadeIn\&desc=TRACK%20%2F%20INSPECT%20%2F%20UNDERSTAND\&descSize=15\&descAlignY=72\&color=0:09090b,50:171329,100:09090b)" width="100%" />

### Python Execution Tracking & Inspection Tool

**See what happens between `python script.py` and its output.**

\<p>
&#x20; \<a href="[https://github.com/oxcodexx/OX-EXEC-T](https://github.com/oxcodexx/OX-EXEC-T)">
&#x20;   \<img src="[https://img.shields.io/badge/EXPLORE-REPOSITORY-8A63D2?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/EXPLORE-REPOSITORY-8A63D2?style=for-the-badge\&logo=github\&logoColor=white)" />
&#x20; \</a>
&#x20; \<a href="[https://github.com/oxcodexx/OX-EXEC-T/issues](https://github.com/oxcodexx/OX-EXEC-T/issues)">
&#x20;   \<img src="[https://img.shields.io/badge/REPORT-ISSUE-303030?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/REPORT-ISSUE-303030?style=for-the-badge\&logo=github\&logoColor=white)" />
&#x20; \</a>
&#x20; \<a href="LICENSE">
&#x20;   \<img src="[https://img.shields.io/badge/LICENSE-MIT-303030?style=for-the-badge](https://img.shields.io/badge/LICENSE-MIT-303030?style=for-the-badge)" />
&#x20; \</a>
\</p>

\<img src="[https://img.shields.io/badge/PYTHON-3.12%2B-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/PYTHON-3.12%2B-3776AB?style=flat-square\&logo=python\&logoColor=white)" />
\<img src="[https://img.shields.io/badge/DEPENDENCIES-STANDARD%20LIBRARY-7057ff?style=flat-square](https://img.shields.io/badge/DEPENDENCIES-STANDARD%20LIBRARY-7057ff?style=flat-square)" />
\<img src="[https://img.shields.io/badge/PLATFORM-CROSS--PLATFORM-555555?style=flat-square](https://img.shields.io/badge/PLATFORM-CROSS--PLATFORM-555555?style=flat-square)" />

\<br />

[Quick Start](#quick-start) · [Usage](#usage) · [How It Works](#how-it-works) · [Limitations](#limitations)

\<br />

*Understand what happens beyond the output.*

\</div>

---

## The idea

A program's output tells you what it produced. It doesn't necessarily tell you how it got there.

**OX-EXEC-T** records what happens while a Python script runs: execution events, function activity, local variables, return values, and exceptions.

It uses Python's built-in tracing functionality and saves the collected history into a readable text report.

No external tracing library. No complicated setup.

## Sample Report

Here's an illustrative example of the kind of information an execution record can contain:

```text
OX-EXEC-T | Execution History

Entry File: sample.py
Total Events: ...

-----------------------------------

[1] CALL
File: sample.py
Line: 1
Function: add
Depth: 0

Variables:
  a = 10
  b = 20

[2] LINE
File: sample.py
Line: 2
Function: add
Depth: 0

Variables:
  a = 10
  b = 20

[3] RETURN
File: sample.py
Line: 3
Function: add
Depth: 0
Returned: 30
```

The actual report contains additional events and depends on the code being executed.

---

## Features

- **Execution Events** — Record call, line, return, and exception events.
- **Function Inspection** — Identify functions, source files, line numbers, and execution depth.
- **Local Variables** — Capture local variable snapshots during execution.
- **Return Values** — Record function return values.
- **Exception Tracking** — Capture exception types and messages.
- **Project Tracking** — Follow project-local Python modules that execute during a run.
- **Text Reports** — Save execution history in `.txt` files.
- **CLI Interface** — Run scripts and project directories from the terminal.

## Quick Start

### Requirements

- Python 3.12 or newer recommended.
- Git.

OX-EXEC-T currently uses only Python's standard library.

### 1. Clone the repository

```bash
git clone https://github.com/oxcodexx/OX-EXEC-T.git
cd OX-EXEC-T
```

### 2. Install

**Without a virtual environment**

```bash
python -m pip install .
```

**With a virtual environment (recommended)**

Linux / macOS / Termux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
```

Windows — PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install .
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Platform notes

\<details> \<summary>\<strong>Windows\</strong>\</summary>

Check Python:

```powershell
py --version
```

Use `py` instead of `python3` when creating the environment if that is your installed Python launcher.

\</details>

\<details>
\<summary>\<strong>Linux\</strong>\</summary>

Check Python:

```bash
python3 --version
```

Some distributions protect their system Python environment from global pip installations. If you encounter an externally-managed-environment error, use the virtual environment method.

\</details>

\<details>
\<summary>\<strong>macOS\</strong>\</summary>

Check Python:

```bash
python3 --version
```

If Python is not installed, install a supported Python version first, then follow the common installation instructions.

\</details>

\<details>
\<summary>\<strong>Android — Termux\</strong>\</summary>

Install Python and Git:

```bash
pkg update
pkg install python git
```

Then follow the common clone and installation instructions.

\</details>

---

## Usage

### Track a single file

```bash
python -m ox_exec_t.main sample.py
```

Replace `sample.py` with the path to your Python script.

### Track a project directory

For projects containing multiple Python files, provide the project directory and its entry file.

Example:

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

The specified entry file is executed. Project-local Python files that actually execute during that run are tracked.

OX-EXEC-T does not independently execute every `.py` file in the directory.

### CLI help

```bash
python -m ox_exec_t.main --help
```

### Arguments

| Argument       | Description                             |
| -------------- | --------------------------------------- |
| `PATH`         | Python file or project directory        |
| `--entry FILE` | Entry file inside the project directory |
| `-h, --help`   | Display help information                |

## Execution Reports

Every run generates a text report in the target project directory.

For example:

```text
sample_record.txt
```

The report includes captured execution events, file paths, line numbers, function names, local variables, return values, and exception details.

A new run overwrites an existing report with the same name.

---

## How It Works

The core of OX-EXEC-T is Python's `sys.settrace()`.

Python provides tracing hooks that allow a program to observe execution events at the frame level. OX-EXEC-T uses this functionality to inspect what happens while the target script runs.

### Architecture

```text
                 main.py
                    |
                    v
              track_file()
                    |
                    v
                tracker.py
                    |
             sys.settrace()
                    |
                    v
             Execution Events
                    |
                    v
               history[]
                    |
                    v
               recorder.py
                    |
                    v
             Execution Report
```

**`main.py`**

Handles command-line arguments, resolves the target file or project directory, and coordinates execution.

**`tracker.py`**

Installs the tracing function, filters project-local files, inspects Python frames, and records execution information.

**`recorder.py`**

Processes the collected history and writes it into a readable text report.

### Why `sys.settrace()`?

Most debugging approaches focus on breakpoints or manually inserted print statements.

`sys.settrace()` provides a lower-level way to observe Python execution without requiring changes to the target script.

It exposes events such as:

- `call` — A function or code frame is entered.
- `line` — A new line is about to execute.
- `return` — A frame is returning.
- `exception` — An exception is raised in a frame.

This makes it possible to collect execution information automatically.

### The trade-offs

Tracing is useful, but it isn't free.

- **Performance overhead:** Monitoring execution events adds work, especially when many lines execute.
- **Memory usage:** Recording local variable snapshots can consume significant memory during large executions.
- **Thread scope:** `sys.settrace()` in the current implementation tracks the executing thread, not every thread automatically.
- **Runtime-dependent coverage:** Files that never execute cannot produce execution history.

These are important considerations when using execution tracing on larger projects.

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

## Limitations

- Tracing currently applies to the executing thread.
- Only project-local Python files are included in tracking.
- Unexecuted files are not included in the report.
- Package-relative imports are not yet reliably supported by the current execution approach.
- Local variable snapshots are shallow copies; they do not preserve a complete historical copy of mutable objects.
- OX-EXEC-T is an inspection tool, not a sandbox. Only run scripts you trust.

---

\<div align="center">

\<img src="[https://capsule-render.vercel.app/api?type=rect&height=2&color=8A63D2](https://capsule-render.vercel.app/api?type=rect\&height=2\&color=8A63D2)" width="65%" />

### OX-CODEX

**Built by OmneX.**

*Not just the output. The execution behind it.*

[Repository](https://github.com/oxcodexx/OX-EXEC-T) · [Issues](https://github.com/oxcodexx/OX-EXEC-T/issues)

\</div>

