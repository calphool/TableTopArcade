# Draws SideView.png: a to-scale section through the middle of the case,
# built from the shapes in ReclinerArcade.FCMacro.
#
# Run from the repository folder with FreeCAD's command-line program, which
# includes matplotlib:
#   freecadcmd -c "exec(open('tools/sideview.py').read())"
# MACRO and OUT environment variables override the macro and output paths.
import os, math
import FreeCAD as App, Part
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Polygon, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(os.environ.get("SIDEVIEW_SCRIPT", "tools/sideview.py")))
src = os.environ.get("MACRO", os.path.join(HERE, "..", "ReclinerArcade.FCMacro"))
out = os.environ.get("OUT", os.path.join(HERE, "..", "SideView.png"))
g = {"RECLINER_TEST": True}
exec(compile(open(src).read(), src, "exec"), g)
P = {n: s for n, s, *_ in g["PARTS"]}; M = {n: s for n, s, _ in g["MOCK"]}

BG, CREAM, WALL, INK = "#D3D6DA", "#FBEFCB", "#1F2228", "#16181C"

def fz(v): return (-v.y, v.z)
def area(pts):
    return 0.5*sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(pts, pts[1:]+pts[:1]))
def inside(pt, poly):
    x, y = pt; c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:]+poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: c = not c
    return c
def section(shape, x):
    polys = []
    for w in shape.slice(App.Vector(1, 0, 0), x):
        pts = [fz(v) for v in w.discretize(QuasiDeflection=0.05)]
        if len(pts) > 2 and pts[0] == pts[-1]: pts = pts[:-1]
        if len(pts) > 2 and abs(area(pts)) > 0.01: polys.append(pts)
    verts, codes = [], []
    for i, p in enumerate(polys):
        depth = sum(inside(p[0], q) for j, q in enumerate(polys) if j != i)
        ccw = area(p) > 0
        if (depth % 2 == 0) != ccw: p = p[::-1]
        verts += p + [p[0]]; codes += [Path.MOVETO] + [Path.LINETO]*(len(p)-1) + [Path.CLOSEPOLY]
    return Path(verts, codes) if verts else None

W, H, DPI = 3200, 2760, 200
fig = plt.figure(figsize=(W/DPI, H/DPI), dpi=DPI, facecolor=BG)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_facecolor(BG)
X0, X1 = -150, 280; ppm = W/(X1-X0); Y0 = -68; Y1 = Y0 + H/ppm
ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1); ax.set_aspect("equal"); ax.axis("off")
LW = 0.9  # points, thin outlines

# Silhouette: base envelope + side panel outline, filled cream
env = section(g["envelope"], 0.0)
ax.add_patch(PathPatch(env, fc=CREAM, ec="none", zorder=1))
ax.add_patch(Polygon(g["side_o"], closed=True, fc=CREAM, ec="none", zorder=1))
# Back of the cooled stack sits between the side panels: show case walls sectioned at x = 0
for n in ("Base", "Deck", "Bezel", "Hood", "Back", "Port_Plate"):
    p = section(P[n], 0.0)
    if p: ax.add_patch(PathPatch(p, fc=WALL, ec=WALL, lw=LW, zorder=6))
# Side panel outline as a thin line, like looking through the near panel
so = list(g["side_o"]); edge_pts = so[1:] + [so[0]]   # skip the bottom edge, where the panel sits on the base
ax.add_patch(Polygon(edge_pts, closed=False, fc="none", ec=WALL, lw=6, zorder=5, joinstyle="miter"))

def mock(name, color, x=None, z=4, shape=None):
    s = shape or M.get(name) or P.get(name)
    bb = s.BoundBox; xc = (bb.XMin+bb.XMax)/2 if x is None else x
    p = section(s, xc)
    ax.add_patch(PathPatch(p, fc=color, ec=INK, lw=LW*1.6, zorder=z))
    e = p.get_extents(); return ((e.x0+e.x1)/2, (e.y0+e.y1)/2), e

parts = {}
parts["Battery"] = mock("Battery", "#E85A24")
parts["Tray"] = mock("Tray", "#9AA0A8", x=0.0)
parts["X1203"] = mock("X1203", "#5B3A99")
parts["Pi"] = mock("Raspberry_Pi_5", "#1F8A55")
parts["NVMe"] = mock("NVMe_Board", "#17181C")
parts["Speaker"] = mock("Speaker", "#7A7D85")
parts["Pico"] = mock("Pico", "#2E9E6A")
parts["Screen"] = mock("Screen", "#2380C4", z=3)
parts["HDMI"] = mock("HDMI_Plug", "#C9CCD3")
parts["JoyB"] = mock("Joystick_Bracket", "#9AA0A8", z=3)
parts["Joy"] = mock("Joystick", "#D62B20", z=3)
parts["Ball"] = mock("Ball_Top", "#D62B20", z=7)

