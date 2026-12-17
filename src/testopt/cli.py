import argparse
import sys
import subprocess
from testopt.runner import run_tests
from testopt.git_utils import get_git_root, get_changed_files

def main():
    parser = argparse.ArgumentParser(
        prog="testopt",
        description="A CLI for test automation and optimization"
    )
    
    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
        title="commands",
        help="Available commands"
    )
    
    test_parser = subparsers.add_parser(
        "test",
        help="Run automated tests using pytest",
        description="Execute pytest tests from a specified file or directory"
    )
    
    test_parser.add_argument(
        "--path",
        default="tests",
        help="Path to a test file or directory (default: %(default)s)" 
    )
    
    changes_parser = subparsers.add_parser(
        "changes",
        help="Get file changes using git",
        description="Compare file changes to a reference base branch"
    )
    
    changes_parser.add_argument(
        "--base",
        help="Base Git reference to compare against"    
    )
    
    args = parser.parse_args()
    
    if args.command == "test":
        return run_tests(args.path)
    
    if args.command == "changes":
        return _handle_changes(args.base)
    
def _handle_changes(base: str | None) -> int:
    root = get_git_root()
    if root is None: 
        print("Error: Unable to locate Git repository root.", file=sys.stderr)
        return 1
        
    try:
        files = get_changed_files(root, base)
        
    except subprocess.CalledProcessError as error:
        print(f"Git error: {error.stderr.strip()}", file=sys.stderr)
        return 1

    except OSError as error:
        print(f"Unable to execute Git: {error}", file=sys.stderr)
        return 1
    
    print(f"Detected {len(files)} changed files:")

    for file in files:
        print(f"  {file}")
            
    return 0