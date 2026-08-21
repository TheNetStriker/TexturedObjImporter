"""Create persistent FreeCAD objects backed by textured Coin3D geometry."""

from pathlib import Path

import FreeCAD as App

from .view_provider import TexturedObjViewProvider


def _unique_name(document, stem):
    base = "TexturedOBJ_" + "".join(c if c.isalnum() else "_" for c in stem)
    name = base
    counter = 2
    while document.getObject(name) is not None:
        name = "{}_{}".format(base, counter)
        counter += 1
    return name


def import_textured_obj(obj_path, mtl_path=None, texture_path=None, document=None):
    """Import *obj_path* and return a persistent FreeCAD FeaturePython object."""
    obj_path = str(Path(obj_path).expanduser().resolve())
    if not Path(obj_path).is_file():
        raise FileNotFoundError(obj_path)

    document = document or App.ActiveDocument or App.newDocument("TexturedOBJ")
    name = _unique_name(document, Path(obj_path).stem)
    obj = document.addObject("App::FeaturePython", name)
    obj.Label = Path(obj_path).stem
    obj.addProperty("App::PropertyFile", "ObjFile", "Textured OBJ", "Source OBJ mesh")
    obj.addProperty("App::PropertyFile", "MtlFile", "Textured OBJ", "Optional material library override")
    obj.addProperty("App::PropertyFile", "TextureFile", "Textured OBJ", "Optional diffuse texture override")
    obj.addProperty("App::PropertyString", "Status", "Textured OBJ", "Import status")
    obj.ObjFile = obj_path
    obj.MtlFile = str(Path(mtl_path).expanduser().resolve()) if mtl_path else ""
    obj.TextureFile = str(Path(texture_path).expanduser().resolve()) if texture_path else ""
    obj.setEditorMode("Status", 1)
    obj.Proxy = TexturedObjFeature()
    TexturedObjViewProvider(obj.ViewObject)
    obj.ViewObject.Proxy.rebuild(obj)
    document.recompute()
    return obj


class TexturedObjFeature:
    """Minimal document proxy; geometry lives in the view provider."""

    def execute(self, obj):
        return None

    def onChanged(self, obj, prop):
        if prop in ("ObjFile", "MtlFile", "TextureFile") and getattr(obj, "ViewObject", None):
            proxy = getattr(obj.ViewObject, "Proxy", None)
            if proxy and hasattr(proxy, "rebuild"):
                proxy.rebuild(obj)

    def dumps(self):
        return None

    def loads(self, state):
        return None

