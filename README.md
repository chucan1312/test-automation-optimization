# Test Automation & Optimization Tool

A Python CLI tool designed to help developers run tests more efficiently by automating test execution, identifying relevant tests after code changes, and optimizing execution time.

The project is being built incrementally, with a focus on software engineering, reliability, and performance.

## Features

**Currently implemented (Phase 1 & 2)**
- CLI built with Python's argparse.
- Execute pytest tests from a specified file or directory.
- Capture standard output, error output, and exit codes.
- Measure total test execution time.
- Automatically detect the Git repository root.
- Detect staged, unstaged, untracked, and committed changes.
- Support merge-base comparisons against a specified Git reference.
- Handle added, deleted, and renamed files, including filenames containing spaces and Unicode characters.
- Return deduplicated and sorted changed file paths.
- Handle subprocess and Git command failures.
- Unit and integration tests covering test execution, Git operations, and CLI behaviour.

**Planned features**
- Selective test execution based on source code changes.
- Concurrent test execution using multiple workers.
- Test history and performance reporting with SQLite.
- CI/CD integration and performance benchmarking.

## Tech Stack

- **Language:** Python 3.11+
- **Testing:** pytest
- **CLI:** argparse
- **Process execution:** subprocess
- **Packaging:** setuptools
- **Version control:** Git

## Getting Started

### Requirements

- Python 3.11 or newer
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/chucan1312/test-automation-optimization.git
cd test-automation-optimization
```

Create and activate a virtual environment.

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the package:

```bash
python -m pip install -e .
```

### Usage

#### Running tests 

Run all tests in the default `tests` directory:

```bash
testopt test
```

Run tests from a specified file or directory:

```bash
testopt test --path tests/test_runner.py
```
TestOpt executes pytest, displays its output, reports the execution time, and returns pytest's exit code when pytest runs successfully as a subprocess.

#### Detecting changed files

Detect staged, unstaged, and untracked files:

```bash
testopt changes
```

Include committed changes relative to a base branch:

```bash
testopt changes --base main
```

Include committed changes relative to the previous commit:

```bash
testopt changes --base HEAD~1
```

Example output:

```bash
Detected 3 changed files:
  src/testopt/cli.py
  src/testopt/git_utils.py
  tests/test_git_utils.py
```

When a base reference is provided, TestOpt uses Git's merge-base comparison to detect committed changes introduced on the current branch, alongside uncommitted changes.

#### Help

View available commands:

```bash
testopt --help
```
View command-specific arguments:

```bash
testopt changes --help
testopt test --help 
```

### Running the Project's Tests

```bash
python -m pytest -q
```

The project includes 44 automated tests covering the test runner, Git change detection, error handling, and CLI integration.

## Current Limitations

- Tests run using the same Python environment as TestOpt. Dependencies for the target project must already be installed.
- Git change detection requires a valid Git repository.
- Renamed files are represented as deleted and added paths rather than explicit rename relationships.
- Arbitrary non-UTF-8 filenames and certain unusual filenames are not fully supported.
- Test selection based on Git changes is not yet implemented.
- Tests currently execute sequentially.
- Execution time includes subprocess startup and pytest initialization.
