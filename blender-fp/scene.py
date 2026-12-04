"""Fitness Park 3D logo sting, built procedurally.

Run: xvfb-run -a blender -b --factory-startup --python scene.py -- [--frames A-B] [--out DIR] [--save FILE.blend]
"""

import math
import sys

import bmesh
import bpy

ARGS = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []


def arg(name, default=None):
    return ARGS[ARGS.index(name) + 1] if name in ARGS else default


FPS = 30
END = 180  # 6 s
S = 3.3 / 1024  # logo artwork pixels -> metres (tile is 3.3 m)
CENTER_Z = 1.72  # logo centre height above the floor
YELLOW = "#FDD700"


def srgb(hex_color, alpha=1.0):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    h = hex_color.lstrip("#")
    return (lin(int(h[0:2], 16)), lin(int(h[2:4], 16)), lin(int(h[4:6], 16)), alpha)


# ---------------------------------------------------------------- scene setup
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
scene.render.resolution_percentage = 100
scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, END
scene.view_settings.view_transform = "Standard"  # keeps the brand yellow exact (AgX desaturates it)
scene.view_settings.look = "None"
ee = scene.eevee
ee.taa_render_samples = 16
ee.use_bloom = True
ee.bloom_threshold = 1.0
ee.bloom_intensity = 0.035
ee.bloom_radius = 5.0
ee.use_ssr = True
ee.use_gtao = True
ee.gtao_distance = 0.6
ee.use_soft_shadows = True
ee.shadow_cube_size = "1024"
ee.shadow_cascade_size = "2048"

world = bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = srgb("#03090C")
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0


def principled(name, base, rough=0.4, metal=0.0, emit=None, emit_strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = srgb(base)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if emit:
        p.inputs["Emission Color"].default_value = srgb(emit)
        p.inputs["Emission Strength"].default_value = emit_strength
    return m


def mesh_object(name, bm, material, parent=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    scene.collection.objects.link(ob)
    ob.data.materials.append(material)
    if parent:
        ob.parent = parent
    return ob


def prism(points_xz, depth):
    """Polygon in the XZ plane (facing -Y, the camera), extruded backwards by depth."""
    bm = bmesh.new()
    verts = [bm.verts.new((x, 0.0, z)) for x, z in points_xz]
    face = bm.faces.new(verts)
    bmesh.ops.recalc_face_normals(bm, faces=[face])
    if face.normal.y > 0:
        face.normal_flip()
    ext = bmesh.ops.extrude_face_region(bm, geom=[face])
    moved = [v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, depth, 0), verts=moved)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def bevel(ob, width, segments=3):
    mod = ob.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    mod.harden_normals = False
    ob.data.use_auto_smooth = True
    sm = ob.modifiers.new("Smooth", "WEIGHTED_NORMAL")
    sm.keep_sharp = True


def px(x, y):
    return ((x - 512) * S, -(y - 512) * S)


def rounded_square(size, radius, seg=12):
    h = size / 2
    pts = []
    for cx, cz, a0 in ((h - radius, h - radius, 0), (-h + radius, h - radius, 90), (-h + radius, -h + radius, 180), (h - radius, -h + radius, 270)):
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg)
            pts.append((cx + radius * math.cos(a), cz + radius * math.sin(a)))
    return pts


def key(ob, path, frame, value, interp="BEZIER", easing="AUTO"):
    setattr(ob, path, value) if not isinstance(value, tuple) else None
    if isinstance(value, tuple):
        getattr(ob, path)[:] = value
    ob.keyframe_insert(path, frame=frame)
    for fc in (ob.animation_data.action.fcurves if ob.animation_data and ob.animation_data.action else []):
        if fc.data_path != path:
            continue
        for kp in fc.keyframe_points:
            if int(round(kp.co.x)) == frame:
                kp.interpolation = interp
                kp.easing = easing


