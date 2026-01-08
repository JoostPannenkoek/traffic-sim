"""Simulation state model.

This template keeps the simulation data model extremely small.
The GUI currently stores objects as QGraphicsItems; during each sim step we
extract a snapshot (`WorldState`) for rules/logic to consume.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Entity:
    """A minimal representation of an object in the world."""
    kind: str
    x: float
    y: float


@dataclass(frozen=True)
class WorldState:
    """Immutable snapshot of the current world."""
    entities: tuple[Entity, ...]
