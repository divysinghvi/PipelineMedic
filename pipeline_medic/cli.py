"""CLI entrypoint for PipelineMedic."""

import click
from rich.console import Console
from rich.panel import Panel

console = Console()


@click.group()
def cli():
    """PipelineMedic - Self-healing CI tool powered by Cline + Jenkins."""
    console.print(
        Panel.fit(
            "[bold cyan]PipelineMedic – Self-Healing CI Agent[/bold cyan]",
            border_style="cyan",
        )
    )


@cli.command()
@click.argument("build_url", required=False)
def handle(build_url):
    """Handle a failed Jenkins build and attempt to fix it."""
    console.print("[yellow]Stage 1: handle invoked (stub)[/yellow]")
    if build_url:
        console.print(f"[dim]Build URL: {build_url}[/dim]")


@cli.command()
@click.argument("build_url", required=False)
def fetch_logs(build_url):
    """Fetch logs from a Jenkins build."""
    console.print("[yellow]Stage 1: fetch_logs invoked (stub)[/yellow]")
    if build_url:
        console.print(f"[dim]Build URL: {build_url}[/dim]")


if __name__ == "__main__":
    cli()
