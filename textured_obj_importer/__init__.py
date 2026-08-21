"""Textured OBJ Importer public API."""

__all__ = ["import_textured_obj"]


def import_textured_obj(*args, **kwargs):
    """Load the FreeCAD-dependent importer only when the API is called."""
    from .importer import import_textured_obj as _import_textured_obj

    return _import_textured_obj(*args, **kwargs)
