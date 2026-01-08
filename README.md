# Traffic Simulator (NL) — Template

This is a starter template for a traffic situation editor + simulator focused on Dutch traffic rules.

## TODO

- make drawing order (road - vehicle) for now

## Why this framework

**Recommended GUI framework: Qt via PySide6**.

It’s a good fit because:
- **Drag/drop + grid editing** are first-class with `QGraphicsScene/QGraphicsView`.
- **Widgets** (toolbars, docks, property panels) make it easy to evolve toward an editor.
- **Timer-driven simulation** is straightforward with `QTimer`.
- PySide6 is **LGPL** and works well on Linux/Windows/macOS.

Alternatives (when you might choose them):
- **Godot**: excellent 2D editor-like workflows and physics; not Python-first.
- **pygame**: great for custom rendering; you’ll rebuild UI/editor ergonomics yourself.
- **Kivy**: nice touch UI; less natural for a classic “CAD/editor” style grid scene.

## Quickstart

Create/activate a venv, then install editable:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

Run:

```bash
traffic-sim
# or
python -m traffic_sim
```

## What you get

- A main window with:
  - A **grid canvas** (scene) where items snap to a configurable grid.
  - A **palette** you can drag items from (Road, Car, Bicycle, Motorbike).
  - Start/Stop **simulation controls** (a timer that calls a step function).

## Where to extend

- Add new item types: `src/traffic_sim/ui/items.py`
- Editor behavior (drag/drop, snapping): `src/traffic_sim/ui/editor.py`
- Simulation model + stepping: `src/traffic_sim/sim/world.py`, `src/traffic_sim/sim/engine.py`
- Dutch rules placeholders: `src/traffic_sim/rules/dutch.py`

A realistic “Dutch rules” implementation usually needs:
- Priority logic: right-of-way, signs, traffic lights.
- Conflict detection at intersections.
- Speed/acceleration constraints for different vehicle classes.
- Intent (turn left/right/straight) and yielding behavior.

This template keeps that **as stubs** so you can grow it without fighting the GUI.
