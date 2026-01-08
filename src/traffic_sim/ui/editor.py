"""Grid-based editor canvas.

This uses Qt's QGraphicsScene/QGraphicsView framework:
- QGraphicsScene holds the items (roads, vehicles, etc.)
- QGraphicsView displays the scene and handles interaction

This file implements:
- background grid rendering
- accepting drops from the palette
- snapping dropped items to the grid
"""

from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QBrush, QColor, QDragEnterEvent, QDropEvent, QPainter, QPen
from PySide6.QtWidgets import QApplication, QGraphicsScene, QGraphicsView

from traffic_sim.ui.items import ItemKind, create_item


@dataclass(frozen=True)
class GridConfig:
    """Simple configuration for grid snapping and rendering."""
    size: int = 32


class EditorView(QGraphicsView):
    def __init__(self, grid_size: int = 32) -> None:
        """Create an editor view with a new scene and a fixed grid size.

        Note:
            Qt widgets must not be constructed before a QApplication exists.
            On some platforms, doing so can lead to a segmentation fault.
        """
        if QApplication.instance() is None:
            raise RuntimeError("EditorView requires a QApplication instance. Create QApplication() first.")

        self._grid = GridConfig(size=grid_size)

        # Scene rect is arbitrary for now; you can later expand dynamically.
        scene = QGraphicsScene()
        scene.setSceneRect(-800, -600, 1600, 1200)

        super().__init__(scene)

        self.setRenderHints(QPainter.Antialiasing | QPainter.TextAntialiasing)
        self.setViewportUpdateMode(QGraphicsView.FullViewportUpdate)

        # Enable drag/drop (from the palette) and simple selection.
        self.setAcceptDrops(True)
        self.setDragMode(QGraphicsView.RubberBandDrag)
        self.setBackgroundBrush(QBrush(QColor(245, 245, 245)))

    def grid_size(self) -> int:
        """Return the current grid cell size in scene units (pixels)."""
        return self._grid.size

    def snap(self, pos: QPointF) -> QPointF:
        """Snap an arbitrary scene position to the nearest grid intersection."""
        g = self._grid.size
        x = round(pos.x() / g) * g
        y = round(pos.y() / g) * g
        return QPointF(x, y)

    def drawBackground(self, painter: QPainter, rect) -> None:
        """Draw the light gray background grid behind all items."""
        super().drawBackground(painter, rect)

        g = self._grid.size
        left = int(rect.left()) - (int(rect.left()) % g)
        top = int(rect.top()) - (int(rect.top()) % g)

        lines = []
        x = left
        while x < rect.right():
            lines.append(((x, rect.top()), (x, rect.bottom())))
            x += g

        y = top
        while y < rect.bottom():
            lines.append(((rect.left(), y), (rect.right(), y)))
            y += g

        painter.setPen(QPen(QColor(220, 220, 220), 1))
        for (x1, y1), (x2, y2) in lines:
            painter.drawLine(x1, y1, x2, y2)

    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        # The palette uses text MIME data (the item kind string).
        if event.mimeData().hasText():
            event.acceptProposedAction()
            return
        super().dragEnterEvent(event)

    def dragMoveEvent(self, event) -> None:
        # Allow moving a palette item over the view before dropping.
        if event.mimeData().hasText():
            event.acceptProposedAction()
            return
        super().dragMoveEvent(event)

    def dropEvent(self, event: QDropEvent) -> None:
        # Create an item based on the dropped kind and place it at the snapped position.
        text = event.mimeData().text().strip()
        try:
            kind = ItemKind(text)
        except ValueError:
            event.ignore()
            return

        scene_pos = self.mapToScene(event.position().toPoint())
        snapped = self.snap(scene_pos)

        item = create_item(kind=kind, grid_size=self._grid.size)
        item.setPos(snapped)
        # `self.scene()` should always exist because we created it in __init__.
        self.scene().addItem(item)

        event.acceptProposedAction()
