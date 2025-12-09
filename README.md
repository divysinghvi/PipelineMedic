# PipelineMedic

**Self-healing CI tool powered by Cline + Jenkins**

PipelineMedic automatically diagnoses and fixes Jenkins pipeline failures using AI-powered CLI automation with Cline.

## Current Status: Stage 1 - Foundation

This is the foundational stage of PipelineMedic. The current implementation includes:

### ✅ Stage 1 Capabilities

- **CLI Skeleton**: Command-line interface with `click` and `rich`
- **Config Loader**: Pydantic-based configuration management
- **Logging System**: Rich-formatted logging utilities
- **Folder Structure**: Complete project organization
- **Package Setup**: Python packaging with `pyproject.toml`

### 🏗️ Project Structure

```
pipeline_medic/
├── cli.py                   # CLI entrypoint
├── core/
│   ├── orchestrator.py      # Main workflow orchestration (placeholder)
│   ├── config.py            # Configuration loader
│   └── constants.py         # Project constants
├── jenkins/
│   ├── api.py              # Jenkins API client (placeholder)
│   └── parser.py           # Log parser (placeholder)
├── cline/
│   ├── driver.py           # Cline CLI driver (placeholder)
│   └── prompt_builder.py   # Prompt builder (placeholder)
├── repro/
│   └── reproducer.py       # Test reproducer (placeholder)
├── gitops/
│   ├── repo.py             # Git operations (placeholder)
│   └── pr.py               # PR management (placeholder)
└── utils/
    ├── shell.py            # Shell command utilities
    ├── fs.py               # Filesystem utilities
    └── logger.py           # Logging utilities
```

## Installation

Install PipelineMedic in editable mode:

```bash
pip install -e .
```

Or with development dependencies:

```bash
pip install -e ".[dev]"
```

## Usage

Run the CLI to see available commands:

```bash
pipeline-medic --help
```

### Available Commands (Stage 1 - Stubs)

```bash
# Handle a failed Jenkins build
pipeline-medic handle <build_url>

# Fetch logs from a Jenkins build
pipeline-medic fetch-logs <build_url>
```

## Configuration

Create a `.pipemedic.json` file in your project root:

```json
{
  "jenkins_url": "https://jenkins.example.com",
  "jenkins_user": "your-username",
  "jenkins_api_token": "your-api-token",
  "repo_url": "https://github.com/owner/repo",
  "github_token": "your-github-token",
  "test_command": "pytest -q"
}
```

## Development

This project uses:
- **Click** for CLI
- **Rich** for beautiful terminal output
- **Pydantic** for configuration validation
- **PyGithub** for GitHub API integration (future)
- **Requests** for HTTP requests (future)

## Next Stages

- **Stage 2**: Jenkins integration and log parsing
- **Stage 3**: Cline CLI integration
- **Stage 4**: Test reproduction and verification
- **Stage 5**: PR automation and GitOps

## License

MIT License - see LICENSE file for details
