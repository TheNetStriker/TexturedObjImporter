"""Path helpers for resolving absolute/relative file paths against the
FreeCAD document file location."""

from pathlib import Path


def doc_dir(document):
    """Return the directory of the saved FCStd file, or None if unsaved."""
    fname = getattr(document, "FileName", "")
    if fname:
        return Path(fname).parent
    return None


def to_relative(path, base_dir):
    """Convert *path* to a string relative to *base_dir* if possible.
    Returns the original path unchanged if *base_dir* is None, the path is
    empty, or the path cannot be made relative (e.g. different drive)."""
    if not path or not base_dir:
        return path
    try:
        return str(Path(path).relative_to(base_dir))
    except ValueError:
        # Path is on a different drive or not under base_dir — keep absolute.
        return path


def to_absolute(path, base_dir):
    """Resolve a possibly-relative *path* against *base_dir*.
    Already-absolute paths are returned unchanged."""
    if not path or not base_dir:
        return path
    p = Path(path)
    if p.is_absolute():
        return path
    return str((base_dir / p).resolve())
