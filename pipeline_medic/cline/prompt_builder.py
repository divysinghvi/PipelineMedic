"""Prompt builder for Cline."""

# Stage 1: placeholder


class PromptBuilder:
    """Build prompts for Cline based on failure information."""

    def build_fix_prompt(self, error_info: dict, context: str) -> str:
        """Build a prompt to fix the identified error."""
        pass

    def build_diagnostic_prompt(self, log: str) -> str:
        """Build a prompt to diagnose the failure."""
        pass
