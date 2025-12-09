"""
Quick Start Guide - PipelineMedic Stage 1
==========================================

This guide will help you get started with PipelineMedic Stage 1.

Step 1: Installation
--------------------

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# venv\Scripts\activate   # On Windows

# Install PipelineMedic in editable mode
pip install -e .

Step 2: Configuration
---------------------

# Copy the example configuration
cp .pipemedic.json.example .pipemedic.json

# Edit the configuration with your actual values
# Required fields:
#   - jenkins_url: Your Jenkins server URL
#   - jenkins_user: Your Jenkins username
#   - jenkins_api_token: Your Jenkins API token
#   - repo_url: Your GitHub repository URL
#   - github_token: Your GitHub personal access token
#   - test_command: Command to run tests (default: pytest -q)

Step 3: Basic Usage
-------------------

# View help
pipeline-medic --help

# View help for specific command
pipeline-medic handle --help
pipeline-medic fetch-logs --help

# Run commands (Stage 1 stubs)
pipeline-medic handle https://jenkins.example.com/job/test/123
pipeline-medic fetch-logs https://jenkins.example.com/job/test/123

Step 4: Testing
---------------

# Run unit tests
pytest tests/ -v

# Run verification script
python3 verify_stage1.py

Step 5: Development
-------------------

# The project uses the following structure:

pipeline_medic/
├── cli.py              # CLI entrypoint (IMPLEMENTED)
├── core/
│   ├── config.py       # Config loader (IMPLEMENTED)
│   ├── constants.py    # Constants (IMPLEMENTED)
│   └── orchestrator.py # Main orchestrator (PLACEHOLDER)
├── jenkins/
│   ├── api.py          # Jenkins API client (PLACEHOLDER)
│   └── parser.py       # Log parser (PLACEHOLDER)
├── cline/
│   ├── driver.py       # Cline driver (PLACEHOLDER)
│   └── prompt_builder.py # Prompt builder (PLACEHOLDER)
├── repro/
│   └── reproducer.py   # Test reproducer (PLACEHOLDER)
├── gitops/
│   ├── repo.py         # Git operations (PLACEHOLDER)
│   └── pr.py           # PR management (PLACEHOLDER)
└── utils/
    ├── logger.py       # Logging (IMPLEMENTED)
    ├── shell.py        # Shell utilities (IMPLEMENTED)
    └── fs.py           # File utilities (PARTIAL)

Stage 1 Functionality:
---------------------

✅ IMPLEMENTED:
- CLI with click and rich
- Configuration loading with pydantic
- Logging utilities with colored output
- Shell command execution wrapper
- Project structure and packaging

❌ NOT IMPLEMENTED (Future Stages):
- Jenkins API integration
- Log parsing
- Cline CLI integration
- Test reproduction
- Git operations
- PR creation

Example: Using the utilities
-----------------------------

from pipeline_medic.utils import logger, shell
from pipeline_medic.core.config import load_config

# Logging
logger.banner("Starting PipelineMedic")
logger.info("Processing build...")
logger.warn("Something might be wrong")
logger.error("Build failed!")

# Shell commands
returncode, stdout, stderr = shell.run("ls -la")
print(f"Command returned: {returncode}")

# Config loading
config = load_config()
print(f"Jenkins URL: {config.jenkins_url}")

Next Steps:
-----------

Stage 1 is complete! The foundation is ready for:
- Stage 2: Jenkins integration and log parsing
- Stage 3: Cline CLI integration
- Stage 4: Test reproduction and verification
- Stage 5: PR automation and GitOps

For more information, see:
- README.md - Project overview
- STAGE1_COMPLETE.md - Detailed completion report
- IMPLEMENTATION_SUMMARY.py - Quick implementation summary
"""

if __name__ == "__main__":
    print(__doc__)
