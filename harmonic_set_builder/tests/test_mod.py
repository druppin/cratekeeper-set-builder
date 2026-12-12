"""The Cratekeeper mod: vetted as read-only, its tab loads the library and writes nothing to it."""
import hashlib

from cratekeeper import mods, testing

from harmonic_set_builder.mod import mod, page


def test_mod_is_read_only_and_passes_vetting():
    kept, warnings = mods.vet([mod])
    assert kept == [mod] and not warnings
    assert mod.plan(None) == []


def test_page_loads_library_without_writing(qtbot, tmp_path):
    db = tmp_path / "mixxxdb.sqlite"
    testing.make_db(db, [("/music/a.mp3", 2), ("/music/b.mp3", 0)], "/music")
    before = hashlib.sha256(db.read_bytes()).hexdigest()
    win = page(db, tmp_path / "config", tmp_path / "data")
    from PySide6.QtWidgets import QTabWidget
    tabs = QTabWidget()  # as the dashboard does
    qtbot.addWidget(tabs)
    tabs.addTab(win, mod.name)
    assert not win.isWindow()
    assert len(win.ctrl.library.tracks) == 2
    assert hashlib.sha256(db.read_bytes()).hexdigest() == before
