"""Jenkins API client."""

# Stage 1: placeholder


class JenkinsClient:
    """Client for interacting with Jenkins API."""

    def __init__(self, url: str, user: str, token: str):
        """Initialize Jenkins client."""
        self.url = url
        self.user = user
        self.token = token

    def fetch_build_info(self, build_url: str) -> dict:
        """Fetch build information from Jenkins."""
        pass

    def fetch_console_log(self, build_url: str) -> str:
        """Fetch console log from Jenkins build."""
        pass
