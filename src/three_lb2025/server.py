"""Development server utilities for the 3LB2025 scaffold."""
from __future__ import annotations

import os
from contextlib import suppress
from typing import Iterable
from wsgiref.simple_server import make_server

from .app import create_app

DEFAULT_HOST = os.environ.get("APP_HOST", "127.0.0.1")
DEFAULT_PORT = int(os.environ.get("APP_PORT", "8000"))


def run(host: str | None = None, port: int | None = None) -> None:
    """Start a simple development server using the standard library."""
    resolved_host = host or DEFAULT_HOST
    resolved_port = port or DEFAULT_PORT
    app = create_app()

    with make_server(resolved_host, resolved_port, app) as server:
        print(f"Serving 3LB2025 on http://{resolved_host}:{resolved_port}")
        with suppress(KeyboardInterrupt):
            server.serve_forever()
        print("Server stopped.")


def collect_routes() -> Iterable[str]:
    """Return the routes exposed by the scaffold for documentation purposes."""
    return ("/", "/health")


__all__ = ["run", "collect_routes", "DEFAULT_HOST", "DEFAULT_PORT"]
