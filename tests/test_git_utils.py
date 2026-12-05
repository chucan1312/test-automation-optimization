import subprocess
from testopt.git_utils import (
    get_git_root,
    get_unstaged_files,
    get_staged_files,
    get_untracked_files,
    get_committed_files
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
        ["git", "init", "-b", "main"],
        cwd=tmp_path,
        capture_output=True,
        check=True
    )
    
    subprocess.run(
        ["git", "config", "user.name", "Test User"],
        cwd=tmp_path,
        check=True
    )

    subprocess.run(
        ["git", "config", "user.email", "test@example.com"],
        cwd=tmp_path,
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
    
def _commit_all(repo, message):
    subprocess.run(
        ["git", "add", "."],
        cwd=repo,
        check=True
    )

    subprocess.run(
        ["git", "commit", "-m", message],
        cwd=repo,
        capture_output=True,
        check=True
    )
    
def test_get_committed_files(git_repo):
    file = git_repo / "example.py"
    file.write_text("Original content")

    _commit_all(git_repo, "Initial commit")

    file.write_text("Modified content")

    _commit_all(git_repo, "Modify example")

    assert get_committed_files(git_repo, "HEAD~1") == ["example.py"]
    
def test_get_committed_files_empty(git_repo):
    file = git_repo / "example.py"
    file.write_text("Content")

    _commit_all(git_repo, "Initial commit")
    
    assert get_committed_files(git_repo, "HEAD") == []
    
def test_get_committed_files_added(git_repo):
    file1 = git_repo / "first.py"
    file1.write_text("First file content")

    _commit_all(git_repo, "Initial commit")
    
    file2 = git_repo / "second.py"
    file2.write_text("Second file content")

    _commit_all(git_repo, "Second commit")
    
    assert get_committed_files(git_repo, "HEAD~1") == ["second.py"]
    
def test_get_committed_files_deleted(git_repo):
    file = git_repo / "example.py"
    file.write_text("Original content")

    _commit_all(git_repo, "Initial commit")

    file.unlink()

    _commit_all(git_repo, "Delete example")

    assert get_committed_files(git_repo, "HEAD~1") == ["example.py"]
    
def test_get_committed_files_invalid_base(git_repo):
    file = git_repo / "example.py"
    file.write_text("Original content")

    _commit_all(git_repo, "Initial commit")
    
    with pytest.raises(subprocess.CalledProcessError):
        get_committed_files(git_repo, "nonexistent-branch")
        
def test_get_committed_files_diverged_branch(git_repo, tmp_path):
    file = git_repo / "example.py"
    file.write_text("Example content")

    _commit_all(git_repo, "Initial commit")
    
    subprocess.run(
        ["git", "checkout", "-b", "feature"],
        cwd=tmp_path,
        capture_output=True,
        check=True
    )
    
    feature_file = git_repo / "feature.py"
    feature_file.write_text("Feature content")

    _commit_all(git_repo, "Add feature")
    
    subprocess.run(
        ["git", "switch", "main"],
        cwd=tmp_path,
        capture_output=True,
        check=True
    )
    
    main_file = git_repo / "main.py"
    main_file.write_text("Main content")
    
    _commit_all(git_repo, "Add main file")
    
    subprocess.run(
        ["git", "switch", "feature"],
        cwd=git_repo,
        capture_output=True,
        check=True
    )
    
    assert get_committed_files(git_repo, "main") == ["feature.py"]