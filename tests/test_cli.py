import subprocess
import sys
import pytest

def test_cli_invalid_report():
    result = subprocess.run(
        [sys.executable, "-m", "src.cli", "--files", "x.csv", "--report", "unknown"],
        capture_output=True,
        text=True
    )

    assert result.returncode != 0
    assert "unknown report" in result.stderr.lower()
