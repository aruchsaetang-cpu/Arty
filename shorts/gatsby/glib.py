"""Shared Blender (bpy 5.3) helpers for the GATSBY FUNERAL intro / outro.

Run only inside /root/.venvs/bpy/bin/python. Cycles CPU. Text stands in the XZ plane facing -Y;
the camera sits on -Y looking +Y.
"""
import math, os, time
import bpy, bmesh
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene


def render_settings(scn, samples=24, w=1920, h=1080, fps=30):
    scn.render.engine = "CYCLES"; scn.cycles.device = "CPU"
    scn.cycles.samples = samples; scn.cycles.use_adaptive_sampling = True; scn.cycles.adaptive_threshold = 0.02
    scn.cycles.use_denoising = True; scn.cycles.denoiser = "OPENIMAGEDENOISE"
    scn.cycles.max_bounces = 4; scn.cycles.diffuse_bounces = 1; scn.cycles.glossy_bounces = 2
    scn.cycles.transmission_bounces = 0; scn.cycles.volume_bounces = 0; scn.cycles.transparent_max_bounces = 4
    scn.cycles.sample_clamp_indirect = 4.0; scn.cycles.sample_clamp_direct = 30.0
    scn.cycles.volume_step_rate = 4.0; scn.cycles.volume_max_steps = 256
    scn.cycles.caustics_reflective = False; scn.cycles.caustics_refractive = False
    scn.render.resolution_x, scn.render.resolution_y = w, h; scn.render.resolution_percentage = 100
    scn.render.fps = fps
    scn.render.use_persistent_data = True
    scn.render.use_motion_blur = True; scn.render.motion_blur_shutter = 0.5
    scn.view_settings.view_transform = "AgX"; scn.view_settings.look = "None"
    scn.view_settings.exposure = 0.0
    scn.render.image_settings.file_format = "PNG"; scn.render.image_settings.color_depth = "16"
    scn.render.image_settings.color_mode = "RGB"
    scn.render.threads_mode = "FIXED"; scn.render.threads = int(os.environ.get("THREADS", "4"))
    scn.world = bpy.data.worlds.new("w"); scn.world.use_nodes = True
    bg = scn.world.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0, 0, 0, 1); bg.inputs[1].default_value = 0


def link(obj, scn=None):
    (scn or bpy.context.scene).collection.objects.link(obj); return obj


# ------------------------------------------------------------------ materials
def gold_mat(name="champagne", base=(0.93, 0.77, 0.50), rough=0.26, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*base, 1)
    p.inputs["Metallic"].default_value = 1.0
    p.inputs["Roughness"].default_value = rough
    # faint brushed variation so the faces are not flat
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 3.0; n.inputs["Detail"].default_value = 4
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = rough * 0.75; mr.inputs["To Max"].default_value = rough * 1.3
    nt.links.new(n.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], p.inputs["Roughness"])
    if emit > 0:
        p.inputs["Emission Color"].default_value = (*base, 1); p.inputs["Emission Strength"].default_value = emit
    return m


def emit_mat(name, color, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = strength
    nt.links.new(e.outputs[0], nt.nodes["Material Output"].inputs[0])
    return m


def volume_mat(name, density=0.02, color=(0.95, 0.9, 0.82), aniso=0.55, noise_amt=0.0, noise_scale=0.08):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    v = nt.nodes.new("ShaderNodeVolumePrincipled")
    v.inputs["Color"].default_value = (*color, 1); v.inputs["Density"].default_value = density
    v.inputs["Anisotropy"].default_value = aniso
    if noise_amt > 0:   # drifting haze banks (heterogeneous, costs a little more)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = noise_scale; n.inputs["Detail"].default_value = 2
        n.noise_dimensions = "4D"; m["noise_node"] = n.name
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = 0.35; mr.inputs["From Max"].default_value = 0.75
        mr.inputs["To Min"].default_value = density * (1 - noise_amt); mr.inputs["To Max"].default_value = density * (1 + 2 * noise_amt)
        nt.links.new(n.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], v.inputs["Density"])
    nt.links.new(v.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    return m


# ------------------------------------------------------------------ geometry
def text(body, weight=300, size=1.0, spacing=1.0, extrude=0.05, bevel=0.01, mat=None, loc=(0, 0, 0), name=None):
    cu = bpy.data.curves.new(name or body, "FONT")
    cu.font = bpy.data.fonts.load(os.path.join(FONT_DIR, f"JosefinSans-{weight}.ttf"), check_existing=True)
    cu.body = body; cu.size = size; cu.space_character = spacing
    cu.align_x = "CENTER"; cu.align_y = "CENTER"
    cu.extrude = extrude; cu.bevel_depth = bevel; cu.bevel_resolution = 3; cu.offset = -bevel * 0.5
    cu.resolution_u = 24
    ob = link(bpy.data.objects.new(name or body, cu))
    ob.rotation_euler = (math.pi / 2, 0, 0); ob.location = loc
    if mat: cu.materials.append(mat)
    return ob


def bar(name, size, loc, mat):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(name, me)); ob.scale = size; ob.location = loc
    me.materials.append(mat)
    bev = ob.modifiers.new("b", "BEVEL"); bev.width = min(size) * 0.3; bev.segments = 2
    return ob


