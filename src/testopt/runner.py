import subprocess
import sys
import time


def run_tests(path: str) -> int:
    start = time.perf_counter()

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", path], 
            capture_output=True, 
            text=True,
            check=False
        )
    except OSError as error:
        print(f"Failed to execute pytest: {error}", file=sys.stderr)
        return 1
        
    end = time.perf_counter()

    elapsed = end - start

    print(result.stdout, end="")
    print(result.stderr, end="", file=sys.stderr)
    print(f"Execution time: {elapsed:.2f}s")

    return result.returncode
