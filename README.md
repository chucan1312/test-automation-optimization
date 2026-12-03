# Test Automation & Optimization Tool

A Python CLI tool designed to help developers run tests more efficiently by automating test execution, identifying relevant tests after code changes, and optimizing execution time.

The project is being built incrementally, with a focus on software engineering, reliability, and performance.

## Features

**Currently implemented (Phase 1)**
- CLI built with Python's `argparse`.
- Execute pytest tests from a specified file or directory.
- Capture standard output, error output, and exit codes.
- Measure total test execution time.
- Handle subprocess launch errors.
- Unit and integration tests for the test runner.

**Planned features**
- Git change detection to identify modified files.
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
git clone https://github.com/YOUR_USERNAME/test-automation-optimization.git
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

Run all tests in the default `tests` directory:

```bash
testopt test
```

Run tests from a specified file or directory:

```bash
testopt test --path tests/test_runner.py
```

View available commands:

```bash
testopt --help
```

TestOpt executes pytest, displays its output, reports the execution time, and returns pytest's exit code.

### Running the Project's Tests

```bash
python -m pytest -q
```

## Current Limitations

- Tests run using the same Python environment as TestOpt. Dependencies for the target project must already be installed.
- Test selection based on Git changes is not yet implemented.
- Tests currently execute sequentially.
- Execution time includes subprocess startup and pytest initialization.