def box_volume(name, center, size, mat):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(name, me)); ob.location = center; ob.scale = size
    me.materials.append(mat)
    return ob


def points_mesh(name, pts, radii, mat, subdiv=1):
    """Many tiny icospheres in one mesh (dust motes / stars)."""
    bm = bmesh.new()
    for p, r in zip(pts, radii):
        g = bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=float(r))
        bmesh.ops.translate(bm, verts=g["verts"], vec=tuple(float(v) for v in p))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for poly in me.polygons: poly.use_smooth = True
    me.materials.append(mat)
    ob = link(bpy.data.objects.new(name, me))
    ob.visible_shadow = False
    return ob


def area_light(name, energy, size, color=(1, 0.95, 0.88), loc=(0, 0, 0), rot=(0, 0, 0), shape="DISK", volume=False):
    ld = bpy.data.lights.new(name, "AREA"); ld.energy = energy; ld.size = size; ld.shape = shape; ld.color = color
    ob = link(bpy.data.objects.new(name, ld)); ob.location = loc; ob.rotation_euler = rot
    ob.visible_volume_scatter = volume
    return ob


def spot(name, energy, loc, target, angle_deg=14, blend=0.35, color=(1.0, 0.86, 0.62), radius=0.05):
    ld = bpy.data.lights.new(name, "SPOT"); ld.energy = energy; ld.spot_size = math.radians(angle_deg)
    ld.spot_blend = blend; ld.color = color; ld.shadow_soft_size = radius
    ob = link(bpy.data.objects.new(name, ld)); ob.location = loc
    aim(ob, target)
    return ob


def aim(ob, target):
    from mathutils import Vector
    d = Vector(target) - Vector(ob.location)
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def camera(lens=85, fstop=2.8):
    cd = bpy.data.cameras.new("cam"); cd.lens = lens; cd.sensor_width = 36; cd.sensor_fit = "HORIZONTAL"
    cd.clip_start = 0.1; cd.clip_end = 1000
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop; cd.dof.aperture_blades = 0
    cam = link(bpy.data.objects.new("cam", cd)); bpy.context.scene.camera = cam
    cam.rotation_euler = (math.pi / 2, 0, 0)   # look along +Y
    return cam


def key_linear(idblock):
    ad = idblock.animation_data
    if not ad or not ad.action: return
    act = ad.action
    curves = []
    try:
        curves = list(act.fcurves)
    except Exception:
        pass
    if not curves:   # Blender 5 layered actions
        for lay in getattr(act, "layers", []):
            for st in lay.strips:
                for cb in st.channelbags:
                    curves += list(cb.fcurves)
    for fc in curves:
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"


# ------------------------------------------------------------------ easing
def smooth(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


def smoother(x):
    x = min(max(x, 0.0), 1.0); return x * x * x * (x * (6 * x - 15) + 10)


def ease_out_expo(x):
    x = min(max(x, 0.0), 1.0); return 1.0 if x >= 1 else 1 - 2 ** (-10 * x)


def ease_out_cubic(x):
    x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3


# ------------------------------------------------------------------ render loop
def render_frames(frames, outdir, tag=""):
    scn = bpy.context.scene
    os.makedirs(outdir, exist_ok=True)
    todo = [f for f in frames if not os.path.exists(os.path.join(outdir, f"f{f:04d}.png"))]
    print(f"[{tag}] {len(todo)} of {len(frames)} frames to render", flush=True)
    for f in todo:
        t0 = time.time()
        scn.frame_set(f)
        tmp = os.path.join(outdir, f"_tmp_f{f:04d}.png")
        scn.render.filepath = tmp
        bpy.ops.render.render(write_still=True)
        os.replace(tmp, os.path.join(outdir, f"f{f:04d}.png"))
        print(f"[{tag}] frame {f} {time.time() - t0:.1f}s", flush=True)
