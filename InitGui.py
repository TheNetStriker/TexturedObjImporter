"""GUI startup entry point for Textured OBJ Importer."""

import FreeCADGui as Gui

from textured_obj_importer.commands import ImportTexturedObjCommand


Gui.addCommand("TexturedObj_Import", ImportTexturedObjCommand())


class TexturedObjWorkbench(Gui.Workbench):
    MenuText = "Textured OBJ"
    ToolTip = "Import OBJ meshes with MTL textures"

    def Initialize(self):
        self.appendToolbar("Textured OBJ", ["TexturedObj_Import"])
        self.appendMenu("Textured OBJ", ["TexturedObj_Import"])

    def GetClassName(self):
        return "Gui::PythonWorkbench"


Gui.addWorkbench(TexturedObjWorkbench())
