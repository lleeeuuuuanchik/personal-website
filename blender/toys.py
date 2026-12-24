"""3D objects for the about page: the same models as in the stills, exported to one file.
Run after about.py: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/toys.py
"""
import re
import sys
from pathlib import Path

here = Path(__file__).parent
sys.path.insert(0, str(here))
# Everything in about.py up to the stills builds the models
exec(compile(re.split(r"\nS = OUT", (here / 'about.py').read_text())[0], str(here / 'about.py'), 'exec'))

bpy.ops.import_scene.gltf(filepath=str(ROOT / 'public/models/objects.glb'))
bpy.context.view_layer.update()

# The cursor stands in front of the page, like in the still
cursor.parent = window
cursor.location = (0.8, -0.6, -0.5)
cursor.rotation_euler = (0, math.radians(-10), math.radians(14))
cursor.scale = (0.6, 0.6, 0.6)

keep = {'pencil': small['pencil'], 'code': small['code'], 'rocket': small['rocket'],
        'browser': window, 'bag': bag, 'keycap': scene.objects['keycap']}


def family(o):
    yield o
    for c in o.children:
        yield from family(c)


kept = {o for r in keep.values() for o in family(r)}
for o in list(scene.objects):
    if o not in kept:
        bpy.data.objects.remove(o)
for name, r in keep.items():
    # A borrowed model keeps its old name inside the holder
    for o in family(r):
        if o is not r and o.name == name:
            o.name = name + '_body'
    r.name = name
print('TOYS', [o.name for o in scene.objects if not o.parent])
export('toys.glb')
