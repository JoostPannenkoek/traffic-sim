"""Simulation engine.

Right now this is a very small loop driven by QTimer:
- every tick, read the current scene contents into a `WorldState`
- call the rules engine
- (future) apply returned actions back onto the scene
"""

from __future__ import annotations

from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtWidgets import QGraphicsScene

from traffic_sim.rules.dutch import apply_rules
from traffic_sim.sim.world import Entity, WorldState


class SimulationEngine(QObject):
    """Runs the simulation loop and coordinates between UI and rules."""
    stateChanged = Signal(bool)

    def __init__(self, scene: QGraphicsScene | None, step_ms: int = 100) -> None:
        """Create a simulation engine.

        Args:
            scene: Scene containing editor items; may be None during teardown.
            step_ms: Simulation tick interval in milliseconds.
        """
        super().__init__()
        self._scene = scene
        self._timer = QTimer(self)
        self._timer.setInterval(step_ms)
        self._timer.timeout.connect(self.step)

    def start(self) -> None:
        """Start stepping until stopped."""
        if self._timer.isActive():
            return
        self._timer.start()
        self.stateChanged.emit(True)

    def stop(self) -> None:
        """Stop stepping."""
        if not self._timer.isActive():
            return
        self._timer.stop()
        self.stateChanged.emit(False)

    def step(self) -> None:
        """Perform one simulation tick."""
        if self._scene is None:
            return
        # Extract a minimal world-state from the scene.
        entities: list[Entity] = []
        for item in self._scene.items():
            kind = getattr(item, "kind", None)
            if kind is None:
                continue
            pos = item.scenePos()
            entities.append(Entity(kind=str(kind.value) if hasattr(kind, "value") else str(kind), x=pos.x(), y=pos.y()))

        world = WorldState(entities=tuple(entities))
        # Rule engine returns proposed actions. Applying them is the next step.
        _actions = apply_rules(world)
        # Template intentionally does not apply actions yet.
