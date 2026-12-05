import subprocess
from pathlib import Path


def get_git_root() -> Path | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0: 
            return None
        
        return Path(result.stdout.strip())
    except OSError:
        return None
    
def get_unstaged_files(root: Path) -> list[str]:
    return _run_git(root, ["diff", "--name-only"])

def get_staged_files(root: Path) -> list[str]:
    return _run_git(root, ["diff", "--cached", "--name-only"])

def get_untracked_files(root: Path) -> list[str]:
    return _run_git(root, ["ls-files", "--others", "--exclude-standard"])

def _run_git(root: Path, args: list[str]) -> list[str]:
    result = subprocess.run(
        ["git", *args],
        cwd=root,
        capture_output=True,
        text=True,
        check=True
    )
        
    return result.stdout.splitlines()

def get_committed_files(root: Path, base: str) -> list[str]:
    return _run_git(root, ["diff", f"{base}...HEAD", "--name-only"])