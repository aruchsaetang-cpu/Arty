"""GATSBY FUNERAL - cinematic intro title (real 3D, Blender Cycles CPU).

  /root/.venvs/bpy/bin/python shorts/gatsby/intro.py                # render all needed frames (resumable)
  STILLS=40,48,70 /root/.venvs/bpy/bin/python shorts/gatsby/intro.py  # test stills only
Env: SAMPLES (24), SCALE (100 = 1920x1080), OUT (frames dir).
Frames 1..BG_IN-1 and FADE1..N are pure black and are made in post.py (not rendered).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import bpy
import glib as G
from timing import INTRO as T

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT", os.path.join(HERE, "frames_intro"))
SAMPLES = int(os.environ.get("SAMPLES", "24"))
SCALE = int(os.environ.get("SCALE", "100"))

scn = G.reset()
G.render_settings(scn, samples=SAMPLES)
scn.render.resolution_percentage = SCALE
scn.render.motion_blur_position = "START"      # shutter opens on the frame: the title cut lands exactly on HIT
scn.frame_start, scn.frame_end = 1, T["N"]
rng = np.random.default_rng(7)

# ------------------------------------------------------------------ title lockup
gold = G.gold_mat("champagne", base=(0.95, 0.80, 0.55), rough=0.24)
gold2 = G.gold_mat("champagne_line2", base=(0.93, 0.84, 0.68), rough=0.3)
Y2 = -1.2                                   # line 2 sits 1.2 m in front of line 1 -> real parallax in the dolly
l1 = G.text("GATSBY", weight=300, size=1.0, spacing=1.45, extrude=0.06, bevel=0.012, mat=gold, loc=(0, 0, 0.30))
l2 = G.text("FUNERAL", weight=400, size=0.34, spacing=2.1, extrude=0.03, bevel=0.006, mat=gold2, loc=(0, Y2, -0.52))
bpy.context.view_layer.update()
W1 = l1.dimensions.x; W2 = l2.dimensions.x
bars = []
for s in (-1, 1):   # thin art-deco rules either side of line 2
    bars.append(G.bar(f"rule{s}", (0.55, 0.012, 0.012), (s * (W2 / 2 + 0.45), Y2, -0.52), gold2))
title = [l1, l2] + bars
print("title widths", round(W1, 2), round(W2, 2))

ZC = 0.05                                      # optical centre of the lockup
D = W1 / (0.4235 * 0.40)                       # GATSBY spans 40% of frame width when settled (85 mm)
D0 = D / 5.2                                   # enormous: letters sliced by the frame edges
print("D", round(D, 2), "D0", round(D0, 2))

# ------------------------------------------------------------------ atmosphere
haze = G.volume_mat("haze", density=0.010, color=(0.92, 0.88, 0.80), aniso=0.6, noise_amt=0.7, noise_scale=0.045)
vol = G.box_volume("haze", (0, -10, 2), (90, 110, 50), haze)
noise = haze.node_tree.nodes[haze["noise_node"]]
noise.inputs["W"].default_value = 0.0
noise.inputs["W"].keyframe_insert("default_value", frame=1)
noise.inputs["W"].default_value = 0.35
noise.inputs["W"].keyframe_insert("default_value", frame=T["N"])

# stars far behind
n = 900
pts = np.c_[rng.uniform(-70, 70, n), rng.uniform(85, 110, n), rng.uniform(-30, 42, n)]
G.points_mesh("stars", pts, rng.uniform(0.025, 0.07, n) * (rng.random(n) ** 2 * 1.5 + 0.4),
              G.emit_mat("star", (0.9, 0.92, 1.0), 6.0), subdiv=1)

# dust / embers between camera path and title, three drifting layers
dust_m = G.emit_mat("dust", (1.0, 0.78, 0.45), 5.0)
for i, (cnt, drift) in enumerate([(700, (0.6, 0.0, 0.5)), (600, (-0.5, 0.0, 0.35)), (500, (0.25, 0.0, -0.3))]):
    y = rng.uniform(-D * 1.15, 14, cnt)
    spread = 0.26 * (y + D * 1.2) + 1.5        # roughly fills the view cone from the far camera position
    pts = np.c_[rng.uniform(-1, 1, cnt) * spread * 1.1, y, rng.uniform(-1, 1, cnt) * spread * 0.62 + ZC]
    ob = G.points_mesh(f"dust{i}", pts, rng.uniform(0.004, 0.016, cnt), dust_m, subdiv=1)
    ob.location = (0, 0, 0); ob.keyframe_insert("location", frame=1)
    ob.location = drift; ob.keyframe_insert("location", frame=T["N"])
    G.key_linear(ob)

# ------------------------------------------------------------------ lights
cam = G.camera(lens=85, fstop=2.0)
key = G.area_light("key", 2600, 14, color=(1.0, 0.93, 0.82), loc=(0, 1.2, 2.0))
key.parent = cam                                # metal faces always mirror this soft box -> readable gold
shafts = []
for x, e in ((-9, 9000), (-1.5, 12000), (7, 8000)):
    s = G.spot(f"shaft{x}", e, (x, 26, 15), (x * 0.25, -25, -4), angle_deg=11, blend=0.4, color=(1.0, 0.84, 0.58))
    shafts.append((s, e))
rimr = G.spot("rim", 1500, (6, 6, 5), (0, 0, 0), angle_deg=25, blend=0.5, color=(1.0, 0.9, 0.75))
rimr.visible_volume_scatter = False
shafts.append((rimr, 1500))
green = G.points_mesh("greenlight", np.array([[-26.0, 80.0, -4.0]]), [0.25], G.emit_mat("green", (0.25, 1.0, 0.45), 40.0), subdiv=2)
gl = bpy.data.lights.new("greenpt", "POINT"); gl.energy = 1500; gl.color = (0.3, 1.0, 0.5); gl.shadow_soft_size = 0.3
glo = G.link(bpy.data.objects.new("greenpt", gl)); glo.location = (-26, 78, -4)
shafts.append((glo, 1500))


def bg_gain(f):
    g = G.smooth((f - T["BG_IN"] + 4) / (T["BG_FULL"] - T["BG_IN"] + 4))
    flash = 0.9 * math.exp(-max(0, f - T["HIT"]) / 4.0) if f >= T["HIT"] else 0.0
    return g * (1 + flash)


# ------------------------------------------------------------------ camera move
def cam_dist(f):
    a, b = D0, D0 * 1.12
    if f < T["HIT"]:
        return D0 * 0.9
    if f <= T["ZOOM0"]:
        return a + (b - a) * (f - T["HIT"]) / (T["ZOOM0"] - T["HIT"])
    over = D * 1.05
    if f <= T["LAND"]:
        x = (f - T["ZOOM0"]) / (T["LAND"] - T["ZOOM0"])
        e = 1 - (1 - x) ** 4                      # violent start, long soft ease-out (like the reference)
        return math.exp(math.log(b) + (math.log(over) - math.log(b)) * e)
    if f <= T["SETTLE"]:
        return over + (D - over) * G.smoother((f - T["LAND"]) / (T["SETTLE"] - T["LAND"]))
    return D * (1 - 0.06 * G.smooth((f - T["SETTLE"]) / (T["N"] - T["SETTLE"]) * 1.4) ** 1.0)


def cam_off(f):   # starts off-centre (letters sliced), slides to centre during the zoom
    if f < T["ZOOM0"]:
        x = (f - T["HIT"]) / (T["ZOOM0"] - T["HIT"])
        return W1 * (0.16 - 0.03 * max(0, x)), 0.10
    x = G.ease_out_cubic((f - T["ZOOM0"]) / (T["LAND"] - T["ZOOM0"] + 4))
    return W1 * 0.13 * (1 - x), 0.10 * (1 - x)


for f in range(1, T["N"] + 1):
    d = cam_dist(f); ox, oz = cam_off(f)
    if f < T["HIT"]:   # establishing: slow drift up through the haze toward the light
        k = (f - 1) / (T["HIT"] - 1)
        cam.location = (W1 * 0.18, -d, ZC - 0.6 + 0.5 * k)
        cam.rotation_euler = (math.pi / 2 + math.radians(7 - 4 * k), 0, 0)
    else:
        cam.location = (ox, -d, ZC + oz)
        cam.rotation_euler = (math.pi / 2, 0, 0)
    cam.data.dof.focus_distance = d if f >= T["HIT"] else 30.0
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    cam.data.dof.keyframe_insert("focus_distance", frame=f)
    g = bg_gain(f)
    for s, e in shafts:
        s.data.energy = e * g; s.data.keyframe_insert("energy", frame=f)
    key.data.energy = 2600 * (1 + 0.6 * math.exp(-max(0, f - T["HIT"]) / 5.0)); key.data.keyframe_insert("energy", frame=f)
G.key_linear(cam); G.key_linear(cam.data)
for s, _ in shafts: G.key_linear(s.data)
G.key_linear(key.data)

for ob in title:   # hard cut-in of the title on HIT
    ob.hide_render = True; ob.keyframe_insert("hide_render", frame=1)
    ob.hide_render = False; ob.keyframe_insert("hide_render", frame=T["HIT"])

if __name__ == "__main__":
    stills = os.environ.get("STILLS")
    if stills:
        frames = [int(s) for s in stills.split(",")]
        G.render_frames(frames, OUT + "_test", "intro-test")
    else:
        G.render_frames(range(T["BG_IN"], T["FADE1"]), OUT, "intro")
