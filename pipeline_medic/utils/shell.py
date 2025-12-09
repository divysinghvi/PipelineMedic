"""Shell command execution utilities."""

import subprocess
from typing import Optional, Tuple


def run(cmd: str, cwd: Optional[str] = None) -> Tuple[int, str, str]:
    """
    Execute a shell command and return the result.

    Args:
        cmd: Shell command to execute
        cwd: Working directory for command execution

    Returns:
        Tuple of (returncode, stdout, stderr)
    """
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True,
        cwd=cwd,
    )

    return result.returncode, result.stdout, result.stderr
