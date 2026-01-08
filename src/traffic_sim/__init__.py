"""traffic_sim package.

This module exposes package-level metadata (currently only `__version__`).

Template behavior:
- In a development checkout, we try to read the version from `pyproject.toml`.
- In an installed package, we prefer the distribution metadata.
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version as _dist_version
from pathlib import Path

__all__ = ["__version__"]


def _read_version_from_pyproject() -> str | None:
	try:
		import tomllib  # Python 3.11+
	except Exception:
		return None

	# Repo layout is: <root>/src/traffic_sim/__init__.py
	# So pyproject.toml (if present) is at <root>/pyproject.toml.
	pyproject = Path(__file__).resolve().parents[2] / "pyproject.toml"
	if not pyproject.exists():
		return None

	try:
		data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
		return str(data["project"]["version"])
	except Exception:
		return None


def _read_version_from_metadata() -> str | None:
	# Prefer installed metadata when available (works for wheels/sdist installs).
	try:
		return _dist_version("traffic-sim")
	except PackageNotFoundError:
		return None


__version__ = (
	_read_version_from_pyproject()
	or _read_version_from_metadata()
	or "0.0.0+unknown"
)
