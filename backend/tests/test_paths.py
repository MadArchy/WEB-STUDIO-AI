import os
from pathlib import Path

import pytest

from pathsafe import PathRejected, safe_join, validate_slug


def test_slug_rules():
    assert validate_slug("composed-vantix-digital-pilot") == "composed-vantix-digital-pilot"
    for bad in ("../etc", "C:/Windows", "con", "COM1", "has space", "Upper", "a" * 49, "foo/bar", "foo\\bar"):
        with pytest.raises(PathRejected):
            validate_slug(bad)


def test_rejects_parent_and_absolute_without_reading_outside(tmp_path: Path):
    root = tmp_path / "generated"
    outside = tmp_path / "outside"
    root.mkdir()
    outside.mkdir()
    secret = outside / "secret.txt"
    secret.write_text("no-leer", encoding="utf-8")

    with pytest.raises(PathRejected):
        safe_join(root, "..", "outside", "secret.txt")
    with pytest.raises(PathRejected):
        safe_join(root, str(secret))
    assert secret.read_text(encoding="utf-8") == "no-leer"


def test_rejects_symlink_that_leaves_the_root(tmp_path: Path):
    root = tmp_path / "generated"
    outside = tmp_path / "outside"
    root.mkdir()
    outside.mkdir()
    secret = outside / "secret.txt"
    secret.write_text("fuera", encoding="utf-8")
    link = root / "alias"
    try:
        os.symlink(outside, link, target_is_directory=True)
    except OSError:
        import subprocess
        created = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link), str(outside)],
            capture_output=True,
            text=True,
        )
        if created.returncode != 0:
            pytest.skip("Este entorno no permite crear enlaces ni junctions")
    with pytest.raises(PathRejected):
        safe_join(root, "alias", "secret.txt")
    assert secret.read_text(encoding="utf-8") == "fuera"
