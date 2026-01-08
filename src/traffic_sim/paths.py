"""Path and resource helpers.

In Python you generally *don't* want to rely on the current working directory (CWD),
because it changes depending on how the app is launched.

This module provides:
- stable paths to the installed package (works everywhere)
- a best-effort way to locate the repo root during development
- a safe way to access packaged assets via `importlib.resources`

Notes on assets:
- When installed as a wheel, assets may live inside the wheel and may not have a
  stable filesystem path.
- Use `asset_file(...)` (context manager) when you specifically need a real file
  path (e.g. some Qt APIs).
"""

from __future__ import annotations

from contextlib import contextmanager
from importlib import resources
from pathlib import Path
from typing import Iterator

# Filesystem locations
PACKAGE_ROOT: Path = Path(__file__).resolve().parent           # .../traffic_sim
SRC_ROOT: Path = PACKAGE_ROOT.parent                           # .../src


def repo_root() -> Path | None:
    """Best-effort repo root.

    Returns the directory containing `pyproject.toml` if it can be found by
    walking upwards from this package.

    This is primarily useful in a development checkout.
    """

    for parent in PACKAGE_ROOT.parents:
        if (parent / "pyproject.toml").exists():
            return parent
    return None


# Assets access
_ASSETS_PKG = "traffic_sim.assets"


def assets_root() -> resources.abc.Traversable:
    """Return a Traversable representing the root of the packaged assets."""

    return resources.files(_ASSETS_PKG)


def asset(relpath: str) -> resources.abc.Traversable:
    """Return a Traversable for an asset relative to the assets root."""

    return assets_root().joinpath(relpath)


@contextmanager
def asset_file(relpath: str) -> Iterator[Path]:
    """Yield a real filesystem Path for an asset.

    Use this when an API requires a filename (common in GUI frameworks).

    Example:
        from PySide6.QtGui import QIcon
        from traffic_sim.paths import asset_file

        with asset_file("icons/app.png") as p:
            window.setWindowIcon(QIcon(str(p)))
    """

    traversable = asset(relpath)
    # `as_file` copies to a temp location if needed (e.g. when running from a zip).
    with resources.as_file(traversable) as path:
        yield path
