"""The set builder as a Cratekeeper mod: its window becomes a dashboard tab.

It claims nothing in the Mixxx database and writes nothing there. It reads the library through
Cratekeeper (`cratekeeper.db.connect`, read-only) and keeps its sets and analysis in its own files,
the same ones the standalone app uses.
"""
from __future__ import annotations

from pathlib import Path

from cratekeeper.mods import Owns


def data_dirs() -> tuple[Path, Path]:
    """(config dir, data dir) of the standalone app, so sets made there show up here too."""
    from PySide6.QtCore import QStandardPaths

    # shortcut: mirrors Qt's AppConfig/AppDataLocation for org "HarmonicSetBuilder"; checked on Linux only.
    sub = Path("HarmonicSetBuilder", "Harmonic Set Builder")
    loc = QStandardPaths.writableLocation
    return (Path(loc(QStandardPaths.GenericConfigLocation)) / sub,
            Path(loc(QStandardPaths.GenericDataLocation)) / sub)


def page(db_path, config_dir: Path, data_dir: Path):
    from PySide6.QtWidgets import QApplication

    from .data.config import Config
    from .ui import theme
    from .ui.controller import Controller
    from .ui.main_window import MainWindow

    ctrl = Controller(Config(config_dir / "config.json"), data_dir)
    win = MainWindow(ctrl)
    theme.apply(win)  # on this tab only, not the whole dashboard
    ctrl.load_initial()
    ctrl.refresh_library(str(db_path))  # Cratekeeper's library wins over the app's saved choice
    QApplication.instance().aboutToQuit.connect(win.close)  # a tab gets no close event: save the set on quit
    return win


class SetBuilder:
    name, version = "set-builder", "0.2.0"
    owns = Owns()  # read-only

    def plan(self, con):
        return []

    def page(self):
        from cratekeeper.host import load_config

        return page(load_config().mixxx_db, *data_dirs())


mod = SetBuilder()
