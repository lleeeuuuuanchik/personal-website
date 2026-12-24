"""Digits for the 404 page, in the style of the logo.
Run: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/lost.py
Then for four and zero: cwebp -q 84 -alpha_q 90 blender/out/NAME.png -o public/img/lost/NAME.webp
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F403


def oval(rx, rz, power=2.5, n=64):
    out = []
    for i in range(n):
        c, s = math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)
        out.append((math.copysign(abs(c) ** (2 / power), c) * rx, math.copysign(abs(s) ** (2 / power), s) * rz))
    return out


four = root('four')
shape = [(0.12, -1), (0.66, -1), (0.66, -0.6), (0.96, -0.6), (0.96, -0.12), (0.66, -0.12), (0.66, 1), (0.06, 1), (-0.96, -0.14), (-0.96, -0.6), (0.12, -0.6)]
hole = [(0.14, -0.12), (0.14, 0.44), (-0.38, -0.12)]
add(plate('rim', fillet(shape, 0.16), 0.2, 0.09, holes=[fillet(hole, 0.05)]), WHITE, four)
front = fillet(inset(shape, 0.13), 0.12)
for name, y in (('front', -0.12), ('back', 0.12)):
    add(plate(name, front, 0.2, 0.08, 0, y, [fillet(inset(hole, -0.13), 0.08)]), TOMATO, four)

zero = root('zero')
add(plate('rim', oval(0.84, 1), 0.2, 0.09, holes=[oval(0.36, 0.52)]), WHITE, zero)
for name, y in (('front', -0.12), ('back', 0.12)):
    add(plate(name, oval(0.71, 0.87), 0.2, 0.08, 0, y, [oval(0.49, 0.65)]), COBALT, zero)
add(plate('dark', oval(0.4, 0.56), 0.05, 0.02), DARK, zero)
# The page moves the pupils after the cursor
for x in (-0.27, 0.27):
    add(ball('eye', 0.3, (x, -0.42, 0.12), (1, 0.6, 1)), WHITE, zero)
    add(ball('pupil', 0.15, (x, -0.58, 0.12), (1, 0.5, 1)), DARK, zero)

export('lost.glb')
for name, r in (('four', four), ('zero', zero)):
    show({r: ((0, 0, 0), (5, 0, -17), 1)}, 640, 640, 2.54, OUT + f'{name}.png')
