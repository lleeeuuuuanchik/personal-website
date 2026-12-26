"""Main objects for the niche service pages, app/data/niches.ts. Leaves the files of the other services alone.
Run: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/niches.py
Then for each png in blender/out/services: cwebp -q 84 -alpha_q 90 -resize 480 480 NAME.png -o public/img/services/NAME.webp
"""
import re
import sys
from pathlib import Path

here = Path(__file__).parent
sys.path.insert(0, str(here))
# Everything in services.py up to the exports builds the small objects and the helpers
code = re.split(r"\nfor folder in", (here / 'services.py').read_text())[0]
exec(compile(code, str(here / 'services.py'), 'exec'))


def eyes(parent, x, y, z, size=0.2):
    for side in (-x, x):
        add(ball('eye', size, (side, y, z), (1, 0.6, 1)), WHITE, parent)
        add(ball('pupil', size * 0.52, (side, y - size * 0.55, z), (1, 0.5, 1)), DARK, parent)


# Clinics: a first aid kit
kit = root('kit')
add(rounded_box('case', (2.0, 0.8, 1.5), 0.22, (0, 0, -0.2)), WHITE, kit)
add(rounded_box('belt', (2.06, 0.86, 0.13), 0.05, (0, 0, 0.17)), COBALT, kit)
tube('grip', [(-0.42, 0, 0.5), (-0.42, 0, 0.82), (-0.3, 0, 0.94), (0.3, 0, 0.94), (0.42, 0, 0.82), (0.42, 0, 0.5)], 0.09, COBALT, kit)
add(rounded_box('cross', (0.62, 0.16, 0.2), 0.06, (0, -0.42, -0.5)), COBALT, kit)
add(rounded_box('cross', (0.2, 0.18, 0.62), 0.06, (0, -0.42, -0.5)), COBALT, kit)
eyes(kit, 0.27, -0.42, 0.16, 0.22)

# AI: a chip
chip = root('chip_main')
add(rounded_box('body', (1.5, 0.42, 1.5), 0.14), COBALT, chip)
add(rounded_box('core', (1.08, 0.12, 1.08), 0.05, (0, -0.21, 0)), DARK, chip)
for i in (-0.48, -0.16, 0.16, 0.48):
    for side in (-1, 1):
        add(rounded_box('leg', (0.34, 0.14, 0.15), 0.05, (side * 0.86, 0, i), 4), YELLOW, chip)
        add(rounded_box('leg', (0.15, 0.14, 0.34), 0.05, (i, 0, side * 0.86), 4), YELLOW, chip)
eyes(chip, 0.24, -0.28, 0.12)
add(arc('smile', 0.2, 0.15, -0.16, 0.04, -0.28, 1.17, 0.66), YELLOW, chip)

# Chat bots: a talking bubble
bubble = root('bubble')
half_w, half_h = 1.05, 0.78
outline = [(-half_w, -half_h), (-0.62, -half_h), (-0.72, -1.22), (-0.08, -half_h), (half_w, -half_h), (half_w, half_h), (-half_w, half_h)]
add(plate('balloon', fillet(outline, 0.34, 8), 0.2, 0.1), TOMATO, bubble)
eyes(bubble, 0.3, -0.32, 0.18, 0.24)
add(arc('smile', 0.27, 0.2, -0.2, 0.05, -0.31, 1.1, 0.8), DARK, bubble)

# AI agents: a secret agent
agent = root('agent')
add(ball('head', 0.92, (0, 0, -0.3), (1, 0.85, 0.95)), YELLOW, agent)
add(turned('hat', [(0.0, 0.3), (1.2, 0.3), (1.26, 0.35), (1.2, 0.41), (0.78, 0.43), (0.7, 0.98), (0.62, 1.05), (0.0, 1.0)]), DARK, agent)
add(turned('ribbon', [(0.775, 0.44), (0.8, 0.46), (0.775, 0.66), (0.74, 0.67)]), TOMATO, agent)
for x in (-0.34, 0.34):
    add(rounded_box('lens', (0.56, 0.16, 0.36), 0.1, (x, -0.76, -0.12)), DARK, agent)
add(rounded_box('bridge', (0.24, 0.1, 0.09), 0.03, (0, -0.8, -0.05), 3), DARK, agent)
add(arc('smirk', 0.26, 0.16, -0.58, 0.045, -0.76, 1.3, 0.55), DARK, agent)
for side in (-1, 1):
    add(plate('bow', fillet([(0, -1.22), (side * 0.48, -1.46), (side * 0.48, -0.98)][::side], 0.08), 0.08, 0.04, 0, -0.42), TOMATO, agent)
add(ball('knot', 0.13, (0, -0.5, -1.22)), WHITE, agent)

# Lessons: a book in a graduate cap
book = root('book')
add(rounded_box('pages', (1.5, 0.44, 1.72), 0.05, (0.06, 0, -0.42)), WHITE, book)
for y in (-0.27, 0.27):
    add(rounded_box('cover', (1.62, 0.12, 1.9), 0.055, (0, y, -0.42)), TOMATO, book)
add(rounded_box('spine', (0.16, 0.62, 1.9), 0.07, (-0.78, 0, -0.42)), TOMATO, book)
eyes(book, 0.28, -0.36, -0.2, 0.23)
add(arc('smile', 0.25, 0.18, -0.62, 0.05, -0.36, 1.12, 0.76), DARK, book)
add(turned('band', [(0.0, 0.5), (0.52, 0.5), (0.56, 0.86), (0.0, 0.86)]), DARK, book)
board = add(rounded_box('board', (1.35, 1.35, 0.1), 0.04), DARK, book)
board.data.transform(Matrix.Translation((0, 0, 0.92)) @ Matrix.Rotation(math.radians(45), 4, 'Z'))
tube('cord', [(0, 0, 1.0), (0.5, -0.2, 1.0), (0.84, -0.34, 0.94), (0.88, -0.36, 0.5)], 0.035, YELLOW, book)
add(ball('tassel', 0.11, (0.88, -0.36, 0.42), (1, 1, 1.5)), YELLOW, book)

CAST = {
    'clinics': (kit, ('heart', 'calendar'), ('calendar', 'smiley', 'gear', 'loupe'), 2.6),
    'ai': (chip, ('bulb', 'bolt'), ('loupe', 'chat', 'headphones', 'code'), 2.75),
    'chatbots': (bubble, ('bolt', 'envelope'), ('chat', 'envelope', 'gear', 'smiley'), 2.75),
    'teaching': (book, ('pencil', 'code'), ('bulb', 'smiley', 'rocket', 'loupe'), 2.9),
    'ai-agents': (agent, ('folder', 'code'), ('folder', 'gear', 'heart', 'chart'), 3.1),
}
for service, (main, hero, inside, width) in CAST.items():
    roots = [pick(n) for n in hero]
    main.name = 'main'
    save(f'services/{service}.glb', [main, *roots])
    main.name = service + '_main'
    save(f'services/{service}-inside.glb', [pick(n) for n in inside])
    show({main: ((0, 0, 0.2 if main is agent else 0), (12, 0, -24), 1)}, 960, 960, width, OUT + f'services/{service}.png')
