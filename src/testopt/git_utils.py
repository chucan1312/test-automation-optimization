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
    return _run_git(root, ["diff", "--name-only", "-z", "--no-renames"])

def get_staged_files(root: Path) -> list[str]:
    return _run_git(root, ["diff", "--cached", "--name-only", "-z", "--no-renames"])

def get_untracked_files(root: Path) -> list[str]:
    return _run_git(root, ["ls-files", "--others", "--exclude-standard", "-z"])

def _run_git(root: Path, args: list[str]) -> list[str]:
    result = subprocess.run(
        ["git", *args],
        cwd=root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True
    )
        
    output = result.stdout.split("\0")
    
    # Remove empty filename 
    return [filename for filename in output if filename]

def get_committed_files(root: Path, base: str) -> list[str]:
    return _run_git(root, ["diff", f"{base}...HEAD", "--name-only", "-z", "--no-renames"])

def get_changed_files(root: Path, base: str | None = None) -> list[str]:
    changed_files = set()
    
    changed_files.update(get_unstaged_files(root))
    changed_files.update(get_staged_files(root))
    changed_files.update(get_untracked_files(root))
    
    if base is not None:
        changed_files.update(get_committed_files(root, base))
    
    return sorted(changed_files)