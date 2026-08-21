"""Coin3D view provider for UV-mapped OBJ meshes."""

from pathlib import Path

from pivy import coin

from .obj_parser import Material, discover_materials, parse_obj


class TexturedObjViewProvider:
    def __init__(self, view_object):
        view_object.Proxy = self
        self.root = None

    def attach(self, view_object):
        self.root = coin.SoSeparator()
        view_object.addDisplayMode(self.root, "Textured")
        if getattr(view_object, "Object", None):
            self.rebuild(view_object.Object)

    def getDisplayModes(self, view_object):
        return ["Textured"]

    def getDefaultDisplayMode(self):
        return "Textured"

    def setDisplayMode(self, mode):
        return mode

    def updateData(self, obj, prop):
        if prop in ("ObjFile", "MtlFile", "TextureFile"):
            self.rebuild(obj)

    def rebuild(self, obj):
        if self.root is None:
            return
        self.root.removeAllChildren()
        try:
            data = parse_obj(obj.ObjFile)
            materials = discover_materials(obj.ObjFile, data, obj.MtlFile or None)
            texture_override = obj.TextureFile or None

            hints = coin.SoShapeHints()
            hints.vertexOrdering = coin.SoShapeHints.COUNTERCLOCKWISE
            hints.shapeType = coin.SoShapeHints.SOLID
            self.root.addChild(hints)

            coordinates = coin.SoCoordinate3()
            coordinates.point.setValues(0, len(data.vertices), data.vertices)
            self.root.addChild(coordinates)

            texcoords = None
            if data.texcoords:
                texcoords = coin.SoTextureCoordinate2()
                # OBJ and OpenGL/Coin both use a bottom-left UV origin.
                texcoords.point.setValues(0, len(data.texcoords), data.texcoords)
                self.root.addChild(texcoords)

            for material_name, (coord_indices, uv_indices) in data.groups.items():
                group = coin.SoSeparator()
                material = materials.get(material_name, Material(material_name))
                texture_file = texture_override or material.texture
                coin_material = coin.SoMaterial()
                coin_material.diffuseColor = material.diffuse
                coin_material.transparency = max(0.0, min(1.0, 1.0 - material.opacity))
                group.addChild(coin_material)
                if texture_file and Path(texture_file).is_file() and texcoords is not None and uv_indices:
                    texture = coin.SoTexture2()
                    texture.filename = str(texture_file)
                    texture.model = coin.SoTexture2.MODULATE
                    group.addChild(texture)
                    binding = coin.SoTextureCoordinateBinding()
                    binding.value = coin.SoTextureCoordinateBinding.PER_VERTEX_INDEXED
                    group.addChild(binding)
                faces = coin.SoIndexedFaceSet()
                faces.coordIndex.setValues(0, len(coord_indices), coord_indices)
                if uv_indices:
                    faces.textureCoordIndex.setValues(0, len(uv_indices), uv_indices)
                group.addChild(faces)
                self.root.addChild(group)
            obj.Status = "Loaded: {} vertices, {} faces, {} material group(s)".format(
                len(data.vertices), sum(indices.count(-1) for indices, _ in data.groups.values()), len(data.groups)
            )
        except Exception as exc:
            obj.Status = "Error: {}".format(exc)
            raise

    def dumps(self):
        return None

    def loads(self, state):
        return None

