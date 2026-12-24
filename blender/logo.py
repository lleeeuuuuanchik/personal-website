"""Logo: the letter Л as a character. Renders one full turn as a sprite strip plus the site icon.
Run: /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P blender/logo.py
Then: ffmpeg -y -i blender/out/logo_%02d.png -vf tile=72x1 -frames:v 1 blender/out/logo.png && cwebp -q 76 blender/out/logo.png -o app/assets/logo.webp
      ffmpeg -y -i blender/out/logo_00.png -frames:v 1 -vf scale=96:-1 public/icon.png
      cwebp -q 84 blender/out/portrait.png -o public/img/portrait.webp
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F403

FRAMES = 72

logo = root('logo')
shape = [(-0.98, -0.95), (-0.3, -0.95), (-0.14, -0.2), (0.24, -0.2), (0.24, -0.95), (0.92, -0.95), (0.92, 0.95), (-0.62, 0.95)]
add(plate('rim', fillet(shape, 0.24), 0.2, 0.1, 0.06), WHITE, logo)
front = fillet(inset(shape, 0.1), 0.17)
add(plate('front', front, 0.2, 0.1, -0.05, -0.12), TOMATO, logo)
add(plate('back', front, 0.2, 0.1, -0.05, 0.12), TOMATO, logo)
for x in (-0.16, 0.44):
    add(ball('eye', 0.27, (x, -0.42, 0.42), (1, 0.6, 1)), WHITE, logo)
    # Смотрит вправо, на меню
    add(ball('pupil', 0.14, (x + 0.07, -0.56, 0.42), (1, 0.5, 1)), DARK, logo)

scene.cycles.samples = 48
for i in range(FRAMES):
    show({logo: ((0, 0, 0), (8, 0, -14 + 360 * i / FRAMES), 1)}, 112, 112, 2.5, f'{OUT}logo_{i:02d}.png')

# Большой портрет для страницы «Обо мне», пока нет фото
scene.cycles.samples = 96
show({logo: ((0, 0, 0), (8, 0, -14), 1)}, 900, 900, 2.5, OUT + 'portrait.png')
