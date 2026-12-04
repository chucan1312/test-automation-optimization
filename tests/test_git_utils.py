import subprocess
from testopt.git_utils import (
    get_git_root,
    get_unstaged_files,
    get_staged_files,
    get_untracked_files
)
import pytest


def test_get_git_root_success(tmp_path, monkeypatch):
    subprocess.run(["git", "init", str(tmp_path)],
                   capture_output=True, check=True)

    monkeypatch.chdir(tmp_path)

    assert get_git_root() == tmp_path
    
def test_get_git_root_nested(tmp_path, monkeypatch):
    subprocess.run(["git", "init", str(tmp_path)],
                   capture_output=True, check=True)
    
    nested_dir = tmp_path / "subdir"
    nested_dir.mkdir(parents=True)
    
    monkeypatch.chdir(nested_dir)
    
    assert get_git_root() == tmp_path
    
def test_get_git_root_outside(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    
    assert get_git_root() is None
    
def test_get_git_root_os_error(monkeypatch):
    def fake_run(*args, **kwargs):
        raise OSError("Unable to start process")
    
    monkeypatch.setattr(subprocess, "run", fake_run)
    assert get_git_root() is None
  
@pytest.fixture
def git_repo(tmp_path):
    subprocess.run(
        ["git", "init"],
        cwd=tmp_path,
        capture_output=True,
        check=True
    )

    return tmp_path
    
def test_get_unstaged_files(git_repo):
    file = git_repo / "example.py"
    file.write_text("print('Hello')")

    subprocess.run(
        ["git", "add", "example.py"],
        cwd=git_repo,
        check=True
    )
    
    file.write_text("print('Modified')")
    
    assert get_unstaged_files(git_repo) == ["example.py"]    

def test_get_staged_files(git_repo):
    file = git_repo / "example.py"
    file.write_text("print('Hello')")

    subprocess.run(
        ["git", "add", "example.py"],
        cwd=git_repo,
        check=True
    )

    assert get_staged_files(git_repo) == ["example.py"]
    
def test_get_untracked_files(git_repo):
    file = git_repo / "example.py"
    file.write_text("print('Hello')")

    assert get_untracked_files(git_repo) == ["example.py"]
    
def test_get_unstaged_files_empty(git_repo):
    assert get_unstaged_files(git_repo) == []
    
def test_get_staged_files_empty(git_repo):
    assert get_staged_files(git_repo) == []
    
def test_get_untracked_files_empty(git_repo):
    assert get_untracked_files(git_repo) == []
    
def test_get_untracked_files_ignored(git_repo):    
    gitignore = git_repo/ ".gitignore"
    gitignore.write_text("example.py\n")
    
    subprocess.run(
        ["git", "add", ".gitignore"],
        cwd=git_repo,
        check=True
    )
    
    file1 = git_repo / "example.py"
    file1.write_text("print('Hello')")
    file2 = git_repo / "helper.py"
    file2.write_text("print('Helper')")
    
    assert get_untracked_files(git_repo) == ["helper.py"]
    