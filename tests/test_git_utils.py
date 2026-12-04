import subprocess
from testopt.git_utils import get_git_root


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