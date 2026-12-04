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