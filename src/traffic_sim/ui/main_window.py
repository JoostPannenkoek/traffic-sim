"""Main Qt window.

This is the shell of the editor:
- central widget: the grid-based editor view
- dock: palette of placeable objects
- toolbar: simulation start/stop controls
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QDockWidget, QGraphicsScene, QMainWindow, QToolBar
from PySide6.QtGui import QIcon

from traffic_sim.sim.engine import SimulationEngine
from traffic_sim.ui.palette import PaletteWidget
from traffic_sim.ui.editor import EditorView
from traffic_sim.paths import asset, asset_file


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        
        super().__init__()
        self.setWindowTitle("Traffic Sim (NL)")
        self.setGeometry(100, 100, 1000, 700)

        # set an app icon.
        # `asset_file()` yields a real filesystem Path (needed by some Qt APIs).
        icon_relpath = "window/traffic-light.jpg"
        if asset(icon_relpath).is_file():
            with asset_file(icon_relpath) as icon_path:
                self.setWindowIcon(QIcon(str(icon_path)))
        else:
            # Keep the default icon if no asset is present yet.
            self.setWindowIcon(QIcon())

        # The editor is a QGraphicsView with a backing QGraphicsScene.
        self.editor = EditorView(grid_size=32)
        self.setCentralWidget(self.editor)

        # Palette items can be dragged onto the editor.
        self.palette = PaletteWidget()
        palette_dock = QDockWidget("Palette", self)
        palette_dock.setObjectName("PaletteDock")
        palette_dock.setWidget(self.palette)
        palette_dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        self.addDockWidget(Qt.LeftDockWidgetArea, palette_dock)

        # The simulation engine reads the scene and performs time steps.
        scene = self.editor.scene()
        if scene is None:
            # Defensive: QGraphicsView should have a scene, but ensure it's never None.
            scene = QGraphicsScene()
            self.editor.setScene(scene)
        self.engine = SimulationEngine(scene=scene)
        self.engine.stateChanged.connect(self._on_engine_state_changed)

        toolbar = QToolBar("Simulation", self)
        self.addToolBar(toolbar)

        self.action_start = toolbar.addAction("Start")
        self.action_stop = toolbar.addAction("Stop")
        self.action_stop.setEnabled(False)

        # Hook up UI actions to the simulation engine.
        self.action_start.triggered.connect(self.engine.start)
        self.action_stop.triggered.connect(self.engine.stop)

        self.statusBar().showMessage("Drag items from the palette onto the grid")

        # Currently unused, but kept as a hook if you later validate drag sources.
        self.palette.setDragSourceName("traffic_sim.palette")

    def _on_engine_state_changed(self, running: bool) -> None:
        # Reflect simulation state in the UI.
        self.action_start.setEnabled(not running)
        self.action_stop.setEnabled(running)
        self.statusBar().showMessage("Simulation running" if running else "Simulation stopped")
