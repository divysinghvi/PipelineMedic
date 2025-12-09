"""Logging utilities using Rich for pretty output."""

from rich.console import Console

console = Console()


def info(msg: str) -> None:
    """Print an info message in cyan."""
    console.print(f"[cyan]ℹ {msg}[/cyan]")


def warn(msg: str) -> None:
    """Print a warning message in yellow."""
    console.print(f"[yellow]⚠ {msg}[/yellow]")


def error(msg: str) -> None:
    """Print an error message in red."""
    console.print(f"[bold red]✗ {msg}[/bold red]")


def banner(msg: str) -> None:
    """Print a banner message in bold green."""
    console.print(f"[bold green]{'=' * 60}[/bold green]")
    console.print(f"[bold green]{msg}[/bold green]")
    console.print(f"[bold green]{'=' * 60}[/bold green]")
