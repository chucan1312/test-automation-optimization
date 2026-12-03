import argparse
from testopt.runner import run_tests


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
    
    args = parser.parse_args()
    
    if args.command == "test":
        return run_tests(args.path)
