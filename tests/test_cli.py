import sys
import subprocess
import testopt.cli as cli

def test_changes_success(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["testopt", "changes"])

    monkeypatch.setattr(cli, "get_git_root", lambda: tmp_path)

    monkeypatch.setattr(
        cli,
        "get_changed_files",
        lambda root, base: ["example.py", "helper.py"]
    )

    assert cli.main() == 0

    captured = capsys.readouterr()

    assert "Detected 2 changed files:" in captured.out
    assert "example.py" in captured.out
    assert "helper.py" in captured.out
    assert captured.err == ""
    
def test_changes_empty(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["testopt", "changes"])
    
    monkeypatch.setattr(cli, "get_git_root", lambda: tmp_path)

    monkeypatch.setattr(
        cli,
        "get_changed_files",
        lambda root, base: []
    )

    assert cli.main() == 0

    captured = capsys.readouterr()

    assert "Detected 0 changed files:" in captured.out
    assert captured.err == ""
    
def test_changes_with_base(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["testopt", "changes", "--base", "main"])

    monkeypatch.setattr(cli, "get_git_root", lambda: tmp_path)

    def fake_get_changed_files(root, base):
        assert root == tmp_path
        assert base == "main"
        return ["example.py", "helper.py"]
        
    monkeypatch.setattr(
        cli,
        "get_changed_files",
        fake_get_changed_files
    )

    assert cli.main() == 0

    captured = capsys.readouterr()

    assert "Detected 2 changed files:" in captured.out
    assert "example.py" in captured.out
    assert "helper.py" in captured.out
    assert captured.err == ""
    
def test_changes_no_repo(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["testopt", "changes"])

    monkeypatch.setattr(cli, "get_git_root", lambda: None)

    assert cli.main() == 1

    captured = capsys.readouterr()

    assert "Unable to locate Git repository root" in captured.err
    assert captured.out == ""
    
def test_changes_git_error(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["testopt", "changes"])

    monkeypatch.setattr(cli, "get_git_root", lambda: tmp_path)

    def fake_get_changed_files(root, base):
        raise subprocess.CalledProcessError(
            returncode=128,
            cmd=["git", "diff"],
            stderr="Invalid Git reference"
        )
        
    monkeypatch.setattr(
        cli,
        "get_changed_files",
        fake_get_changed_files
    )

    assert cli.main() == 1

    captured = capsys.readouterr()

    assert "Git error" in captured.err
    assert "Invalid Git reference" in captured.err
    assert captured.out == ""
    
def test_changes_os_error(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["testopt", "changes"])

    monkeypatch.setattr(cli, "get_git_root", lambda: tmp_path)

    def fake_get_changed_files(root, base):
        raise OSError("Unable to start process")
        
    monkeypatch.setattr(
        cli,
        "get_changed_files",
        fake_get_changed_files
    )

    assert cli.main() == 1

    captured = capsys.readouterr()

    assert "Unable to execute Git" in captured.err
    assert "Unable to start process" in captured.err
    assert captured.out == ""
    
def test_test_command_default(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["testopt", "test"])
    
    def fake_run_tests(path):
        assert path == "tests"
        return 0

    monkeypatch.setattr(cli, "run_tests", fake_run_tests)
    
    assert cli.main() == 0

def test_test_command_custom_path(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["testopt", "test", "--path", "example.py"])
    
    def fake_run_tests(path):
        assert path == "example.py"
        return 1

    monkeypatch.setattr(cli, "run_tests", fake_run_tests)
    
    assert cli.main() == 1 