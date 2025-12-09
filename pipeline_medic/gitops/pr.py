"""Pull request management."""

# Stage 1: placeholder


class PRManager:
    """Manage GitHub pull requests."""

    def __init__(self, repo_url: str, token: str):
        """Initialize PR manager."""
        self.repo_url = repo_url
        self.token = token

    def create_pr(self, branch: str, title: str, body: str) -> str:
        """Create a pull request."""
        pass

    def add_comment(self, pr_number: int, comment: str) -> None:
        """Add a comment to a PR."""
        pass
