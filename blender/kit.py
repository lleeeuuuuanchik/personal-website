"""Shared modelling, export and render helpers for the site objects."""
import math
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

ROOT = Path(__file__).resolve().parent.parent
OUT = str(ROOT / 'blender/out') + '/'
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def material(name, hex_color, rough=0.35, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    srgb = [int(hex_color[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    b.inputs['Base Color'].default_value = (*lin, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = coat
    return m


TOMATO = material('tomato', 'FF4A26', 0.3, 0.6)
COBALT = material('cobalt', '2B4BF2', 0.4, 0.3)
WHITE = material('white', 'F7F6F2', 0.4, 0.2)
SHELL = material('shell', 'EDE8DB', 0.5)
DARK = material('dark', '15161A', 0.18, 0.8)
YELLOW = material('yellow', 'FFC933', 0.4)


def root(name):
    e = bpy.data.objects.new(name, None)
    scene.collection.objects.link(e)
    return e


def add(obj, mat, parent):
    if obj.name not in scene.collection.objects:
        scene.collection.objects.link(obj)
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    obj.parent = parent
    return obj


def to_mesh(obj):
    """Curves and text become meshes so glTF gets clean geometry."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    mesh = bpy.data.meshes.new_from_object(obj.evaluated_get(dg))
    new = bpy.data.objects.new(obj.name + '_mesh', mesh)
    new.matrix_world = obj.matrix_world.copy()
    name = obj.name
    bpy.data.objects.remove(obj)
    new.name = name
    return new


def smooth(obj, angle=35):
    obj.data.shade_smooth()
    obj.data.set_sharp_from_angle(angle=math.radians(angle))
    return obj


def fillet(points, radius, steps=6):
    out = []
    n = len(points)
    for i in range(n):
        p, a, b = Vector(points[i]), Vector(points[i - 1]), Vector(points[(i + 1) % n])
        r = min(radius, (a - p).length * 0.45, (b - p).length * 0.45)
        s, e = p + (a - p).normalized() * r, p + (b - p).normalized() * r
        for k in range(steps + 1):
            t = k / steps
            out.append(s * (1 - t) ** 2 + p * 2 * t * (1 - t) + e * t ** 2)
    return out


def inset(points, d):
    """Moves every edge of a counter-clockwise outline inwards by d."""
    n, lines = len(points), []
    for i in range(n):
        a, b = Vector(points[i]), Vector(points[(i + 1) % n])
        u = (b - a).normalized()
        lines.append((a + Vector((-u.y, u.x)) * d, u))
    out = []
    for i in range(n):
        (p, u), (q, v) = lines[i - 1], lines[i]
        t = ((q.x - p.x) * v.y - (q.y - p.y) * v.x) / (u.x * v.y - u.y * v.x)
        out.append(p + u * t)
    return out


def plate(name, points, depth, bevel, offset=0.0, y=0.0, holes=()):
    """Flat outline extruded towards the viewer, standing in the XZ plane."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions, cu.fill_mode = '2D', 'BOTH'
    cu.extrude, cu.bevel_depth, cu.bevel_resolution, cu.offset = depth, bevel, 4, offset
    for outline in (points, *holes):
        sp = cu.splines.new('POLY')
        sp.points.add(len(outline) - 1)
        for q, p in zip(sp.points, outline):
            q.co = (p[0], p[1], 0, 1)
        sp.use_cyclic_u = True
    o = bpy.data.objects.new(name, cu)
    scene.collection.objects.link(o)
    o.rotation_euler = (math.pi / 2, 0, 0)
    o.location = (0, y, 0)
    return smooth(to_mesh(o))


def rounded_box(name, size, bevel, loc=(0, 0, 0), segments=6):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    m = o.modifiers.new('b', 'BEVEL')
    m.width, m.segments = bevel, segments
    new = to_mesh(o)
    return smooth(new, 40)


def loft(name, rings, count=72):
    """rings: (half size, z, squareness) from bottom to the centre of the top."""
    verts, faces = [], []
    for half, z, power in rings:
        for i in range(count):
            a = 2 * math.pi * i / count
            c, s = math.cos(a), math.sin(a)
            verts.append((math.copysign(abs(c) ** (2 / power), c) * half,
                          math.copysign(abs(s) ** (2 / power), s) * half, z))
    for r in range(len(rings) - 1):
        for i in range(count):
            j = (i + 1) % count
            faces.append((r * count + i, r * count + j, (r + 1) * count + j, (r + 1) * count + i))
    faces.append(tuple(reversed(range(count))))
    faces.append(tuple(range((len(rings) - 1) * count, len(rings) * count)))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    return smooth(bpy.data.objects.new(name, me), 50)


def arc(name, rx, rz, z, thick, y, start, sweep):
    """Tube bent along an ellipse, used for mouths. Angles are in half turns."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = '3D', abs(thick), 3, True
    sp = cu.splines.new('POLY')
    sp.points.add(14)
    for i, q in enumerate(sp.points):
        a = math.pi * (start + sweep * i / 14)
        q.co = (math.cos(a) * rx, y, z + math.sin(a) * rz, 1)
    o = bpy.data.objects.new(name, cu)
    scene.collection.objects.link(o)
    return smooth(to_mesh(o), 60)


def ball(name, radius, loc=(0, 0, 0), scale=(1, 1, 1)):
    n = 28 if radius > 0.6 else 20 if radius > 0.25 else 12
    bpy.ops.mesh.primitive_uv_sphere_add(segments=n, ring_count=n * 2 // 3, radius=radius)
    o = bpy.context.object
    o.name = name
    o.data.transform(Matrix.Translation(loc) @ Matrix.Diagonal((*scale, 1)))
    return smooth(o, 60)


def ring(name, major, minor, loc=(0, 0, 0), scale=(1, 1, 1)):
    """Torus facing the viewer."""
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor, major_segments=36, minor_segments=10)
    o = bpy.context.object
    o.name = name
    o.data.transform(Matrix.Translation(loc) @ Matrix.Diagonal((*scale, 1)) @ Matrix.Rotation(math.pi / 2, 4, 'X'))
    return smooth(o, 60)


def turned(name, profile, sides=36, angle=35):
    """Solid of revolution around Z from (radius, z) pairs, bottom to top."""
    verts = [(math.cos(2 * math.pi * i / sides) * q, math.sin(2 * math.pi * i / sides) * q, z)
             for q, z in profile for i in range(sides)]
    faces = [(k * sides + i, k * sides + (i + 1) % sides, (k + 1) * sides + (i + 1) % sides, (k + 1) * sides + i)
             for k in range(len(profile) - 1) for i in range(sides)]
    faces += [tuple(reversed(range(sides))), tuple(range((len(profile) - 1) * sides, len(profile) * sides))]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    return smooth(bpy.data.objects.new(name, me), angle)


def tube(name, points, thick, mat, parent):
    """Round-ended tube through 3D points."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', thick, 3
    sp = cu.splines.new('POLY')
    sp.points.add(len(points) - 1)
    for q, p in zip(sp.points, points):
        q.co = (*p, 1)
    o = bpy.data.objects.new(name, cu)
    scene.collection.objects.link(o)
    add(smooth(to_mesh(o), 60), mat, parent)
    for p in (points if len(points) < 5 else (points[0], points[-1])):
        add(ball(name + '_end', thick, p), mat, parent)


def export(filename):
    bpy.ops.export_scene.gltf(filepath=str(ROOT / 'public/models' / filename), export_format='GLB',
                              export_yup=True, export_apply=True, export_texcoords=False)


# Stills
scene.render.engine = 'CYCLES'
scene.cycles.samples = 96
scene.cycles.use_denoising = True
prefs = bpy.context.preferences.addons['cycles'].preferences
try:
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    scene.cycles.device = 'GPU'
except Exception as err:
    print('CPU render', err)
scene.view_settings.view_transform = 'Standard'
scene.world = bpy.data.worlds.new('w')
scene.world.use_nodes = True
scene.world.node_tree.nodes['Background'].inputs[0].default_value = (0.9, 0.93, 1, 1)
scene.world.node_tree.nodes['Background'].inputs[1].default_value = 0.55


def light(loc, power, size):
    d = bpy.data.lights.new('l', 'AREA')
    d.energy, d.size = power, size
    o = bpy.data.objects.new('l', d)
    scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()


light((-4, -5, 6), 300, 4)
light((5, -4, 1), 120, 4)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
scene.collection.objects.link(cam)
scene.camera = cam
cam.location = (0, -12, 0)
cam.rotation_euler = (math.pi / 2, 0, 0)
cam.data.lens = 70
scene.render.film_transparent = True


def show( placement, w, h, ortho_width, path):
    for r in [o for o in scene.objects if o.type == 'EMPTY' and not o.parent]:
        on = r in placement
        for o in [r, *r.children_recursive]:
            o.hide_render = not on
    for r, (loc, rot, s) in placement.items():
        r.location, r.scale = loc, (s, s, s)
        r.rotation_euler = [math.radians(a) for a in rot]
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = ortho_width
    scene.render.resolution_x, scene.render.resolution_y = w, h
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
