import time
from pathlib import Path

from cleanup_temp_files import cleanup_temp_files


def test_cleanup_removes_old_files(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    temp_dir = tmp_path / 'temp_images'
    temp_dir.mkdir()
    old_file = temp_dir / 'old.bin'
    old_file.write_bytes(b'old')

    old_time = time.time() - 48 * 60 * 60
    import os
    os.utime(old_file, (old_time, old_time))

    assert cleanup_temp_files(24 * 60 * 60) == 1
    assert not old_file.exists()
