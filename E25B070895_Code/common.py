"""Shared helpers: palette, narration-synced timing, augmented-matrix builder, 3D planes."""
import json, os
import numpy as np
from manim import *

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "durations.json")))

# ---- palette (one colour per row / friend, used consistently through the whole video) ----
BG    = "#0E1420"
PANEL = "#18202E"
INK   = "#ECEFF4"
MUTE  = "#8A94A6"
C1    = "#4FC3F7"   # row 1 / Aman   (blue)
C2    = "#81C784"   # row 2 / Riya   (green)
C3    = "#F06292"   # row 3 / Karan  (pink)
GOLD  = "#FFD740"   # pivots, answers
RED   = "#E53935"
ROWC  = (C1, C2, C3)


def tx(s, size=34, color=INK, **k):
    return Text(s, font="DejaVu Sans", font_size=size, color=color, **k)


def mt(s, size=46, color=INK):
    return MathTex(s, font_size=size, color=color)


class Narr:
    """Mixin: frame-exact timing so the animation lines up with the voice-over audio."""

    def setup_n(self):
        self.fr = 0
        self.camera.background_color = BG

    def P(self, *a, t=1.0, **kw):
        n = max(1, round(t * FPS)); self.fr += n
        self.play(*a, run_time=n / FPS, **kw)

    def W(self, t):
        n = round(t * FPS)
        if n > 0:
            self.fr += n; self.wait(n / FPS)

    def fix(self, *ms):         # 3D scenes: keep 2D overlays fixed to the screen
        for m in ms:
            self.add_fixed_in_frame_mobjects(*m.get_family())

    def beat(self, key):
        self.key = key; self.t0 = self.fr

    def at(self, i):            # wait until sentence i of the current beat starts
        self._until(D[self.key]["starts"][i])

    def rel(self, sec):         # wait until `sec` seconds after the beat started
        self._until(sec)

    def _until(self, sec):
        target = self.t0 + round(sec * FPS)
        self.W(max(0, target - self.fr) / FPS)

    def end(self):
        target = self.t0 + round(D[self.key]["beat"] * FPS)
        if target < self.fr:
            print("OVERRUN", self.key, round((self.fr - target) / FPS, 2), "s")
        self.W(max(0, target - self.fr) / FPS)


def title_bar(s, size=34, color=INK):
    return tx(s, size, color).move_to(UP * 3.45)


def eqline(lhs, rhs, color, size=56):
    e = MathTex(lhs, "=", rhs, font_size=size)
    e.set_color(color)
    return e


def align_eq(lines, buff=0.45, center=ORIGIN):
    g = VGroup(*lines).arrange(DOWN, buff=buff)
    ref = lines[0][1].get_center()[0]
    for l in lines:
        l.shift(RIGHT * (ref - l[1].get_center()[0]))
    return g.move_to(center)


class AugM:
    """Augmented matrix [A | b] with row-coloured entries and a dashed divider."""

    def __init__(self, rows, size=54, hb=1.3, vb=0.9, colors=ROWC, labels=True):
        self.size, self.hb, self.vb = size, hb, vb
        self.n = len(rows)
        self.xs = [(-1.5 + j) * hb + (0.3 if j == 3 else 0.0) for j in range(4)]
        self.ys = [(self.n - 1) / 2 * vb - i * vb for i in range(self.n)]
        self.ents = [[mt(v, size, colors[i]).move_to([self.xs[j], self.ys[i], 0])
                      for j, v in enumerate(r)] for i, r in enumerate(rows)]
        top, bot = self.ys[0] + vb * 0.6, self.ys[-1] - vb * 0.6
        xl, xr = self.xs[0] - 0.7, self.xs[3] + 0.7
        t = 0.22
        lb = VMobject(color=INK, stroke_width=4).set_points_as_corners(
            [[xl + t, top, 0], [xl, top, 0], [xl, bot, 0], [xl + t, bot, 0]])
        rb = VMobject(color=INK, stroke_width=4).set_points_as_corners(
            [[xr - t, top, 0], [xr, top, 0], [xr, bot, 0], [xr - t, bot, 0]])
        bx = (self.xs[2] + self.xs[3]) / 2
        bar = DashedLine([bx, top - 0.05, 0], [bx, bot + 0.05, 0], color=MUTE, stroke_width=3)
        self.frame = VGroup(lb, rb, bar)
        self.labels = VGroup(*[mt(f"R_{i+1}", 40, colors[i]).move_to([xl - 0.55, self.ys[i], 0])
                               for i in range(self.n)]) if labels else VGroup()

    def G(self, with_labels=True):
        g = VGroup(*[e for r in self.ents for e in r], self.frame)
        if with_labels:
            g.add(self.labels)
        return g

    def shift(self, v):
        self.G().shift(v); return self

    def new_entry(self, i, j, val, color=None):
        old = self.ents[i][j]
        new = mt(val, self.size, color or old.get_color()).move_to(old.get_center())
        self.ents[i][j] = new
        return old, new

    def row(self, i):
        return VGroup(*self.ents[i])

    def box(self, i, j, color=GOLD, buff=0.14):
        return SurroundingRectangle(self.ents[i][j], color=color, buff=buff, stroke_width=4, corner_radius=0.08)


def plane(axes, n, p0=(10, 20, 30), R=15, color=C1, op=0.34):
    """Patch of the plane n.p = n.p0, centred on p0, drawn in axes coordinates."""
    n = np.array(n, float); z = np.array([0, 0, 1.0])
    e1 = np.cross(n, z)
    if np.linalg.norm(e1) < 1e-6:
        e1 = np.array([1.0, 0, 0])
    e1 = e1 / np.linalg.norm(e1)
    e2 = np.cross(n, e1); e2 = e2 / np.linalg.norm(e2)
    p0 = np.array(p0, float)
    return Surface(lambda u, v: axes.c2p(*(p0 + u * e1 + v * e2)), u_range=[-R, R], v_range=[-R, R],
                   resolution=(4, 4), fill_color=color, fill_opacity=op, stroke_color=color,
                   stroke_width=1.5, checkerboard_colors=False)


def metro_line(width=9.0, colors=ROWC, dots=4):
    n = len(colors); seg = width / n
    parts = VGroup(*[Line([-width / 2 + i * seg, 0, 0], [-width / 2 + (i + 1) * seg, 0, 0],
                          color=colors[i], stroke_width=10) for i in range(n)])
    ds = VGroup(*[Dot([-width / 2 + i * seg, 0, 0], radius=0.14, color=INK) for i in range(n + 1)])
    return VGroup(parts, ds)
