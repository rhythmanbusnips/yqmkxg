# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Test performance after refactoring"""

import subprocess
import sys
from pathlib import Path

# Get the project root directory (parent of tests directory)
PROJECT_ROOT = Path(__file__).parent.parent


def test_help_command():
    result = subprocess.run(
        [sys.executable, "trade.py", "--help"],
        capture_output=True,
        text=True,
        cwd=str(PROJECT_ROOT),
    )
    assert result.returncode == 0


def test_config_validation():
    result = subprocess.run(
        [sys.executable, "trade.py", "--validate-config"],
        capture_output=True,
        text=True,
        cwd=str(PROJECT_ROOT),
    )
    # Config validation is now silent - just check for successful exit
    assert result.returncode == 0
