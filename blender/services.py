"""3D scenes for the first screens of the service pages: one file per service with the main object and two small ones.
Project pages get two small objects each, in public/models/work.
Run after about.py: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/services.py
Then for each png in blender/out/small: cwebp -q 84 -alpha_q 90 NAME.png -o public/img/services/small/NAME.webp
"""
import re
import sys
from pathlib import Path

here = Path(__file__).parent
sys.path.insert(0, str(here))
# Everything in about.py up to the stills builds the models
exec(compile(re.split(r"\nS = OUT", (here / 'about.py').read_text())[0], str(here / 'about.py'), 'exec'))

cursor.parent = window
cursor.location = (0.8, -0.6, -0.5)
cursor.rotation_euler = (0, math.radians(-10), math.radians(14))
cursor.scale = (0.6, 0.6, 0.6)
spanner = root('spanner')
wrench.parent = spanner
wrench.rotation_euler = (0, math.radians(38), 0)
# The page moves the pupils after the cursor, so they start in the middle
for o in (*bag.children, *server.children):
    if o.name.startswith('pupil'):
        o.data.transform(Matrix.Translation((-0.05, 0, 0)))

# Two objects for "what is inside" that the pile does not have
card = root('card')
add(rounded_box('plastic', (2.1, 0.2, 1.36), 0.09), COBALT, card)
add(rounded_box('chip', (0.4, 0.08, 0.32), 0.035, (-0.62, -0.1, 0.12)), YELLOW, card)
add(rounded_box('number', (1.5, 0.06, 0.13), 0.025, (-0.08, -0.1, -0.36)), WHITE, card)
add(ball('seal', 0.17, (0.6, -0.09, 0.34), (1, 0.35, 1)), TOMATO, card)
chart = root('chart')
for x, h, m in ((-0.68, 0.8, YELLOW), (0, 1.3, TOMATO), (0.68, 1.9, COBALT)):
    add(rounded_box('bar', (0.52, 0.52, h), 0.12, (x, 0, h / 2 - 0.9)), m, chart)

calendar = root('calendar')
add(rounded_box('sheet', (1.8, 0.3, 1.8), 0.14), WHITE, calendar)
add(rounded_box('head', (1.8, 0.36, 0.52), 0.14, (0, 0, 0.66)), TOMATO, calendar)
for x in (-0.45, 0.45):
    tube('hook', [(x, -0.12, 0.72), (x, -0.12, 1.08)], 0.07, DARK, calendar)
for i in range(9):
    add(rounded_box('day', (0.3, 0.1, 0.26), 0.05, (0.5 * (i % 3 - 1), -0.14, 0.14 - 0.4 * (i // 3)), 3), YELLOW if i == 4 else COBALT, calendar)

# Umlautik: the letter Ü, its dots are eyes
umlaut = root('umlaut')
bend = [(0.55 * math.cos(math.pi * (1 + i / 16)), 0, -0.35 + 0.55 * math.sin(math.pi * (1 + i / 16))) for i in range(17)]
tube('stem', [(-0.55, 0, 0.35), *bend, (0.55, 0, 0.35)], 0.27, COBALT, umlaut)
for x, m in ((-0.44, TOMATO), (0.44, YELLOW)):
    add(ball('dot', 0.36, (x, 0, 1.02)), m, umlaut)
    add(ball('eye', 0.24, (x, -0.2, 1.04), (1, 0.8, 1)), WHITE, umlaut)
    add(ball('pupil', 0.125, (x, -0.36, 1.04), (1, 0.5, 1)), DARK, umlaut)

# Hero: the main object and two small ones. Inside: one object per card, in the order of the texts in services.ts
CAST = {
    'landing': (small['rocket'], ('bolt', 'star'), ('folder', 'palette', 'envelope', 'bolt')),
    'company': (window, ('envelope', 'picture'), ('star', 'gear', 'heart', 'loupe')),
    'shop': (bag, ('heart', 'donut'), ('loupe', 'bag', 'card', 'smiley')),
    'service': (server, ('code', 'gear'), ('rocket', 'smiley', 'chart', 'code')),
    'design': (bezier, ('palette', 'pencil'), ('pencil', 'picture', 'mouse', 'folder')),
    'fixes': (spanner, ('bug', 'bulb'), ('bolt', 'bug', 'bulb', 'floppy')),
}
ready = {**small, 'bag': bag, 'card': card, 'chart': chart, 'calendar': calendar, 'umlaut': umlaut}
WORK = {
    'agents-place': ('chat', 'bolt'),
    'dzyrd': ('headphones', 'chart'),
    'obolochka': ('bag', 'heart'),
    'os-calendar': ('calendar', 'heart'),
    'umlautik': ('umlaut', 'headphones'),
}


def pick(name):
    if name not in ready:
        ready[name] = borrowed(name)
    if name in found:
        found[name].name = name + '_body'
    ready[name].name = name
    return ready[name]


def save(filename, roots):
    bpy.ops.object.select_all(action='DESELECT')
    for r in roots:
        for o in (r, *r.children_recursive):
            o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=str(ROOT / 'public/models' / filename), export_format='GLB', use_selection=True,
                              export_yup=True, export_apply=True, export_texcoords=False)


for folder in ('services', 'work'):
    (ROOT / 'public/models' / folder).mkdir(exist_ok=True)
for service, (main, hero, inside) in CAST.items():
    roots = [pick(n) for n in hero]
    main.name = 'main'
    save(f'services/{service}.glb', [main, *roots])
    main.name = service + '_main'
    save(f'services/{service}-inside.glb', [pick(n) for n in inside])
for project, names in WORK.items():
    save(f'work/{project}.glb', [pick(n) for n in names])

for n in sorted({n for _, hero, inside in CAST.values() for n in (*hero, *inside)} | {n for names in WORK.values() for n in names}):
    show({ready[n]: ((0, 0, 0), (6, 0, -20), 1)}, 320, 320, 2.6, OUT + f'small/{n}.png')
