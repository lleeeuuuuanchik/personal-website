"""28 different objects for the footer pile. Exports public/models/pile.glb.
Then shrink it: npx @gltf-transform/cli quantize public/models/pile.glb public/models/pile.glb
Run: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/pile.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F403

GREEN = material('green', '1FA971', 0.4, 0.3)
MINT = material('mint', 'A6EBC9', 0.45, 0.2)
PINK = material('pink', 'FF9CC4', 0.45, 0.2)
ORANGE = material('orange', 'FF8A1F', 0.4, 0.3)
SKY = material('sky', '8CCBFF', 0.35, 0.4)
WOOD = material('wood', 'F1CFA0', 0.6)
BROWN = material('brown', '7A4526', 0.5)
GREY = material('grey', 'AEB3BD', 0.3, 0.3)
PILE = []


def new(name, tilt=(0, 0, 0)):
    r = root(name)
    r.rotation_euler = [math.radians(a) for a in tilt]
    PILE.append(r)
    return r


def ellipse(rx, rz, x=0.0, z=0.0, n=40):
    return [Vector((x + rx * math.cos(2 * math.pi * i / n), z + rz * math.sin(2 * math.pi * i / n))) for i in range(n)]


# Work
r = new('pencil')
add(turned('body', [(0.34, -0.55), (0.34, 0.5)], 6), YELLOW, r)
add(turned('wood', [(0.33, 0.5), (0.12, 0.92)]), WOOD, r)
add(turned('tip', [(0.12, 0.92), (0.06, 1.03), (0.02, 1.06)]), DARK, r)
add(turned('ferrule', [(0.35, -0.75), (0.36, -0.73), (0.36, -0.57), (0.35, -0.55)]), GREY, r)
add(turned('rubber', [(0.22, -1.06), (0.3, -1.02), (0.33, -0.94), (0.33, -0.75)]), PINK, r)

r = new('code')
tube('lt', [(-0.62, 0, 0.52), (-1.12, 0, 0), (-0.62, 0, -0.52)], 0.17, GREEN, r)
tube('slash', [(0.2, 0, 0.72), (-0.2, 0, -0.72)], 0.17, GREEN, r)
tube('gt', [(0.62, 0, 0.52), (1.12, 0, 0), (0.62, 0, -0.52)], 0.17, GREEN, r)

r = new('folder')
back = [(-1, 0.72), (-1, -0.7), (1, -0.7), (1, 0.5), (-0.05, 0.5), (-0.25, 0.72)]
front = [(-1, 0.28), (-1, -0.7), (1, -0.7), (1, 0.28)]
add(plate('back', fillet(back, 0.12), 0.08, 0.05), COBALT, r)
add(plate('front', fillet(front, 0.12), 0.08, 0.06, 0, -0.24), SKY, r)

r = new('picture')
add(rounded_box('frame', (2, 0.3, 1.6), 0.12), WHITE, r)
add(rounded_box('sky', (1.7, 0.1, 1.3), 0.04, (0, -0.13, 0)), SKY, r)
add(plate('hill_far', fillet([(0.78, -0.56), (0.25, 0.22), (-0.3, -0.56)][::-1], 0.08), 0.03, 0.02, 0, -0.19), MINT, r)
add(plate('hill', fillet([(0.3, -0.56), (-0.28, 0.12), (-0.78, -0.56)][::-1], 0.08), 0.03, 0.02, 0, -0.24), GREEN, r)
add(ball('sun', 0.17, (-0.42, -0.2, 0.36), (1, 0.4, 1)), YELLOW, r)

r = new('chat')
outline = [(-1, 0.75), (-1, -0.45), (-0.6, -0.45), (-0.65, -0.95), (-0.05, -0.45), (1, -0.45), (1, 0.75)]
add(plate('bubble', fillet(outline, 0.22), 0.14, 0.09), COBALT, r)
for x in (-0.48, 0, 0.48):
    add(ball('dot', 0.15, (x, -0.24, 0.15), (1, 0.5, 1)), WHITE, r)

r = new('envelope')
add(rounded_box('paper', (2, 0.32, 1.35), 0.12), WHITE, r)
tube('flap', [(-0.86, -0.15, 0.52), (0, -0.17, -0.08), (0.86, -0.15, 0.52)], 0.045, GREY, r)
add(ball('seal', 0.2, (0, -0.2, -0.06), (1, 0.45, 1)), TOMATO, r)

r = new('loupe')
add(ring('rim', 0.6, 0.12, (-0.25, 0, 0.25)), YELLOW, r)
add(ball('glass', 0.58, (-0.25, 0, 0.25), (1, 0.1, 1)), SKY, r)
tube('handle', [(0.3, 0, -0.3), (0.92, 0, -0.92)], 0.16, TOMATO, r)

r = new('gear')
teeth = []
for i in range(8):
    for da, q in ((-0.27, 0.68), (-0.17, 0.98), (0.17, 0.98), (0.27, 0.68)):
        a = math.pi / 4 * i + da
        teeth.append((math.cos(a) * q, math.sin(a) * q))
add(plate('teeth', fillet(teeth, 0.07, 3), 0.16, 0.06, 0, 0, [ellipse(0.32, 0.32)]), GREY, r)

r = new('floppy')
add(rounded_box('shell', (1.8, 0.24, 1.8), 0.09), TOMATO, r)
add(rounded_box('label', (1.3, 0.08, 0.85), 0.03, (0, -0.11, -0.38)), WHITE, r)
add(rounded_box('shutter', (1, 0.08, 0.55), 0.03, (0, -0.11, 0.56)), GREY, r)
add(rounded_box('slot', (0.2, 0.06, 0.36), 0.02, (0.24, -0.14, 0.56)), DARK, r)
for z in (-0.24, -0.46):
    add(rounded_box('line', (0.95, 0.04, 0.06), 0.015, (0, -0.15, z)), GREY, r)

r = new('mouse', (0, 0, 0))
add(rounded_box('body', (1.1, 0.7, 1.6), 0.33, (0, 0, -0.2), 10), WHITE, r)
add(rounded_box('split', (0.04, 0.04, 0.6), 0.015, (0, -0.345, 0.12)), GREY, r)
add(rounded_box('wheel', (0.16, 0.16, 0.36), 0.07, (0, -0.35, 0.16)), TOMATO, r)
tube('cable', [(0.16 * math.sin(i / 9 * math.pi * 2), 0, 0.58 + i * 0.055) for i in range(10)], 0.05, GREY, r)

r = new('palette')
add(plate('board', ellipse(1.02, 0.8), 0.06, 0.06, 0, 0, [ellipse(0.17, 0.14, 0.45, -0.38)]), WOOD, r)
for x, z, m in ((-0.62, 0.1, TOMATO), (-0.32, 0.45, YELLOW), (0.14, 0.52, GREEN), (0.58, 0.28, COBALT), (-0.45, -0.36, PINK)):
    add(ball('paint', 0.19, (x, -0.12, z), (1, 0.5, 0.9)), m, r)

r = new('bulb')
add(turned('glass', [(0.3, -0.42), (0.34, -0.25), (0.55, 0.02), (0.68, 0.28), (0.7, 0.45), (0.65, 0.68), (0.5, 0.9), (0.28, 1.03), (0.04, 1.07)], 40, 60), YELLOW, r)
add(turned('cap', [(0.1, -0.96), (0.2, -0.9), (0.28, -0.82), (0.32, -0.76), (0.28, -0.7), (0.32, -0.63), (0.28, -0.56), (0.32, -0.5), (0.3, -0.42)], 36, 20), GREY, r)

r = new('eye', (0, 0, 18))
add(ball('white', 0.95), WHITE, r)
add(ball('iris', 0.5, (0, -0.78, 0), (1, 0.42, 1)), COBALT, r)
add(ball('pupil', 0.27, (0, -0.92, 0), (1, 0.38, 1)), DARK, r)
add(ball('shine', 0.09, (0.13, -1.01, 0.14), (1, 0.4, 1)), WHITE, r)

r = new('bug', (0, 0, 0))
add(ball('shell', 0.8, (0, 0, -0.15), (1, 0.55, 1)), TOMATO, r)
add(ball('head', 0.42, (0, -0.05, 0.62), (1, 0.75, 0.8)), DARK, r)
add(rounded_box('seam', (0.06, 0.06, 1.2), 0.02, (0, -0.42, -0.2)), DARK, r)
for x, z in ((-0.36, 0.12), (0.36, 0.12), (-0.4, -0.4), (0.4, -0.4)):
    add(ball('spot', 0.17, (x, -0.36, z), (1, 0.4, 1)), DARK, r)
for x in (-1, 1):
    add(ball('bug_eye', 0.1, (x * 0.18, -0.34, 0.68)), WHITE, r)
    tube('feeler', [(x * 0.16, 0, 0.88), (x * 0.34, 0, 1.12)], 0.045, YELLOW, r)

# Fun
r = new('smiley')
add(ball('face', 1, scale=(1, 0.55, 1)), PINK, r)
for x in (-0.28, 0.28):
    add(rounded_box('eye', (0.16, 0.14, 0.36), 0.065, (x, -0.51, 0.24), 4), DARK, r)
add(arc('smile', 0.46, 0.38, 0, 0.055, -0.5, 1.17, 0.66), DARK, r)

r = new('heart')
pts = []
for i in range(56):
    t = -2 * math.pi * i / 56
    if 0 < abs(i - 28) < 8:
        continue  # keep one clean point at the tip
    pts.append((math.sin(t) ** 3 * 0.9, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17.5 + 0.1))
add(plate('heart', fillet(pts, 0.16), 0.14, 0.1), TOMATO, r)

r = new('star')
pts = [(math.cos(math.pi * (0.5 + i / 5)) * q, math.sin(math.pi * (0.5 + i / 5)) * q) for i in range(10) for q in ((1.0, 0.52)[i % 2],)]
add(plate('star', fillet(pts, 0.14), 0.14, 0.1), YELLOW, r)

r = new('bolt')
pts = [(0.15, 1.0), (-0.62, -0.12), (-0.08, -0.12), (-0.22, -1.0), (0.62, 0.22), (0.08, 0.22), (0.42, 1.0)]
add(plate('bolt', fillet(pts, 0.07), 0.14, 0.08), ORANGE, r)

r = new('mug', (24, 0, 0))
add(turned('cup', [(0.5, -0.72), (0.6, -0.62), (0.64, 0.6), (0.62, 0.68), (0.55, 0.68), (0.53, 0.5)], 44), COBALT, r)
add(turned('coffee', [(0.53, 0.5), (0.53, 0.56)], 44), BROWN, r)
add(ring('handle', 0.32, 0.09, (0.72, 0, 0)), COBALT, r)

r = new('donut')
add(ring('dough', 0.62, 0.35), WOOD, r)
add(ring('icing', 0.62, 0.345, (0, -0.06, 0)), PINK, r)
for i in range(16):
    a, q = i * 2.399, 0.62 + 0.13 * ((i * 5) % 3 - 1)
    lift = math.sqrt(max(0.345 ** 2 - (q - 0.62) ** 2, 0))
    s = rounded_box('sprinkle', (0.16, 0.06, 0.06), 0.028, segments=2)
    s.data.transform(Matrix.Translation((math.cos(a) * q, -0.07 - lift, math.sin(a) * q)) @ Matrix.Rotation(i * 1.3, 4, 'Y'))
    add(s, (YELLOW, WHITE, COBALT, GREEN)[i % 4], r)

r = new('rocket')
add(turned('hull', [(0.3, -0.62), (0.42, -0.4), (0.46, 0), (0.4, 0.42)], 40, 60), WHITE, r)
add(turned('nose', [(0.4, 0.42), (0.3, 0.7), (0.16, 0.93), (0.03, 1.05)], 40, 60), TOMATO, r)
add(ring('porthole', 0.19, 0.055, (0, -0.44, 0.1)), GREY, r)
add(ball('window', 0.19, (0, -0.42, 0.1), (1, 0.35, 1)), SKY, r)
for x in (-1, 1):
    fin = [(x * 0.38, -0.1), (x * 0.85, -0.6), (x * 0.8, -0.82), (x * 0.32, -0.55)]
    add(plate('fin', fillet(fin if x < 0 else fin[::-1], 0.06), 0.05, 0.05), TOMATO, r)
add(turned('flame', [(0.03, -1.1), (0.14, -0.88), (0.2, -0.72), (0.2, -0.6)], 28, 60), YELLOW, r)

r = new('gamepad')
pts = [(-0.7, 0.52), (-1.02, -0.45), (-0.76, -0.72), (-0.4, -0.28), (0.4, -0.28), (0.76, -0.72), (1.02, -0.45), (0.7, 0.52)]
add(plate('pad', fillet(pts, 0.2), 0.14, 0.1), MINT, r)
add(rounded_box('dpad_h', (0.42, 0.12, 0.14), 0.04, (-0.5, -0.26, 0.18)), DARK, r)
add(rounded_box('dpad_v', (0.14, 0.12, 0.42), 0.04, (-0.5, -0.26, 0.18)), DARK, r)
for x, z, m in ((0.5, 0.33, YELLOW), (0.5, 0.03, TOMATO), (0.35, 0.18, COBALT), (0.65, 0.18, PINK)):
    add(ball('key', 0.085, (x, -0.25, z), (1, 0.7, 1)), m, r)

r = new('headphones')
add(arc('band', 0.74, 0.82, 0.05, 0.1, 0, 0.0, 1.0), WHITE, r)
for x in (-1, 1):
    add(ball('cup', 0.42, (x * 0.8, 0, -0.25), (0.55, 0.9, 1.1)), TOMATO, r)
    add(ball('cushion', 0.38, (x * 0.62, 0, -0.25), (0.45, 0.9, 1.1)), DARK, r)

r = new('dice', (24, 0, -32))
add(rounded_box('cube', (1.4, 1.4, 1.4), 0.18), WHITE, r)
for loc in ((0, -0.7, 0), (0.7, -0.33, 0.33), (0.7, 0.33, -0.33), (0.7, -0.33, -0.33), (0.7, 0.33, 0.33), (0.7, 0, 0),
            (-0.36, -0.36, 0.7), (0, 0, 0.7), (0.36, 0.36, 0.7)):
    flat = tuple(0.3 if abs(v) == 0.7 else 1 for v in loc)
    add(ball('pip', 0.14, loc, flat), TOMATO if loc[1] == -0.7 else DARK, r)

r = new('cactus')
add(turned('pot', [(0.36, -1), (0.4, -0.97), (0.5, -0.5), (0.56, -0.48), (0.56, -0.32), (0.5, -0.3)]), ORANGE, r)
tube('trunk', [(0, 0, -0.35), (0, 0, 0.62)], 0.29, GREEN, r)
tube('arm_l', [(-0.2, 0, 0.0), (-0.56, 0, 0.0), (-0.56, 0, 0.35)], 0.14, GREEN, r)
tube('arm_r', [(0.2, 0, 0.2), (0.54, 0, 0.2), (0.54, 0, 0.5)], 0.13, GREEN, r)
add(ball('flower', 0.17, (0.08, -0.08, 0.92), (1, 1, 0.7)), PINK, r)

r = new('duck')
add(ball('body', 0.8, (0.1, 0, -0.35), (1, 0.75, 0.7)), YELLOW, r)
add(ball('tail', 0.26, (0.82, 0, -0.08), (1, 0.7, 0.8)), YELLOW, r)
add(ball('head', 0.48, (-0.35, 0, 0.45)), YELLOW, r)
add(ball('beak', 0.24, (-0.84, -0.05, 0.37), (1.1, 0.9, 0.5)), ORANGE, r)
add(ball('duck_eye', 0.085, (-0.52, -0.42, 0.57)), DARK, r)
add(ball('wing', 0.4, (0.28, -0.5, -0.28), (1, 0.4, 0.62)), ORANGE, r)

r = new('pizza')
add(plate('cheese', fillet([(-0.78, 0.6), (0, -1.02), (0.78, 0.6)], 0.1), 0.07, 0.05), YELLOW, r)
tube('crust', [(-0.84, 0, 0.62), (-0.42, 0, 0.74), (0, 0, 0.78), (0.42, 0, 0.74), (0.84, 0, 0.62)], 0.17, WOOD, r)
for x, z, q in ((-0.3, 0.3, 0.2), (0.32, 0.22, 0.19), (0.0, -0.3, 0.18)):
    add(ball('salami', q, (x, -0.1, z), (1, 0.35, 1)), TOMATO, r)
for x, z in ((0.02, 0.42), (-0.12, -0.02), (0.05, -0.66)):
    add(ball('olive', 0.07, (x, -0.12, z), (1, 0.6, 1)), GREEN, r)

r = new('cone', (14, 0, 0))
add(rounded_box('base', (1.5, 1.5, 0.18), 0.08, (0, 0, -0.86)), ORANGE, r)
for name, lo, hi, m in (('low', -0.8, -0.35, ORANGE), ('stripe', -0.35, 0.1, WHITE), ('mid', 0.1, 0.42, ORANGE),
                        ('stripe2', 0.42, 0.66, WHITE), ('top', 0.66, 0.98, ORANGE)):
    width = lambda z: 0.13 + (0.98 - z) * 0.245  # noqa: E731
    add(turned(name, [(width(lo), lo), (width(hi), hi)]), m, r)

assert len(PILE) == 28, len(PILE)
export('pile.glb')
base = {o.name: o.rotation_euler.copy() for o in PILE}
show({o: ((-7.8 + 2.6 * (i % 7), 0, 3.9 - 2.6 * (i // 7)), [math.degrees(a) for a in base[o.name]], 1)
      for i, o in enumerate(PILE)}, 1820, 1040, 18.2, OUT + 'pile.png')