# ---------------------------------------------------------------- the set
floor_mat = principled("Floor", "#05090B", rough=0.12)
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=40)
floor = mesh_object("Floor", bm, floor_mat)

backdrop_mat = principled("Backdrop", "#04161C", rough=0.6, emit="#0A3A44", emit_strength=0.35)
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30)
backdrop = mesh_object("Backdrop", bm, backdrop_mat)
backdrop.rotation_euler = (math.radians(90), 0, 0)
backdrop.location = (0, 9, 6)

# Yellow light strip on the floor behind the logo: drives the bloom.
strip_mat = principled("Strip", YELLOW, rough=0.3, emit=YELLOW, emit_strength=12.0)
bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1)
strip = mesh_object("Strip", bm, strip_mat)
strip.scale = (6.5, 0.05, 0.05)
strip.location = (0, 1.6, 0.03)

# ---------------------------------------------------------------- logo
logo = bpy.data.objects.new("Logo", None)
scene.collection.objects.link(logo)
logo.location = (0, 0, CENTER_Z)

tile_mat = bpy.data.materials.new("Tile")
tile_mat.use_nodes = True
nt = tile_mat.node_tree
p = nt.nodes["Principled BSDF"]
tc = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
mix = nt.nodes.new("ShaderNodeMath")
mix.operation = "ADD"
half = nt.nodes.new("ShaderNodeMath")
half.operation = "MULTIPLY"
half.inputs[1].default_value = 0.5
inv = nt.nodes.new("ShaderNodeMath")
inv.operation = "SUBTRACT"
inv.inputs[0].default_value = 1.0
ramp = nt.nodes.new("ShaderNodeValToRGB")
cr = ramp.color_ramp
cr.elements[0].position, cr.elements[0].color = 0.0, srgb("#070B0F")
cr.elements[1].position, cr.elements[1].color = 1.0, srgb("#004250")
e = cr.elements.new(0.55)
e.color = srgb("#0B181F")
e = cr.elements.new(0.82)
e.color = srgb("#0B2E36")
nt.links.new(tc.outputs["Generated"], sep.inputs[0])
nt.links.new(sep.outputs["X"], mix.inputs[0])
nt.links.new(sep.outputs["Z"], inv.inputs[1])
nt.links.new(inv.outputs[0], mix.inputs[1])
nt.links.new(mix.outputs[0], half.inputs[0])
nt.links.new(half.outputs[0], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], p.inputs["Base Color"])
nt.links.new(ramp.outputs["Color"], p.inputs["Emission Color"])
p.inputs["Emission Strength"].default_value = 0.9
p.inputs["Roughness"].default_value = 0.28
p.inputs["Metallic"].default_value = 0.3

tile_holder = bpy.data.objects.new("TileHolder", None)
scene.collection.objects.link(tile_holder)
tile_holder.parent = logo
tile = mesh_object("Tile", prism(rounded_square(1024 * S, 230 * S), 0.22), tile_mat, tile_holder)
tile.location = (0, 0.14, 0)
bevel(tile, 0.04, 4)

white = principled("White", "#FFFFFF", rough=0.3, emit="#FFFFFF", emit_strength=0.04)
yellow = principled("Yellow", YELLOW, rough=0.3, emit=YELLOW, emit_strength=0.45)
MARKS = [
    ("Bar", [(240, 240), (367, 240), (367, 784), (240, 784)], white, 15),
    ("ChevronW", [(405, 240), (521, 240), (596, 512), (521, 784), (405, 784), (467, 512)], white, 23),
    ("ChevronY", [(563, 240), (692, 240), (836, 512), (692, 784), (563, 784), (707, 512)], yellow, 31),
]
for name, pts, mat, land in MARKS:
    holder = bpy.data.objects.new(name + "Holder", None)
    scene.collection.objects.link(holder)
    holder.parent = logo
    ob = mesh_object(name, prism([px(x, y) for x, y in pts], 0.26), mat, holder)
    ob.location = (0, -0.14, 0)
    bevel(ob, 0.025, 3)
    # Slide in from the left on the beat, decelerating, no overshoot.
    start = land - 12
    key(holder, "location", 1, (-7.0, 0, 0), "CONSTANT")
    key(holder, "location", start, (-7.0, 0, 0), "EXPO", "EASE_OUT")
    key(holder, "location", land, (0, 0, 0), "BEZIER")
    key(holder, "rotation_euler", start, (0, 0, math.radians(-50)), "EXPO", "EASE_OUT")
    key(holder, "rotation_euler", land, (0, 0, 0), "BEZIER")
    key(holder, "scale", 1, (0, 0, 0), "CONSTANT")
    key(holder, "scale", start, (1, 1, 1), "CONSTANT")

