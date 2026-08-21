import tempfile
import unittest
from pathlib import Path

from textured_obj_importer.obj_parser import discover_materials, parse_obj


class ObjParserTests(unittest.TestCase):
    def test_uvs_materials_and_negative_indices(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "texture.jpg").touch()
            (root / "mesh.mtl").write_text("newmtl main\nKd 0.2 0.3 0.4\nmap_Kd texture.jpg\n")
            obj = root / "mesh.obj"
            obj.write_text(
                "mtllib mesh.mtl\n"
                "v 0 0 0\nv 1 0 0\nv 0 1 0\n"
                "vt 0 0\nvt 1 0\nvt 0 1\n"
                "usemtl main\nf -3/-3 -2/-2 -1/-1\n"
            )
            data = parse_obj(obj)
            self.assertEqual(data.groups["main"], ([0, 1, 2, -1], [0, 1, 2, -1]))
            materials = discover_materials(obj, data)
            self.assertEqual(materials["main"].diffuse, (0.2, 0.3, 0.4))
            self.assertEqual(Path(materials["main"].texture), (root / "texture.jpg").resolve())


if __name__ == "__main__":
    unittest.main()
