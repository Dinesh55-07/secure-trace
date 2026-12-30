import os
import time
from pathlib import Path


DIRECTORIES = ("temp_images", "uploads")
MAX_AGE_SECONDS = 24 * 60 * 60


def cleanup_temp_files(max_age_seconds=MAX_AGE_SECONDS):
    cutoff = time.time() - max_age_seconds
    removed = 0

    for directory_name in DIRECTORIES:
        directory = Path(directory_name)
        if not directory.exists():
            continue
        for path in directory.rglob("*"):
            if path.is_file() and path.stat().st_mtime < cutoff:
                path.unlink()
                removed += 1

    return removed


if __name__ == "__main__":
    print(f"Removed {cleanup_temp_files()} temporary files")
