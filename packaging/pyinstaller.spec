# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

# PyInstaller injects SPEC (path to this .spec) into the spec namespace
project_root = Path(SPEC).resolve().parents[1]
src_root = project_root / "src"
entry = src_root / "gibberifire_desktop" / "__main__.py"

# PySide6 is handled by PyInstaller's hook; avoid duplicate collection
hiddenimports = []
datas = []

a = Analysis(
    [str(entry)],
    pathex=[str(src_root)],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="Gibberifire",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    name="Gibberifire",
)

app = BUNDLE(
    coll,
    name="Gibberifire.app",
    icon=None,
    bundle_identifier="com.gibberifire.desktop",
)