# Tile rises from below the floor behind the marks (elevation), f30 -> f60.
key(tile_holder, "location", 1, (0, 0, -3.6), "CONSTANT")
key(tile_holder, "location", 30, (0, 0, -3.6), "EXPO", "EASE_OUT")
key(tile_holder, "location", 62, (0, 0, 0), "BEZIER")

# ---------------------------------------------------------------- lights
def area(name, energy, color, size, loc, rot):
    light = bpy.data.lights.new(name, "AREA")
    light.energy = energy
    light.color = srgb(color)[:3]
    light.size = size
    ob = bpy.data.objects.new(name, light)
    scene.collection.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = tuple(math.radians(a) for a in rot)
    return ob


area("Key", 900, "#FFF1DC", 4, (-5, -6, 6), (55, 0, -40))
area("Rim", 700, "#58CFFF", 3, (5, 4, 4), (-60, 0, 140))
area("Fill", 120, "#FFFFFF", 6, (0, -9, 2), (85, 0, 0))

sweep_data = bpy.data.lights.new("Sweep", "POINT")
sweep_data.color = srgb(YELLOW)[:3]
sweep_data.shadow_soft_size = 0.4
sweep = bpy.data.objects.new("Sweep", sweep_data)
scene.collection.objects.link(sweep)
for f, x, w in ((70, -4.5, 0), (100, 0, 260), (130, 4.5, 0)):
    sweep.location = (x, -2.2, CENTER_Z + 0.6)
    sweep.keyframe_insert("location", frame=f)
    sweep_data.energy = w
    sweep_data.keyframe_insert("energy", frame=f)

# ---------------------------------------------------------------- camera
cam_data = bpy.data.cameras.new("Camera")
cam_data.lens = 50
cam_data.dof.use_dof = True
cam_data.dof.aperture_fstop = 2.8
cam = bpy.data.objects.new("Camera", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
target = bpy.data.objects.new("Target", None)
scene.collection.objects.link(target)
target.location = (0, 0, CENTER_Z)
cam_data.dof.focus_object = target
track = cam.constraints.new("TRACK_TO")
track.target = target
track.track_axis = "TRACK_NEGATIVE_Z"
track.up_axis = "UP_Y"


def orbit(yaw_deg, dist, height):
    a = math.radians(yaw_deg)
    return (dist * math.sin(a), -dist * math.cos(a), height)


# Three-quarter low angle -> frontal arrival -> slow push, then hold.
for f, yaw, dist, h in ((1, -38, 12.5, 0.9), (60, -14, 13.5, 1.6), (120, 0, 13.0, 1.9), (165, 3, 12.2, 1.95)):
    cam.location = orbit(yaw, dist, h)
    cam.keyframe_insert("location", frame=f)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = "BEZIER"
        kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"

# ---------------------------------------------------------------- output
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.filepath = (arg("--out", "//out/frames/") or "//out/frames/") + "f_"

if arg("--save"):
    bpy.ops.wm.save_as_mainfile(filepath=bpy.path.abspath(arg("--save")))

frames = arg("--frames")
if frames:
    a, b = (int(v) for v in frames.split("-"))
    scene.frame_start, scene.frame_end = a, b
    bpy.ops.render.render(animation=True)
