"""Stills for the "about" block (three card objects and small ones inside the headline) and for the services page.
Run after pile.py: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/about.py
Then for each png in blender/out/about: cwebp -q 84 -alpha_q 90 NAME.png -o public/img/about/NAME.webp, for blender/out/services add -resize 480 480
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

# Shop: a paper bag that looks at the menu
bag = root('bag')
PINK = material('pink', 'FFB5D2', 0.45)
add(rounded_box('sack', (1.5, 0.8, 1.55), 0.12, (0, 0, -0.3)), PINK, bag)
add(rounded_box('fold', (1.56, 0.86, 0.2), 0.07, (0, 0, 0.46)), TOMATO, bag)
for y in (-0.3, 0.3):
    tube('grip', [(0.36 * math.cos(math.pi * i / 16), y, 0.52 + 0.5 * math.sin(math.pi * i / 16)) for i in range(17)], 0.06, DARK, bag)
for x in (-0.25, 0.25):
    add(ball('eye', 0.2, (x, -0.42, -0.12), (1, 0.6, 1)), WHITE, bag)
    add(ball('pupil', 0.105, (x + 0.05, -0.53, -0.1), (1, 0.5, 1)), DARK, bag)
add(arc('smile', 0.2, 0.16, -0.42, 0.04, -0.41, 1.17, 0.66), DARK, bag)

# Fixes: a spanner
wrench = root('wrench')
STEEL = material('steel', 'C9CED8', 0.25, 0.4)
jaw = [(0.62 * math.cos(math.radians(a)), 0.72 + 0.62 * math.sin(math.radians(a))) for a in range(125, 416, 12)]
jaw += [(0.24, 1.2), (0.24, 0.78), (0, 0.62), (-0.24, 0.78), (-0.24, 1.2)]
add(plate('jaw', fillet(jaw, 0.06, 3), 0.13, 0.07), STEEL, wrench)
add(rounded_box('shaft', (0.42, 0.3, 1.5), 0.12, (0, 0, -0.45)), STEEL, wrench)
add(rounded_box('sleeve', (0.54, 0.42, 0.98), 0.17, (0, 0, -0.72)), TOMATO, wrench)

# Twice the size of the cards: trimmed to the object they are also the big ones on the first screen, public/img/services/big
S = OUT + 'services/'
show({small['rocket']: ((0, 0, 0), (0, 0, 0), 1)}, 960, 960, 2.5, S + 'landing.png')
show({window: ((-0.1, 0.1, 0.1), (8, 0, -24), 1), cursor: ((0.8, -1.2, -0.55), (0, -10, 14), 0.6)}, 960, 960, 2.75, S + 'company.png')
show({bag: ((0, 0, 0), (10, 0, -24), 1)}, 960, 960, 2.6, S + 'shop.png')
show({server: ((0, 0, 0), (16, 0, -28), 1)}, 960, 960, 2.75, S + 'service.png')
show({bezier: ((0, 0, 0), (10, 0, -20), 1)}, 960, 960, 2.7, S + 'design.png')
show({wrench: ((0, 0, -0.05), (0, 38, -16), 1)}, 960, 960, 2.8, S + 'fixes.png')

A = OUT + 'about/'
show({small['pencil']: ((0, 0, 0), (0, 0, 0), 1)}, 320, 320, 2.5, A + 'pencil.png')
show({small['code']: ((0, 0, 0), (0, 0, -18), 1)}, 320, 320, 2.5, A + 'code.png')
show({small['rocket']: ((0, 0, 0), (0, 0, 0), 1)}, 320, 320, 2.7, A + 'rocket.png')
show({bezier: ((0, 0, 0), (10, 0, -20), 1)}, 720, 640, 3.0, A + 'design.png')
show({window: ((-0.1, 0.1, 0.1), (8, 0, -24), 1), cursor: ((0.85, -1.2, -0.62), (0, -10, 14), 0.62)}, 720, 640, 3.0, A + 'frontend.png')
show({server: ((0, 0, 0), (16, 0, -28), 1)}, 720, 640, 3.0, A + 'backend.png')
