import os
from pathlib import Path
import sys


def get_app_dir() -> Path:
    onefile_bin = os.environ.get("NUITKA_ONEFILE_BINARY")
    if onefile_bin:
        return Path(onefile_bin).resolve().parent

    if getattr(sys, "frozen", False):
        return Path(sys.argv[0]).resolve().parent

    return Path(__file__).resolve().parent


def main() -> None:
    app_dir = get_app_dir()
    cwd_dir = Path.cwd().resolve()

    # Check the folder containing the .exe itself
    if app_dir.name.lower() != "books":
        print(f"Stopped: file folder is '{app_dir.name}', expected 'books'.")
        print(f"Program path: {app_dir}")
        print(f"Current working directory (cwd): {cwd_dir}")
        print(f"sys.executable: {sys.executable}")
        print(f"sys.argv[0]: {sys.argv[0]}")
        input("Press Enter to exit...")
        return

    deleted_count = 0
    print(f"Check passed. Folder: {app_dir}")

    for subdir in app_dir.rglob("*"):
        if not subdir.is_dir():
            continue

        for file_path in subdir.iterdir():
            if file_path.is_file() and file_path.suffix == ".FON":
                try:
                    file_path.unlink()
                    deleted_count += 1
                    print(f"Deleted: {file_path}")
                except OSError as exc:
                    print(f"Error deleting {file_path}: {exc}")

    print(f"Done. Total .FON files deleted: {deleted_count}")
    input("Press Enter to exit...")


if __name__ == "__main__":
    main()