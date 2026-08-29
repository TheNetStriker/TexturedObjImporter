# Textured OBJ Importer for FreeCAD 1.1

[![Tests](https://github.com/mlaffran/TexturedObjImporter/actions/workflows/tests.yml/badge.svg)](https://github.com/mlaffran/TexturedObjImporter/actions/workflows/tests.yml)
[![License: LGPL-2.1-or-later](https://img.shields.io/badge/License-LGPL--2.1--or--later-blue.svg)](LICENSE)

Imports Wavefront OBJ geometry with its UV coordinates, MTL material library,
and diffuse JPG/PNG texture. Geometry is rendered directly with Coin3D and
remains linked to its source files after saving the FreeCAD document.

| Untextured mesh | After import |
| --- | --- |
| ![Untextured OBJ mesh](docs/images/before.png) | ![Textured OBJ mesh](docs/images/after.png) |

## Install

### FreeCAD Addon Manager

Open **Tools → Addon Manager**, search for **Textured OBJ Importer**, and
select **Install**.

### Manual installation

Copy the `TexturedObjImporter` directory into FreeCAD's user `Mod` directory,
then restart FreeCAD. The directory can be found in FreeCAD under
**Edit → Preferences → General → General → User application data**.

Select the **Textured OBJ** workbench and click **Import textured OBJ…**. The
MTL named by `mtllib` and the image named by `map_Kd` are resolved relative to
their containing files.

Python console usage:

```python
from textured_obj_importer import import_textured_obj
obj = import_textured_obj(
    "/path/to/model.obj",
    mtl_path="/optional/override.mtl",
    texture_path="/optional/override.jpg",
)
```

The source paths can also be edited later in the object's **Textured OBJ**
properties. Reopening an FCStd file reloads the mesh and texture from disk.

## Supported OBJ features

- Vertex positions and polygonal faces
- Independent OBJ vertex and UV indices
- Positive and negative OBJ indices
- Multiple `usemtl` material groups
- Diffuse colors, opacity, and `map_Kd` textures from MTL files
- JPG, PNG, and other image formats supported by Coin3D

OBJ is unitless: coordinates are imported without scaling. Texture and source
file paths remain external, so keep the OBJ, MTL, and image files available
when reopening a FreeCAD document.

## Privacy and network access

The workbench does not collect or transmit user data and makes no network
connections. It reads only the OBJ, MTL, and image files selected by the user.

## Development

The parser tests do not require FreeCAD:

```bash
PYTHONPATH=. python3 -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines and
[CHANGELOG.md](CHANGELOG.md) for release history.

## License

Copyright © 2026 Marco Laffranchi. Distributed under the GNU Lesser General
Public License, version 2.1 or (at your option) any later version.
