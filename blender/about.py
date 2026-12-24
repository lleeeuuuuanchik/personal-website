"""Stills for the "about" block: three card objects and small ones that sit inside the headline.
Run after pile.py: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/about.py
Then for each png in blender/out/about: cwebp -q 84 -alpha_q 90 NAME.png -o public/img/about/NAME.webp
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F403

MINT = material('mint', 'A6EBC9', 0.4)

# Small objects come from the footer pile
bpy.ops.import_scene.gltf(filepath=str(ROOT / 'public/models/pile.glb'))
bpy.context.view_layer.update()
found = {o.name: o for o in scene.objects if o.type == 'EMPTY' and not o.parent}
print('PILE', sorted(found))


def borrowed(name):
    """Wraps an imported model, so its own rotation survives show()."""
    holder = root(name + '_holder')
    found[name].parent = holder
    return holder


small = {name: borrowed(name) for name in ('pencil', 'code', 'rocket')}

# Design: a curve with anchors, like in a vector editor
bezier = root('bezier')
steps = [i / 40 for i in range(41)]
p0, p1, p2, p3 = (-1.0, -0.62), (-0.75, 0.95), (0.75, 0.95), (1.0, -0.62)
curve = [(sum(c * p[0] for c, p in zip(w, (p0, p1, p2, p3))), 0, sum(c * p[1] for c, p in zip(w, (p0, p1, p2, p3))))
         for w in [((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3) for t in steps]]
tube('path', curve, 0.13, TOMATO, bezier)
top = curve[20][2]
tube('handle', [(-0.95, -0.05, top), (0.95, -0.05, top)], 0.04, DARK, bezier)
for x in (-0.95, 0.95):
    add(ball('knob', 0.14, (x, -0.05, top)), DARK, bezier)
for x, z in ((-1.0, -0.62), (0, top), (1.0, -0.62)):
    add(rounded_box('anchor', (0.42, 0.42, 0.42), 0.08, (x, -0.02, z)), WHITE, bezier)

# Frontend: a browser window with a cursor
window = root('window')
add(rounded_box('page', (2.1, 0.3, 1.6), 0.12, (0, 0, 0)), WHITE, window)
add(rounded_box('bar', (2.1, 0.34, 0.36), 0.12, (0, -0.02, 0.64)), COBALT, window)
for x, m in ((-0.84, TOMATO), (-0.63, YELLOW), (-0.42, MINT)):
    add(ball('dot', 0.075, (x, -0.2, 0.64), (1, 0.6, 1)), m, window)
add(rounded_box('picture', (0.78, 0.14, 0.72), 0.06, (-0.52, -0.16, -0.1)), TOMATO, window)
for z, w in ((0.17, 0.8), (-0.05, 0.8), (-0.27, 0.5)):
    add(rounded_box('line', (w, 0.1, 0.11), 0.045, (0.08 + w / 2, -0.15, z), 4), DARK, window)
cursor = root('cursor')
shape = [(-0.62, 1.0), (-0.62, -0.78), (-0.2, -0.4), (0.08, -1.02), (0.42, -0.87), (0.15, -0.27), (0.7, -0.24)]
add(plate('cursor_back', fillet(shape, 0.13), 0.13, 0.08, 0.06), WHITE, cursor)
add(plate('cursor_front', fillet(inset(shape, 0.12), 0.07), 0.17, 0.05, -0.02, -0.07), TOMATO, cursor)

# Backend: a stack of servers, the middle one looks at you
server = root('server')
for z in (-0.66, 0, 0.66):
    add(rounded_box('unit', (1.8, 1.2, 0.58), 0.14, (0, 0, z)), COBALT, server)
    add(rounded_box('panel', (1.56, 0.1, 0.36), 0.045, (0, -0.6, z)), DARK, server)
for z in (-0.66, 0.66):
    for x, m in ((-0.58, MINT), (-0.38, YELLOW), (-0.18, TOMATO)):
        add(ball('led', 0.065, (x, -0.67, z), (1, 0.6, 1)), m, server)
    for x in (0.3, 0.44, 0.58):
        add(rounded_box('slot', (0.06, 0.06, 0.2), 0.02, (x, -0.65, z), 3), WHITE, server)
for x in (-0.24, 0.24):
    add(ball('eye', 0.2, (x, -0.66, 0), (1, 0.6, 1)), WHITE, server)
    add(ball('pupil', 0.105, (x + 0.05, -0.77, 0.03), (1, 0.5, 1)), DARK, server)

A = OUT + 'about/'
show({small['pencil']: ((0, 0, 0), (0, 0, 0), 1)}, 320, 320, 2.5, A + 'pencil.png')
show({small['code']: ((0, 0, 0), (0, 0, -18), 1)}, 320, 320, 2.5, A + 'code.png')
show({small['rocket']: ((0, 0, 0), (0, 0, 0), 1)}, 320, 320, 2.7, A + 'rocket.png')
show({bezier: ((0, 0, 0), (10, 0, -20), 1)}, 720, 640, 3.0, A + 'design.png')
show({window: ((-0.1, 0.1, 0.1), (8, 0, -24), 1), cursor: ((0.85, -1.2, -0.62), (0, -10, 14), 0.62)}, 720, 640, 3.0, A + 'frontend.png')
show({server: ((0, 0, 0), (16, 0, -28), 1)}, 720, 640, 3.0, A + 'backend.png')
