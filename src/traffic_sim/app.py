"""Application entrypoint.

Qt applications typically:
- create a QApplication
- create and show the main window
- enter the Qt event loop

The `main()` function returns an integer exit code (Qt's `app.exec()` result).
"""

from __future__ import annotations
import sys
from PySide6.QtGui import QGuiApplication, QIcon
from PySide6.QtWidgets import QApplication

from traffic_sim.paths import asset, asset_file
from traffic_sim.ui.main_window import MainWindow  

def main() -> int:
    # QApplication owns the GUI event loop and global application state.
    app = QApplication(sys.argv)

    # Set a *global* application icon. Some Linux desktop environments use this
    # for the taskbar/dock icon more reliably than per-window icons.
    icon_relpath = "window/traffic-light.jpg"
    if asset(icon_relpath).is_file():
        with asset_file(icon_relpath) as icon_path:
            app.setWindowIcon(QIcon(str(icon_path)))

    # Linux: if you launch via a .desktop file, setting the desktop file name
    # helps the shell group your windows and pick the correct taskbar icon.
    # The value should match the desktop file base name (e.g. traffic-sim.desktop).
    QGuiApplication.setDesktopFileName("traffic-sim")

    # Main window contains the editor (scene/view), palette, and simulation controls.
    window = MainWindow()
    window.show()

    # Blocks until the app is closed.
    return app.exec()

