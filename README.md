# 3LB2025 Scaffold

This repository provides the initial scaffolding for a Python 3.12 web service. The stack is intentionally lightweight and based entirely on the Python standard library so it can operate without third-party downloads in restricted environments.

## Stack Overview

- **Application runtime:** Python 3.12 with a WSGI application built on `wsgiref`.
- **Dependency management:** [`uv`](https://github.com/astral-sh/uv) with a `pyproject.toml` manifest and `uv.lock` lockfile.
- **App layout:** Source code lives in `src/three_lb2025` with a `create_app` factory and a CLI entry point exposed via `uv run 3lb2025`, `uv run three-lb2025`, or `python -m three_lb2025`.
- **Testing framework:** [Pytest](https://docs.pytest.org/) configured through the `pyproject.toml` section `tool.pytest.ini_options` with smoke tests stored under `tests/`.

## Getting Started

1. Ensure Python 3.12+ is available.
2. (Optional but recommended) Create a virtual environment: `uv venv` or `python -m venv .venv`.
3. Sync the project environment (installs optional development dependencies you add later):
   ```bash
   uv sync
   ```
4. Run the development server with any of the console scripts. For example:
   ```bash
   uv run 3lb2025
   ```
   The service defaults to `http://127.0.0.1:8000` and exposes `/` and `/health` routes.

## Testing

Execute the smoke suite with Pytest:

```bash
uv run pytest
```

If Pytest is not already installed, you can add it to your environment via `uv pip install pytest`.

## Project Structure

```
.
├── pyproject.toml   # Project metadata and scripts
├── uv.lock          # Resolved dependency graph
├── src/three_lb2025 # Application package
│   ├── __init__.py
│   ├── __main__.py
│   ├── app.py
│   └── server.py
├── tests            # Pytest-based smoke tests
│   └── test_app.py
└── README.md        # Stack documentation and usage notes
```

This scaffold is ready to accept additional modules, routers, or integrations as the bakery project grows.
