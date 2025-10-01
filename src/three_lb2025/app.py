"""Core WSGI application for the 3LB2025 service."""
from __future__ import annotations

import json
from typing import Callable, Iterable, Tuple
from wsgiref.util import setup_testing_defaults

StartResponse = Callable[[str, list[Tuple[str, str]]], Callable[[bytes], None] | None]


def create_app() -> Callable[[dict, StartResponse], Iterable[bytes]]:
    """Build and return the WSGI application callable.

    The application exposes two simple routes:
      * ``/`` renders a welcome payload for quick manual testing.
      * ``/health`` returns a JSON document for automated health checks.
    """

    def application(environ: dict, start_response: StartResponse) -> Iterable[bytes]:
        setup_testing_defaults(environ)
        path = environ.get("PATH_INFO", "/")

        if path in {"", "/"}:
            payload = json.dumps({"app": "3LB2025", "message": "ready"}).encode("utf-8")
            start_response("200 OK", [("Content-Type", "application/json"), ("Content-Length", str(len(payload)))])
            return [payload]

        if path == "/health":
            payload = json.dumps({"status": "ok"}).encode("utf-8")
            start_response("200 OK", [("Content-Type", "application/json"), ("Content-Length", str(len(payload)))])
            return [payload]

        payload = json.dumps({"detail": "Not Found"}).encode("utf-8")
        start_response("404 Not Found", [("Content-Type", "application/json"), ("Content-Length", str(len(payload)))])
        return [payload]

    return application


__all__ = ["create_app"]
