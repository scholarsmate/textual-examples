"""Version utilities."""

from pathlib import Path


def get_version() -> str:
    """Get application version from VERSION file.

    Reads from the repository root VERSION file.
    Falls back to a local copy for installed packages.
    """
    # Try local copy first (for installed packages)
    version_file_installed = Path(__file__).parent / "VERSION"
    if version_file_installed.exists():
        return version_file_installed.read_text(encoding="utf-8").strip()

    # Root VERSION (development: tui_common -> src -> budget-app -> packages -> root)
    version_file_root = Path(__file__).resolve().parents[4] / "VERSION"
    if version_file_root.exists():
        return version_file_root.read_text(encoding="utf-8").strip()

    return "unknown"
