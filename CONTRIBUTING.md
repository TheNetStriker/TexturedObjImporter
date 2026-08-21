# Contributing

Bug reports and pull requests are welcome through GitHub.

Please include a minimal OBJ/MTL example when reporting parser problems. Do not
submit models or textures unless you have permission to redistribute them.

Before opening a pull request, run:

```bash
PYTHONPATH=. python3 -m unittest discover -s tests -v
python3 -m py_compile textured_obj_importer/*.py Init.py InitGui.py
```

Keep FreeCAD-dependent code outside `obj_parser.py` so the parser remains
testable with standard Python. Contributions must use a license compatible
with LGPL-2.1-or-later.
