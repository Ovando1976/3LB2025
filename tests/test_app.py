"""Smoke tests for the 3LB2025 scaffold."""
from __future__ import annotations

import json
from typing import Any, Dict

import pytest

from three_lb2025.app import create_app


def call_app(path: str) -> tuple[str, Dict[str, str], bytes]:
    app = create_app()
    status_container: list[str] = []
    headers_container: list[tuple[str, str]] = []

    def start_response(status: str, headers: list[tuple[str, str]]) -> None:
        status_container.append(status)
        headers_container.extend(headers)

    environ: Dict[str, Any] = {
        "REQUEST_METHOD": "GET",
        "PATH_INFO": path,
        "SERVER_NAME": "testserver",
        "SERVER_PORT": "80",
        "wsgi.url_scheme": "http",
    }

    body = b"".join(app(environ, start_response))
    return status_container[0], dict(headers_container), body


@pytest.mark.parametrize("path", ["/", "/health"])
def test_health_endpoints_return_success(path: str) -> None:
    status, headers, body = call_app(path)
    assert status == "200 OK"
    assert headers["Content-Type"] == "application/json"
    payload = json.loads(body.decode("utf-8"))
    assert payload


def test_unknown_route_returns_404() -> None:
    status, headers, body = call_app("/missing")
    assert status == "404 Not Found"
    assert headers["Content-Type"] == "application/json"
    payload = json.loads(body.decode("utf-8"))
    assert payload["detail"] == "Not Found"
