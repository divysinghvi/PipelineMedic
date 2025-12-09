"""Configuration loader for PipelineMedic."""

import json
from pathlib import Path
from typing import Optional

from pydantic import BaseModel

from .constants import CONFIG_FILENAME, DEFAULT_TEST_COMMAND


class PipelineMedicConfig(BaseModel):
    """Configuration model for PipelineMedic."""

    jenkins_url: str
    jenkins_user: str
    jenkins_api_token: str
    repo_url: str
    github_token: str
    test_command: str = DEFAULT_TEST_COMMAND


def load_config(config_path: Optional[str] = None) -> PipelineMedicConfig:
    """
    Load configuration from .pipemedic.json file.

    Args:
        config_path: Optional path to config file. If not provided, looks for
                    .pipemedic.json in current directory.

    Returns:
        PipelineMedicConfig instance

    Raises:
        FileNotFoundError: If config file doesn't exist
    """
    if config_path is None:
        config_path = CONFIG_FILENAME

    config_file = Path(config_path)

    if not config_file.exists():
        raise FileNotFoundError(
            f"Config file not found: {config_path}\n"
            f"Please create a {CONFIG_FILENAME} file in your project root."
        )

    with open(config_file, "r") as f:
        config_data = json.load(f)

    return PipelineMedicConfig(**config_data)
