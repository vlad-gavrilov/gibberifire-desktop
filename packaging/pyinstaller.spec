# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

project_root = Path(__file__).resolve().parents[1]
src_root = project_root / "src"
entry = src_root / "gibberifire_desktop" / "__main__.py"

block_cipher = None

hiddenimports = collect_submodules("PySide6")
datas = collect_data_files("PySide6")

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

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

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
    bundle_identifier=None,
)
