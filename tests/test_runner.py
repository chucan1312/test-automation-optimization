import subprocess
from testopt.runner import run_tests


def test_run_tests_success(monkeypatch):
    def fake_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args=args,
            returncode=0,
            stdout="3 passed",
            stderr=""
        )

    monkeypatch.setattr(subprocess, "run", fake_run)
    result = run_tests("tests")
    assert result == 0
    
def test_run_tests_failure(monkeypatch):
    def fake_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args=args,
            returncode=1,
            stdout="1 failed",
            stderr=""
        )

    monkeypatch.setattr(subprocess, "run", fake_run)
    result = run_tests("tests")
    assert result == 1

def test_run_tests_no_tests(monkeypatch):
    def fake_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args=args,
            returncode=5,
            stdout="no tests ran",
            stderr=""
        )

    monkeypatch.setattr(subprocess, "run", fake_run)
    result = run_tests("tests")
    assert result == 5

def test_run_tests_output(monkeypatch, capsys):
    def fake_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args=args,
            returncode=0,
            stdout="3 passed",
            stderr="Example warning"
        )
    
    monkeypatch.setattr(subprocess, "run", fake_run)
    run_tests("tests")
    captured = capsys.readouterr()
    assert "3 passed" in captured.out
    assert "Example warning" in captured.err
    
def test_run_tests_integration(tmp_path):
    test_file = tmp_path / "test_sample.py"
    test_file.write_text("def test_example(): assert True")
    result = run_tests(str(test_file))
    assert result == 0
    
def test_run_tests_os_error(monkeypatch, capsys):
    def fake_run(*args, **kwargs):
        raise OSError("Unable to start process")
    
    monkeypatch.setattr(subprocess, "run", fake_run)
    results = run_tests("tests")
    captured = capsys.readouterr()
    assert results == 1
    assert "Unable to start process" in captured.err
    
def test_run_tests_integration_failure(tmp_path):
    test_file = tmp_path / "test_sample.py"
    test_file.write_text("def test_example(): assert False")
    result = run_tests(str(test_file))
    assert result == 1