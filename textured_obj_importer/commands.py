"""FreeCAD GUI commands."""

import os

import FreeCAD as App
import FreeCADGui as Gui
from PySide import QtWidgets

from .importer import import_textured_obj


ICON_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "Resources",
    "icons",
    "TexturedObjImporter.svg",
)

class ImportTexturedObjCommand:
    def GetResources(self):
        return {
            "MenuText": "Import textured OBJ…",
            "ToolTip": "Import an OBJ mesh and its MTL diffuse texture",
            "Pixmap": ICON_PATH,
        }

    def Activated(self):
        filename, _ = QtWidgets.QFileDialog.getOpenFileName(
            Gui.getMainWindow(), "Import textured OBJ", "", "Wavefront OBJ (*.obj)"
        )
        if not filename:
            return
        try:
            obj = import_textured_obj(filename)
            Gui.activeDocument().activeView().viewAxonometric()
            Gui.activeDocument().activeView().fitAll()
            App.Console.PrintMessage("Imported textured OBJ: {}\n".format(obj.Label))
        except Exception as exc:
            App.Console.PrintError("Textured OBJ import failed: {}\n".format(exc))
            QtWidgets.QMessageBox.critical(Gui.getMainWindow(), "Textured OBJ Importer", str(exc))

    def IsActive(self):
        return True