def dot(f, z):
    ax.plot([f], [z], "o", ms=9, mfc=INK, mec="white", mew=1.8, zorder=20)
def label(text, sub, tf, tz, df, dz, ha="left", lx=None, lz=None):
    ax.text(tf, tz, text, ha=ha, va="bottom", fontsize=15, fontweight="bold", color=INK, family="DejaVu Sans", zorder=21)
    if sub: ax.text(tf, tz-2.2, sub, ha=ha, va="top", fontsize=11.5, color=INK, family="DejaVu Sans", zorder=21, linespacing=1.35)
    if lx is not None:
        ax.plot([lx, df], [lz, dz], color=INK, lw=1.4, zorder=19)
    dot(df, dz)

def ctr(k): return parts[k][0]
def ext(k): return parts[k][1]

# Left column labels
L = -142
e = ext("NVMe");    label("NVMe board", "Geekworm X1001, above the cooler", L, 128, e.x0+10, (e.y0+e.y1)/2, lx=-48, lz=126)
e = ext("Pi");      label("Raspberry Pi 5", "With Active Cooler", L, 100, e.x0+10, (e.y0+e.y1)/2, lx=-48, lz=98)
e = ext("X1203");   label("Power board", "Geekworm X1203", L, 72, e.x0+12, (e.y0+e.y1)/2, lx=-48, lz=70)
e = ext("Tray");    label("Tray", "Raised to 31 mm", L, 44, e.x0+30, (e.y0+e.y1)/2, lx=-48, lz=42)
e = ext("Battery"); label("Battery pack", "Geekworm X12-A1, four 18650 cells", L, 16, e.x0+10, (e.y0+e.y1)/2, lx=-48, lz=14)

# Warm air
ax.text(L, 156, "Warm air out\nthe back", ha="left", va="bottom", fontsize=15, fontweight="bold", color="#1C5A85", family="DejaVu Sans", zorder=21, linespacing=1.3)
ax.add_patch(FancyArrowPatch((45, 74), (-16, 100), connectionstyle="arc3,rad=0.35", arrowstyle="-|>,head_length=10,head_width=6",
                             color="#2380C4", lw=3, ls=(0, (4, 2.5)), zorder=22, mutation_scale=1.6))

# Screen
c = ctr("Screen"); label("Screen", "Waveshare 7inch HDMI LCD (H),\ntouch left unplugged", 186, 196, c[0]-14, c[1]+20, lx=184, lz=196)
# Joystick
e = ext("Ball"); label("Joystick and buttons", "About 1 in below the deck", 196, 120, (e.x0+e.x1)/2, (e.y0+e.y1)/2, lx=193, lz=123)
# Bottom labels
c = ctr("Speaker"); label("Speaker", "Sound exits the base", 62, -16, c[0], c[1]-10, ha="center", lx=62, lz=-8)
e = ext("HDMI");    label("HDMI plug", "Right-angle cable", 132, -16, (e.x0+e.x1)/2, (e.y0+e.y1)/2, ha="center", lx=132, lz=-8)
c = ctr("Pico");    label("Pico", "Reads the controls", 200, -16, c[0], c[1], ha="center", lx=200, lz=-8)

# Depth dimension
ax.plot([0, 208], [-52, -52], color=INK, lw=2.2, zorder=20)
ax.text(104, -55, "8.2 in deep", ha="center", va="top", fontsize=15, fontweight="bold", color=INK, family="DejaVu Sans")

# Title
ax.text(X1-8, Y1-14, "7-INCH FIT CHECK", ha="right", va="top", fontsize=40, fontweight="heavy", color=INK, family="DejaVu Sans")
ax.text(X1-8, Y1-36, "Side section, drawn to scale from the FreeCAD model.\nTray raised for the X12-A1 battery. Part thicknesses are estimates.",
        ha="right", va="top", fontsize=14, color=INK, family="DejaVu Sans", linespacing=1.4)

fig.savefig(out, dpi=DPI, facecolor=BG)
print("wrote", out)
