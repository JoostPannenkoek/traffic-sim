"""Graphics items placed on the editor scene.

These are intentionally simple rectangles for now.
Later you can replace them with:
- custom shapes
- sprites
- lane geometry
- handles for resizing/rotating
"""

from __future__ import annotations

from enum import Enum

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QBrush, QColor, QPen, QPixmap
from PySide6.QtWidgets import QGraphicsItem, QGraphicsPixmapItem, QGraphicsRectItem

from traffic_sim.paths import asset


class ItemKind(str, Enum):
    """Canonical identifiers for palette/editor item types."""
    ROAD = "road"
    CAR = "car"
    BICYCLE = "bicycle"
    MOTORBIKE = "motorbike"


def _try_load_pixmap(relpath: str, target_w: int, target_h: int) -> QPixmap | None:
    """Load a QPixmap from packaged assets.

    We avoid relying on a filesystem path here so this works from wheels/zipapps.
    """

    if not asset(relpath).is_file():
        return None

    try:
        with asset(relpath).open("rb") as f:
            data = f.read()
    except OSError:
        return None

    pixmap = QPixmap()
    if not pixmap.loadFromData(data):
        return None

    # Scale to the item's logical size. KeepAspectRatio avoids distortion.
    return pixmap.scaled(target_w, target_h, Qt.KeepAspectRatio, Qt.SmoothTransformation)


class SnappingPixmapItem(QGraphicsPixmapItem):
    """Movable/selectable pixmap item that snaps to the editor grid."""

    def __init__(self, kind: ItemKind, grid_size: int, pixmap: QPixmap) -> None:
        super().__init__(pixmap)
        self.kind = kind
        self.grid_size = grid_size

        # Center the pixmap on the item's position.
        self.setOffset(-pixmap.width() / 2, -pixmap.height() / 2)

        self.setFlags(
            QGraphicsItem.ItemIsMovable
            | QGraphicsItem.ItemIsSelectable
            | QGraphicsItem.ItemSendsGeometryChanges
        )

    def itemChange(self, change, value):
        if change == QGraphicsItem.ItemPositionChange and self.scene() is not None:
            g = self.grid_size
            p: QPointF = value
            x = round(p.x() / g) * g
            y = round(p.y() / g) * g
            return QPointF(x, y)
        return super().itemChange(change, value)


class TrafficRectItem(QGraphicsRectItem):
    def __init__(
        self,
        kind: ItemKind,
        grid_size: int,
        w_cells: int,
        h_cells: int,
        color: QColor,
    ) -> None:
        """A movable, selectable rectangle that snaps to the editor grid."""
        self.kind = kind
        self.grid_size = grid_size

        w = w_cells * grid_size
        h = h_cells * grid_size
        super().__init__(-w / 2, -h / 2, w, h)

        self.setFlags(
            # Movable/selectable provide basic editor interactions.
            QGraphicsRectItem.ItemIsMovable
            | QGraphicsRectItem.ItemIsSelectable
            | QGraphicsRectItem.ItemSendsGeometryChanges
        )

        # Default rectangle appearance.
        self.setPen(QPen(QColor(60, 60, 60), 2))
        self.setBrush(QBrush(color))

    def itemChange(self, change, value):
        # Snap movement to the grid by intercepting position changes.
        if change == QGraphicsRectItem.ItemPositionChange and self.scene() is not None:
            g = self.grid_size
            p: QPointF = value
            x = round(p.x() / g) * g
            y = round(p.y() / g) * g
            return QPointF(x, y)
        return super().itemChange(change, value)


def create_item(kind: ItemKind, grid_size: int) -> QGraphicsItem:
    """Factory for scene items created from palette drops."""
    
    print("creating sprite item")

    # Logical sizes in grid cells.
    if kind == ItemKind.ROAD:
        w_cells, h_cells = 4, 2
        color = QColor(180, 180, 180)
        image_relpath = "roads/road.png"
    elif kind == ItemKind.CAR:
        w_cells, h_cells = 2, 1
        color = QColor(80, 140, 220)
        image_relpath = "car/green-car.png"
    elif kind == ItemKind.BICYCLE:
        w_cells, h_cells = 1, 1
        color = QColor(80, 200, 120)
        image_relpath = "bike/green-bike.png"
    elif kind == ItemKind.MOTORBIKE:
        w_cells, h_cells = 1, 1
        color = QColor(220, 140, 60)
        image_relpath = "motorbike/green-motorbike.png"
    else:
        w_cells, h_cells = 1, 1
        color = QColor(200, 200, 200)
        image_relpath = ""

    target_w = w_cells * grid_size
    target_h = h_cells * grid_size

    if image_relpath:
        pixmap = _try_load_pixmap(image_relpath, target_w=target_w, target_h=target_h)
        if pixmap is not None:
            return SnappingPixmapItem(kind=kind, grid_size=grid_size, pixmap=pixmap)

    return TrafficRectItem(kind, grid_size, w_cells=w_cells, h_cells=h_cells, color=color)
