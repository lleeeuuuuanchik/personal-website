"""Hero objects: cursor, computer, keycap. Exports public/models/objects.glb and renders stills.
Run: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/objects.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F403

# 1. Cursor: design
cursor = root('cursor')
shape = [(-0.62, 1.0), (-0.62, -0.78), (-0.2, -0.4), (0.08, -1.02), (0.42, -0.87), (0.15, -0.27), (0.7, -0.24)]
pts = fillet(shape, 0.13)
inner = fillet(inset(shape, 0.12), 0.07)
add(plate('cursor_back', pts, 0.13, 0.08, 0.06), WHITE, cursor)
add(plate('cursor_front', inner, 0.17, 0.05, -0.02, -0.07), TOMATO, cursor)

# 2. Computer with a face: code
computer = root('computer')
add(rounded_box('case', (1.9, 1.35, 1.75), 0.2, (0, 0, 0.2)), SHELL, computer)
add(rounded_box('bezel', (1.6, 0.12, 1.14), 0.055, (0, -0.66, 0.4)), WHITE, computer)
add(rounded_box('screen', (1.4, 0.12, 0.94), 0.055, (0, -0.7, 0.4)), DARK, computer)
add(rounded_box('slot', (0.62, 0.05, 0.07), 0.02, (0.42, -0.67, -0.4), 3), DARK, computer)
add(rounded_box('button', (0.17, 0.12, 0.17), 0.05, (-0.62, -0.67, -0.4), 4), TOMATO, computer)
add(rounded_box('foot', (1.5, 1.05, 0.24), 0.09, (0, 0.02, -0.77)), SHELL, computer)
face = root('face')
face.parent = computer
for side, x in (('eye_l', -0.24), ('eye_r', 0.24)):
    add(rounded_box(side, (0.11, 0.05, 0.25), 0.024, (x, -0.775, 0.53), 4), YELLOW, face)
add(arc('smile', 0.29, 0.25, 0.4, 0.04, -0.775, 1.17, 0.66), YELLOW, face)
add(arc('frown', 0.24, 0.16, 0.12, 0.04, -0.775, 0.17, 0.66), YELLOW, face)
for side, x in (('brow_l', -0.24), ('brow_r', 0.24)):
    add(rounded_box(side, (0.3, 0.05, 0.075), 0.024, (x, -0.775, 0.74), 4), YELLOW, face)
bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.04, major_segments=32, minor_segments=10,
                                 location=(0, -0.775, 0.2), rotation=(math.pi / 2, 0, 0))
wow = bpy.context.object
wow.name = 'wow'
add(smooth(to_mesh(wow), 60), YELLOW, face)

# 3. Keycap: signature. Top faces the viewer, so the whole key is tipped forward.
keycap = root('keycap')
DISH = 0.09
rings = [(0.96, -0.55, 6), (1.0, -0.5, 6), (0.99, -0.42, 6), (0.88, 0.1, 5.5), (0.8, 0.42, 5), (0.765, 0.5, 5), (0.71, 0.54, 5)]
rings += [(0.71 * k, 0.54 - DISH * (1 - k * k), 5 - 2 * (1 - k)) for k in (0.92, 0.8, 0.6, 0.4, 0.2, 0.04)]
cap = add(loft('cap', rings), COBALT, keycap)
tx = bpy.data.curves.new('letter', 'FONT')
tx.body, tx.size, tx.extrude, tx.bevel_depth = 'Л', 1.2, 0.045, 0.012
tx.align_x, tx.align_y = 'CENTER', 'CENTER'
tx.font = bpy.data.fonts.load('/System/Library/Fonts/Supplemental/Arial Black.ttf')
to = bpy.data.objects.new('letter', tx)
scene.collection.objects.link(to)
to.location = (0, 0, 0.49)
letter = add(smooth(to_mesh(to)), WHITE, keycap)
for o in (cap, letter):
    o.data.transform(o.matrix_basis)
    o.matrix_basis.identity()
    o.data.transform(Matrix.Rotation(math.radians(90), 4, 'X'))

export('objects.glb')

# Stills show the calm face only
for o in face.children:
    if o.name in ('wow', 'frown', 'brow_l', 'brow_r'):
        o.scale = (0, 0, 0)
show({
    computer: ((0, 0, 0), (14, 0, -24), 1),
    cursor: ((-2.6, -0.3, 0.2), (0, -12, 28), 1),
    keycap: ((2.6, -0.3, -0.1), (-26, 12, -22), 0.95),
}, 1600, 640, 7.6, OUT + 'trio.png')
show({keycap: ((0, 0, 0), (-34, 0, 0), 1)}, 640, 640, 2.5, OUT + 'keycap.png')
