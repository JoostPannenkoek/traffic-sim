"""Dutch traffic rules placeholder.

This module is where you can encode Dutch right-of-way logic and behavior.

In a more complete system you'd likely have:
- infrastructure objects (priority roads, traffic lights, yield/stop signs)
- vehicle intent (turning direction)
- conflict resolution at intersections
- a separation between *rule evaluation* and *physics/kinematics*
"""

from __future__ import annotations

from dataclasses import dataclass

from traffic_sim.sim.world import WorldState


@dataclass(frozen=True)
class Action:
    """Proposed change to apply during a simulation tick.

    This is intentionally vague in the template. You might evolve this into:
    - per-entity commands (stop/yield/go)
    - continuous controls (target speed, target heading)
    - discrete maneuvers (change lane, turn left)
    """

    # Placeholder for future rule outputs, e.g. "yield", "stop", "accelerate", "turn".
    kind: str
    entity_index: int


def apply_rules(world: WorldState) -> tuple[Action, ...]:
    """Apply Dutch traffic rule logic.

    Template note:
    - This is where you’ll implement right-of-way, signage, lights, etc.
    - Return a list/tuple of actions for the simulation engine to apply.
    """

    # Placeholder: no rules applied.
    return tuple()
