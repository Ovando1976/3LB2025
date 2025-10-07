"""Entry points for the 3LB2025 scaffold."""
from __future__ import annotations

from .app import create_app
from .server import DEFAULT_HOST, DEFAULT_PORT, collect_routes, run

__all__ = [
    "create_app",
    "run",
    "collect_routes",
    "DEFAULT_HOST",
    "DEFAULT_PORT",
    "__version__",
    "main",
]

__version__ = "0.1.0"


def main() -> None:
    """CLI entry point used by ``python -m three_lb2025`` and the uv scripts."""
    run()
