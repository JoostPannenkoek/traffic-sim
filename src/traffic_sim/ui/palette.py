"""Palette widget.

The palette is a simple list of item types the user can drag onto the editor.
We encode the item kind as plain text in QMimeData to keep drag/drop simple.
"""

from __future__ import annotations

from PySide6.QtCore import QMimeData, Qt
from PySide6.QtGui import QDrag
from PySide6.QtWidgets import QListWidget, QListWidgetItem

from traffic_sim.ui.items import ItemKind


class PaletteWidget(QListWidget):
    def __init__(self) -> None:
        """Create a drag source list with the default set of item kinds."""
        super().__init__()
        self._drag_source_name = ""

        self.setSelectionMode(QListWidget.SingleSelection)
        self.setDragEnabled(True)

        for kind in [ItemKind.ROAD, ItemKind.CAR, ItemKind.BICYCLE, ItemKind.MOTORBIKE]:
            item = QListWidgetItem(kind.value)
            item.setData(Qt.UserRole, kind.value)
            self.addItem(item)

    def setDragSourceName(self, name: str) -> None:
        # Hook for future: use this to validate drops from known sources.
        self._drag_source_name = name

    def startDrag(self, supportedActions) -> None:
        # Start a Qt drag operation with MIME text == the selected ItemKind value.
        item = self.currentItem()
        if item is None:
            return

        drag = QDrag(self)
        mime = QMimeData()
        mime.setText(str(item.data(Qt.UserRole)))
        drag.setMimeData(mime)
        drag.exec(Qt.CopyAction)
