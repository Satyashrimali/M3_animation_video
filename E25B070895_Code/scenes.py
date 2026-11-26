"""The Metro Fare Mystery - Gaussian elimination on a 3x3 system.
Manim Community v0.22.  Render one scene:  manim -qh scenes.py S4   (see build.sh)."""
from common import *

ROWS0 = [["1", "1", "1", "60"], ["2", "3", "1", "110"], ["1", "2", "3", "140"]]
EQS = [("x+y+z", "60"), ("2x+3y+z", "110"), ("x+2y+3z", "140")]
NORMALS = [(1, 1, 1), (2, 3, 1), (1, 2, 3)]


def equations(size=56, buff=0.42, center=ORIGIN):
    return align_eq([eqline(l, r, ROWC[i], size) for i, (l, r) in enumerate(EQS)], buff, center)


def fare_board(prices=("?", "?", "?"), width=8.0, height=4.4):
    frame = RoundedRectangle(corner_radius=0.25, width=width, height=height, fill_color=PANEL,
                             fill_opacity=1, stroke_color=MUTE, stroke_width=3)
    head = tx("FARE DISPLAY", 30, GOLD, weight=BOLD).move_to([frame.get_left()[0] + 0.7, frame.get_top()[1] - 0.6, 0], aligned_edge=LEFT)
    names, pr = VGroup(), VGroup()
    for i, nm in enumerate(["Short trip", "Medium trip", "Long trip"]):
        y = frame.get_center()[1] + 0.25 - i * 0.95
        names.add(tx(nm, 36).move_to([frame.get_left()[0] + 0.7, y, 0], aligned_edge=LEFT))
        pr.add(tx("₹ " + prices[i], 40, GOLD, weight=BOLD).move_to([frame.get_right()[0] - 1.2, y, 0]))
    return VGroup(frame, head, names, pr)


def out_of_order():
    r = Rectangle(width=6.4, height=1.0, fill_color=RED, fill_opacity=0.95, stroke_color=INK, stroke_width=3)
    t = tx("OUT OF ORDER", 40, INK, weight=BOLD)
    return VGroup(r, t).rotate(-7 * DEGREES)


# =====================================================================  S0  opening frame
class S0(Narr, Scene):
    def construct(self):
        self.setup_n(); self.beat("s0a")
        title = tx("The Metro Fare Mystery", 70, INK, weight=BOLD)
        sub = tx("Solving a 3 × 3 system with Gaussian elimination", 36, C1)
        line = metro_line(9.0)
        meta = VGroup(tx("Satyashri Mali   ·   E25B070895", 36, INK),
                      tx("M3 · Linear Algebra and Calculus · Internal Assessment", 26, MUTE)).arrange(DOWN, buff=0.22)
        VGroup(title, sub, line, meta).arrange(DOWN, buff=0.5).move_to(ORIGIN)
        self.P(FadeIn(title, shift=UP * 0.3), t=1.0)
        self.P(Create(line[0]), FadeIn(line[1]), FadeIn(sub), t=1.2)
        self.P(FadeIn(meta), t=0.8)
        self.end()


# =====================================================================  S1  hook (2D)
class S1(Narr, Scene):
    def construct(self):
        self.setup_n()
        # ---- h1: broken fare display
        self.beat("h1")
        board = fare_board()
        board.move_to(UP * 0.5)
        track = metro_line(13.0, (C1, C2, C3, C1)); track.move_to(DOWN * 3.2)
        train = VGroup(*[RoundedRectangle(corner_radius=0.12, width=1.1, height=0.55, fill_color=C1,
                                          fill_opacity=1, stroke_color=INK, stroke_width=2) for _ in range(3)]
                       ).arrange(RIGHT, buff=0.08).move_to([-9, -2.75, 0])
        self.P(FadeIn(board), Create(track[0]), FadeIn(track[1]), t=1.4)
        self.add(train)
        self.P(train.animate(rate_func=linear).shift(RIGHT * 19), t=6.5)
        self.remove(train)
        self.at(1)
        banner = out_of_order().move_to(board.get_center() + DOWN * 0.1)
        self.P(FadeIn(banner, scale=1.3), t=0.5)
        self.P(Indicate(board[3], color=GOLD, scale_factor=1.15), t=1.2)
        self.end()
        # ---- h2: friends keep totals
        self.beat("h2")
        small = VGroup(board, banner)
        self.P(FadeOut(track), small.animate.scale(0.42).to_corner(UL, buff=0.35), t=1.2)
        hdr = VGroup(tx("Friend", 28, MUTE), tx("Short trips", 28, MUTE), tx("Medium trips", 28, MUTE),
                     tx("Long trips", 28, MUTE), tx("Total paid", 28, MUTE))
        cx = [-5.2, -2.2, 0.7, 3.3, 5.9]
        for h, x in zip(hdr, cx):
            h.move_to([x, 1.35, 0])
        rule = Line([-6.4, 0.95, 0], [7.0, 0.95, 0], color=MUTE, stroke_width=2)
        self.P(FadeIn(hdr), Create(rule), t=1.2)
        self.end()
        # ---- h3: the three receipts
        self.beat("h3")
        data = [("Aman", "1", "1", "1", "₹ 60"), ("Riya", "2", "3", "1", "₹ 110"),
                ("Karan", "1", "2", "3", "₹ 140")]
        rows = []
        for i, rowv in enumerate(data):
            y = 0.2 - i * 1.15
            cells = VGroup(*[tx(v, 40, ROWC[i], weight=BOLD if k in (0, 4) else NORMAL).move_to([cx[k], y, 0])
                             for k, v in enumerate(rowv)])
            rows.append(cells)
            self.at(i)
            self.P(FadeIn(cells, shift=RIGHT * 0.3), t=0.9)
        self.end()
        # ---- h4: the question, then the three equations
        self.beat("h4")
        self.at(0)
        table = VGroup(hdr, rule, *rows)
        eqs = equations(58, 0.4, UP * 0.15)
        defs = tx("x, y, z  =  fare (in ₹) of a short, medium and long trip", 30, INK).move_to(DOWN * 2.2)
        q = tx("Can we find x, y and z from these three totals?", 36, GOLD).move_to(UP * 2.55)
        self.P(FadeOut(table), FadeOut(small), t=0.8)
        self.P(FadeIn(eqs, shift=UP * 0.2), FadeIn(q), t=1.0)
        self.P(FadeIn(defs), t=0.8)
        self.at(1)
        self.P(Indicate(q, color=GOLD, scale_factor=1.08), t=1.0)
        self.end()


# =====================================================================  S1b planes in 3D
class S1b(Narr, ThreeDScene):
    def construct(self):
        self.setup_n()
        self.set_camera_orientation(phi=68 * DEGREES, theta=-58 * DEGREES, zoom=0.78)
        ax = ThreeDAxes(x_range=[0, 40, 10], y_range=[0, 40, 10], z_range=[0, 40, 10],
                        x_length=5.4, y_length=5.4, z_length=4.6,
                        axis_config={"color": MUTE, "stroke_width": 3, "include_tip": False})
        ax.shift(-ax.c2p(20, 20, 20) + RIGHT * 0.9)
        lab = [tx("x  (short)", 24, MUTE).move_to(ax.c2p(46, 0, 0)), tx("y  (medium)", 24, MUTE).move_to(ax.c2p(0, 48, 0)),
               tx("z  (long)", 24, MUTE).move_to(ax.c2p(0, 0, 46))]
        for l in lab:
            self.add_fixed_orientation_mobjects(l)
        eqs = equations(34, 0.26).to_corner(UL, buff=0.35)
        self.fix(eqs); self.remove(eqs)
        pl = [plane(ax, NORMALS[i], color=ROWC[i]) for i in range(3)]
        dot = Dot3D(ax.c2p(10, 20, 30), radius=0.13, color=GOLD)
        ask = tx("true fares: (x, y, z) = ?", 28, GOLD)
        ask.move_to(ax.c2p(10, 20, 30) + UP * 1.6 + RIGHT * 2.2)
        self.add_fixed_orientation_mobjects(ask); self.remove(ask)
        self.add(ax)
        self.begin_ambient_camera_rotation(rate=0.11)
        # p1
        self.beat("p1")
        self.P(FadeIn(eqs[0]), FadeIn(pl[0]), t=1.2)
        self.at(1)
        self.P(FadeIn(eqs[1]), FadeIn(pl[1]), t=1.2)
        self.P(FadeIn(eqs[2]), FadeIn(pl[2]), t=1.2)
        self.end()
        # p2
        self.beat("p2")
        self.P(FadeIn(dot, scale=2.0), FadeIn(ask), t=1.0)
        self.at(1)
        self.P(Indicate(dot, color=GOLD, scale_factor=2.0), t=1.2)
        self.end()


# =====================================================================  S2  concept
class S2(Narr, Scene):
    def construct(self):
        self.setup_n()
        # ---- c1: equations -> augmented matrix
        self.beat("c1")
        eqs = equations(52, 0.42, LEFT * 4.0 + UP * 0.55)
        defs = tx("x, y, z  =  fare (in ₹) of a short, medium, long trip", 28, INK).move_to(DOWN * 3.0)
        head = tx("Same information, only the numbers", 34).move_to(UP * 3.3)
        M = AugM(ROWS0, size=52, hb=1.2, vb=0.88).shift(RIGHT * 4.0 + UP * 0.55)
        arrow = Arrow(LEFT * 0.9, RIGHT * 0.1, color=INK, buff=0).shift(UP * 0.55)
        self.at(0)
        self.P(FadeIn(head), FadeIn(eqs, shift=RIGHT * 0.2), FadeIn(defs), t=1.2)
        self.at(1)
        self.P(GrowArrow(arrow), FadeIn(M.frame), FadeIn(M.labels), t=0.8)
        self.P(*[FadeIn(M.row(i), shift=LEFT * 0.2) for i in range(3)], t=1.2, lag_ratio=0.3)
        self.at(2)
        b1 = Brace(VGroup(*[M.ents[2][j] for j in range(3)]), DOWN, color=MUTE, buff=0.3)
        b2 = Brace(M.ents[2][3], DOWN, color=GOLD, buff=0.3)
        l1 = tx("A  (coefficients)", 26, INK).next_to(b1, DOWN, buff=0.1)
        l2 = tx("b  (totals)", 26, GOLD).next_to(b2, DOWN, buff=0.1)
        self.P(GrowFromCenter(b1), FadeIn(l1), t=0.9)
        self.P(GrowFromCenter(b2), FadeIn(l2), t=0.9)
        self.end()
        # ---- c2: three legal moves
        self.beat("c2")
        self.at(0)
        newhead = tx("Three legal moves: elementary row operations", 34).move_to(UP * 3.3)
        self.P(FadeOut(VGroup(eqs, defs, arrow, b1, b2, l1, l2)), ReplacementTransform(head, newhead),
               M.G().animate.shift(LEFT * 7.3), t=1.2)
        self.remove(eqs, defs)
        cards = VGroup()
        specs = [("1  Swap", r"R_i \leftrightarrow R_j", "exchange two rows"),
                 ("2  Scale", r"R_i \to c\,R_i \quad (c\neq 0)", "multiply by a non-zero number"),
                 ("3  Replace", r"R_i \to R_i + c\,R_j", "add a multiple of another row")]
        for k, (t1, f, note) in enumerate(specs):
            box = RoundedRectangle(corner_radius=0.18, width=6.4, height=1.5, fill_color=PANEL, fill_opacity=1,
                                   stroke_color=GOLD if k == 2 else MUTE, stroke_width=3)
            a = tx(t1, 30, GOLD, weight=BOLD).move_to(box.get_left() + RIGHT * 0.35 + UP * 0.38, aligned_edge=LEFT)
            b = mt(f, 38, INK).move_to(box.get_center() + RIGHT * 1.35 + UP * 0.38)
            c = tx(note, 24, MUTE).move_to(box.get_left() + RIGHT * 0.35 + DOWN * 0.38, aligned_edge=LEFT)
            cards.add(VGroup(box, a, b, c))
        cards.arrange(DOWN, buff=0.28).move_to(RIGHT * 3.7 + DOWN * 0.2)
        for k in range(3):
            self.at(k + 1)
            self.P(FadeIn(cards[k], shift=LEFT * 0.4), t=0.9)
        self.end()
        # ---- c3: pivot and echelon form
        self.beat("c3")
        self.at(0)
        tmpl = [[r"\blacksquare", r"*", r"*", r"*"], ["0", r"\blacksquare", r"*", r"*"], ["0", "0", r"\blacksquare", r"*"]]
        T = AugM(tmpl, size=52, hb=1.2, vb=0.88, colors=(INK, INK, INK), labels=False).shift(RIGHT * 3.4 + UP * 0.6)
        newhead2 = tx("Pivot and echelon form", 34).move_to(UP * 3.3)
        self.P(FadeOut(cards), ReplacementTransform(newhead, newhead2), t=0.8)
        self.P(FadeIn(T.G(False)), t=0.9)
        boxes = VGroup(T.box(0, 0), T.box(1, 1), T.box(2, 2))
        plab = tx("pivot = first non-zero entry of a row", 28, GOLD).move_to(RIGHT * 3.4 + DOWN * 1.6)
        self.P(Create(boxes), FadeIn(plab), t=1.0)
        self.at(1)
        hb, vb, xs, ys = T.hb, T.vb, T.xs, T.ys
        yb = [(ys[0] + ys[1]) / 2, (ys[1] + ys[2]) / 2, ys[2] - vb / 2]
        pts = [[xs[0] - hb / 2, yb[0], 0], [xs[0] + hb / 2, yb[0], 0], [xs[0] + hb / 2, yb[1], 0],
               [xs[1] + hb / 2, yb[1], 0], [xs[1] + hb / 2, yb[2], 0], [xs[2] + hb / 2, yb[2], 0]]
        stair = VMobject(color=GOLD, stroke_width=5).set_points_as_corners(pts).shift(RIGHT * 3.4 + UP * 0.6)
        zl = tx("zeros below every pivot", 28, INK).move_to(RIGHT * 3.4 + DOWN * 2.2)
        self.P(Create(stair), FadeIn(zl), t=1.4)
        self.at(2)
        goal = tx("Goal: reach this shape, then solve from the bottom up", 28, GOLD).move_to(DOWN * 3.3)
        self.P(FadeIn(goal), t=1.0)
        self.end()


# =====================================================================  S3  why row operations are safe (2D)
class S3(Narr, Scene):
    def construct(self):
        self.setup_n()
        ax = Axes(x_range=[-0.5, 4.5, 1], y_range=[-0.5, 4.5, 1], x_length=5.6, y_length=5.6,
                  axis_config={"color": MUTE, "stroke_width": 3, "include_tip": True, "include_numbers": True,
                               "font_size": 26}).move_to(LEFT * 3.7 + DOWN * 0.2)
        xl = mt("x", 34, MUTE).next_to(ax.x_axis.get_end(), DOWN, buff=0.15)
        yl = mt("y", 34, MUTE).next_to(ax.y_axis.get_end(), LEFT, buff=0.15)
        L1 = Line(ax.c2p(-0.5, 3.5), ax.c2p(3.5, -0.5), color=C1, stroke_width=6)
        L2 = Line(ax.c2p(0, 4), ax.c2p(2.2, -0.4), color=C2, stroke_width=6)
        L2n = Line(ax.c2p(-0.5, 2), ax.c2p(4.5, 2), color=C2, stroke_width=6)
        pt = Dot(ax.c2p(1, 2), radius=0.12, color=GOLD)
        ptl = mt(r"(1,\,2)", 36, GOLD).next_to(pt, UR, buff=0.12)
        e1 = mt(r"x+y=3", 52, C1).move_to(RIGHT * 3.7 + UP * 2.2)
        e2 = mt(r"2x+y=4", 52, C2).move_to(RIGHT * 3.7 + UP * 1.2)
        # ---- v1
        self.beat("v1")
        head = tx("Why is a row operation safe?", 36).move_to(UP * 3.4)
        self.at(0); self.P(FadeIn(head), t=1.0)
        self.at(1); self.P(FadeIn(ax), FadeIn(xl), FadeIn(yl), t=1.2)
        self.at(2)
        self.P(Create(L1), FadeIn(e1), t=1.0)
        self.P(Create(L2), FadeIn(e2), t=1.0)
        self.P(FadeIn(pt, scale=2), FadeIn(ptl), t=0.8)
        self.end()
        # ---- v2
        self.beat("v2")
        self.at(0)
        op = mt(r"R_2 \to R_2 - 2R_1", 48, C2).move_to(RIGHT * 3.7 + UP * -0.1)
        calc = mt(r"(2x+y)-2(x+y)=4-2\cdot 3", 38, INK).move_to(RIGHT * 3.7 + DOWN * 0.95)
        calc2 = mt(r"-y=-2", 44, INK).move_to(RIGHT * 3.7 + DOWN * 1.8)
        self.P(FadeIn(op), t=0.8)
        self.P(Write(calc), t=1.6)
        self.at(1)
        e2n = mt(r"y=2", 56, C2).move_to(e2.get_center())
        ghost = L2.copy().set_stroke(MUTE, 3, 0.7)
        self.add(ghost)
        self.P(FadeIn(calc2, shift=UP * 0.1), ReplacementTransform(L2, L2n), ReplacementTransform(e2, e2n), t=1.6)
        self.at(2)
        chk = tx("✓ still passes through (1, 2)", 32, GOLD).move_to(RIGHT * 3.7 + DOWN * 2.9)
        self.P(Indicate(pt, color=GOLD, scale_factor=2.2), FadeIn(chk), t=1.4)
        self.end()
        # ---- v3
        self.beat("v3")
        self.at(0)
        self.P(FadeOut(VGroup(op, calc, calc2, chk, e1, e2n, ghost)), t=0.8)
        r1 = VGroup(tx("A point that solves both equations", 26, INK),
                    tx("also solves any combination of them", 26, INK)).arrange(DOWN, buff=0.15)
        r2 = VGroup(tx("And every step can be undone:", 26, INK), mt(r"R_2 \to R_2 + 2R_1", 44, C2)
                    ).arrange(DOWN, buff=0.2)
        r1.move_to(RIGHT * 3.7 + UP * 1.6)
        r2.move_to(RIGHT * 3.7 + UP * 0.0)
        self.at(1); self.P(FadeIn(r1, shift=LEFT * 0.3), t=1.0)
        self.at(2); self.P(FadeIn(r2, shift=LEFT * 0.3), t=1.0)
        res = VGroup(tx("Row operations never change", 28, GOLD, weight=BOLD),
                     tx("the solution set.", 28, GOLD, weight=BOLD)).arrange(DOWN, buff=0.15)
        box = SurroundingRectangle(res, color=GOLD, buff=0.3, corner_radius=0.15, stroke_width=4)
        VGroup(res, box).move_to(RIGHT * 3.7 + DOWN * 1.9)
        self.W(1.6)
        self.P(Create(box), FadeIn(res), t=1.0)
        self.end()


# =====================================================================  S3b same idea in 3D
class S3b(Narr, ThreeDScene):
    def construct(self):
        self.setup_n()
        self.set_camera_orientation(phi=68 * DEGREES, theta=-58 * DEGREES, zoom=0.78)
        ax = ThreeDAxes(x_range=[0, 40, 10], y_range=[0, 40, 10], z_range=[0, 40, 10],
                        x_length=5.4, y_length=5.4, z_length=4.6,
                        axis_config={"color": MUTE, "stroke_width": 3, "include_tip": False})
        ax.shift(-ax.c2p(20, 20, 20) + RIGHT * 0.9)
        pl = [plane(ax, NORMALS[i], color=ROWC[i]) for i in range(3)]
        newp = plane(ax, (0, 1, -1), color=C2, op=0.5)
        dot = Dot3D(ax.c2p(10, 20, 30), radius=0.13, color=GOLD)
        op = mt(r"R_2 \to R_2 - 2R_1:\quad y - z = -10", 40, C2).to_corner(UL, buff=0.5)
        note = tx("new plane still passes through the same point", 30, GOLD).to_edge(DOWN, buff=0.5)
        self.fix(op, note); self.remove(op, note)
        self.add(ax, *pl, dot)
        self.begin_ambient_camera_rotation(rate=0.11)
        self.beat("v4")
        self.at(0); self.W(0.5)
        self.at(1)
        self.P(FadeIn(op), t=0.8)
        self.P(Transform(pl[1], newp), t=2.2)
        self.P(FadeIn(note), Indicate(dot, color=GOLD, scale_factor=2.0), t=1.2)
        self.end()


# =====================================================================  S4  worked example
class S4(Narr, Scene):
    def construct(self):
        self.setup_n()
        M = AugM(ROWS0, size=54, hb=1.3, vb=0.9).shift(LEFT * 3.2 + UP * 0.7)
        RP = RIGHT * 3.9                      # centre-x of the right-hand working panel
        title = [None]

        def set_title(s, color=INK):
            new = title_bar(s, 34, color)
            if title[0] is None:
                self.P(FadeIn(new), t=0.7)
            else:
                self.P(ReplacementTransform(title[0], new), t=0.7)
            title[0] = new

        def op_label(latex, color):
            return mt(latex, 54, color).move_to(LEFT * 3.2 + DOWN * 1.75)

        def line(latex, y, color=INK, size=46):
            return mt(latex, size, color).move_to([RP[0], y, 0])

        def flash_row(i, color):
            r = SurroundingRectangle(M.row(i), color=color, buff=0.16, stroke_width=4, corner_radius=0.1)
            self.P(Create(r), t=0.5); self.P(FadeOut(r), t=0.5)

        # ---- w1  start and first pivot
        self.beat("w1")
        self.at(0); set_title("Worked example: the three receipts")
        self.at(1)
        self.P(FadeIn(M.frame), FadeIn(M.labels), t=0.6)
        self.P(*[FadeIn(M.row(i), shift=LEFT * 0.2) for i in range(3)], t=1.2, lag_ratio=0.3)
        self.at(2)
        pb = M.box(0, 0)
        tgt = VGroup(M.box(1, 0, MUTE), M.box(2, 0, MUTE))
        plab = tx("pivot", 30, GOLD).next_to(pb, UP, buff=0.55)
        parr = Arrow(plab.get_bottom(), pb.get_top(), color=GOLD, buff=0.05, stroke_width=4)
        self.P(Create(pb), FadeIn(plab), GrowArrow(parr), t=0.9)
        tl = tx("make these 0", 28, MUTE).move_to(LEFT * 3.2 + DOWN * 1.75)
        self.P(Create(tgt), FadeIn(tl), t=0.9)
        self.end()

        # ---- w2  R2 -> R2 - 2 R1
        self.beat("w2")
        self.at(0)
        self.P(FadeOut(VGroup(plab, parr, tgt, tl)), t=0.5)
        set_title("Step 1: clear column 1 in row 2")
        op = op_label(r"R_2 \to R_2 - 2R_1", C2)
        self.P(FadeIn(op), t=0.7)
        self.at(1)
        hd = tx("entry by entry", 28, MUTE).move_to([RP[0], 2.45, 0])
        self.P(FadeIn(hd), t=0.5)
        panel = VGroup(hd)
        calcs = [(r"2-2\cdot 1=0", 1, 0, "0"), (r"3-2\cdot 1=1", 1, 1, "1"),
                 (r"1-2\cdot 1=-1", 1, 2, "-1"), (r"110-2\cdot 60=-10", 1, 3, "-10")]
        for k, (lx, i, j, v) in enumerate(calcs):
            self.at(k + 2)
            ln = line(lx, 1.55 - k * 0.95); panel.add(ln)
            old, new = M.new_entry(i, j, v)
            self.P(FadeIn(ln, shift=LEFT * 0.2), ReplacementTransform(old, new), t=0.9)
        self.at(6)
        flash_row(1, C2)
        self.end()

        # ---- w3  R3 -> R3 - R1
        self.beat("w3")
        self.at(0)
        self.P(FadeOut(panel), FadeOut(op), t=0.6)
        set_title("Step 2: clear column 1 in row 3")
        b = M.box(2, 0, GOLD)
        self.P(Create(b), t=0.6)
        self.at(1)
        op = op_label(r"R_3 \to R_3 - R_1", C3)
        self.P(FadeIn(op), FadeOut(b), t=0.7)
        panel = VGroup()
        calcs = [(r"1-1=0", 2, 0, "0"), (r"2-1=1", 2, 1, "1"), (r"3-1=2", 2, 2, "2"), (r"140-60=80", 2, 3, "80")]
        for k, (lx, i, j, v) in enumerate(calcs):
            self.at(k + 2)
            ln = line(lx, 1.55 - k * 0.95); panel.add(ln)
            old, new = M.new_entry(i, j, v)
            self.P(FadeIn(ln, shift=LEFT * 0.2), ReplacementTransform(old, new), t=0.9)
        self.at(6)
        flash_row(2, C3)
        self.end()

        # ---- w4  R3 -> R3 - R2
        self.beat("w4")
        self.at(0)
        self.P(FadeOut(panel), FadeOut(op), t=0.6)
        zs = VGroup(M.box(1, 0, GOLD, 0.12), M.box(2, 0, GOLD, 0.12))
        self.P(Create(zs), t=0.6)
        self.at(1)
        self.P(FadeOut(zs), t=0.4)
        set_title("Step 3: clear column 2 in row 3")
        pb = M.box(1, 1); tb = M.box(2, 1, MUTE)
        plab = tx("pivot", 30, GOLD).next_to(pb, RIGHT, buff=0.4).shift(UP * 0.0)
        self.P(Create(pb), Create(tb), t=0.8)
        self.at(2)
        op = op_label(r"R_3 \to R_3 - R_2", C3)
        self.P(FadeIn(op), t=0.7)
        panel = VGroup()
        calcs = [(r"1-1=0", 2, 1, "0"), (r"2-(-1)=3", 2, 2, "3"), (r"80-(-10)=90", 2, 3, "90")]
        for k, (lx, i, j, v) in enumerate(calcs):
            self.at(k + 3)
            ln = line(lx, 1.55 - k * 0.95); panel.add(ln)
            old, new = M.new_entry(i, j, v)
            self.P(FadeIn(ln, shift=LEFT * 0.2), ReplacementTransform(old, new), t=0.9)
        self.at(6)
        self.P(FadeOut(pb), FadeOut(tb), t=0.4)
        flash_row(2, C3)
        self.end()

        # ---- w5  echelon form
        self.beat("w5")
        self.at(0)
        self.P(FadeOut(panel), FadeOut(op), t=0.6)
        set_title("Echelon form reached", GOLD)
        pbs = VGroup(M.box(0, 0), M.box(1, 1), M.box(2, 2))
        self.P(Create(pbs), t=0.8)
        self.at(1)
        hb, vb, xs, ys = M.hb, M.vb, M.xs, M.ys
        yb = [(ys[0] + ys[1]) / 2, (ys[1] + ys[2]) / 2, ys[2] - vb / 2]
        off = M.ents[0][0].get_center() - np.array([xs[0], ys[0], 0])
        pts = [[xs[0] - hb / 2, yb[0], 0], [xs[0] + hb / 2, yb[0], 0], [xs[0] + hb / 2, yb[1], 0],
               [xs[1] + hb / 2, yb[1], 0], [xs[1] + hb / 2, yb[2], 0], [xs[2] + hb / 2, yb[2], 0]]
        stair = VMobject(color=GOLD, stroke_width=5).set_points_as_corners(pts).shift(off)
        zero_ents = VGroup(M.ents[1][0], M.ents[2][0], M.ents[2][1])
        self.P(Create(stair), Indicate(zero_ents, color=GOLD, scale_factor=1.3), t=1.4)
        self.at(2)
        same = VGroup(tx("Same solution as the original system,", 30, INK),
                      tx("but much easier to read.", 30, INK)).arrange(DOWN, buff=0.18).move_to([RP[0], 1.2, 0])
        self.P(FadeIn(same, shift=LEFT * 0.3), t=1.0)
        self.end()

        # ---- w6  back-substitution, z
        self.beat("w6")
        self.at(0)
        self.P(FadeOut(same), FadeOut(stair), FadeOut(pbs), t=0.6)
        set_title("Back-substitution: from the bottom up")
        eq = [mt(r"x+y+z=60", 46, C1), mt(r"y-z=-10", 46, C2), mt(r"3z=90", 46, C3)]
        for k, e in enumerate(eq):
            e.move_to([RP[0], 2.0 - k * 0.8, 0])
        hdr = tx("read each row as an equation", 28, MUTE).move_to([RP[0], 2.65, 0])
        self.P(FadeIn(hdr), *[FadeIn(e, shift=LEFT * 0.2) for e in eq], t=1.4, lag_ratio=0.25)
        self.at(2)
        hl = SurroundingRectangle(eq[2], color=GOLD, buff=0.14, stroke_width=4, corner_radius=0.08)
        sol_z = mt(r"3z=90 \;\Rightarrow\; z=30", 44, INK).move_to([RP[0], -0.65, 0])
        self.P(Create(hl), t=0.5)
        self.P(FadeIn(sol_z, shift=DOWN * 0.2), t=0.8)
        ans_z = mt(r"z=30", 54, GOLD).move_to(LEFT * 1.1 + DOWN * 2.3)
        ans_y = mt(r"y=20", 54, GOLD).move_to(LEFT * 3.2 + DOWN * 2.3)
        ans_x = mt(r"x=10", 54, GOLD).move_to(LEFT * 5.3 + DOWN * 2.3)
        self.P(TransformFromCopy(sol_z, ans_z), t=0.8)
        self.end()

        # ---- w7  y
        self.beat("w7")
        self.at(0)
        hl2 = SurroundingRectangle(eq[1], color=GOLD, buff=0.14, stroke_width=4, corner_radius=0.08)
        self.P(ReplacementTransform(hl, hl2), t=0.6)
        self.at(1)
        sol_y = mt(r"y-30=-10 \;\Rightarrow\; y=20", 44, INK).move_to([RP[0], -1.6, 0])
        self.P(FadeIn(sol_y, shift=DOWN * 0.2), t=0.9)
        self.P(TransformFromCopy(sol_y, ans_y), t=0.8)
        self.end()

        # ---- w8  x
        self.beat("w8")
        self.at(0)
        hl3 = SurroundingRectangle(eq[0], color=GOLD, buff=0.14, stroke_width=4, corner_radius=0.08)
        self.P(ReplacementTransform(hl2, hl3), t=0.6)
        self.at(1)
        sol_x = mt(r"x+20+30=60 \;\Rightarrow\; x=10", 44, INK).move_to([RP[0], -2.55, 0])
        self.P(FadeIn(sol_x, shift=DOWN * 0.2), t=0.9)
        self.P(TransformFromCopy(sol_x, ans_x), t=0.8)
        fin = SurroundingRectangle(VGroup(ans_x, ans_y, ans_z), color=GOLD, buff=0.25, stroke_width=5, corner_radius=0.15)
        self.P(Create(fin), t=0.8)
        self.end()


# =====================================================================  S5  interpretation
class S5(Narr, Scene):
    def construct(self):
        self.setup_n()
        # ---- i1  fare board is back
        self.beat("i1")
        head = title_bar("Interpretation: what the answer means", 34)
        board = fare_board(("?", "?", "?"), 7.0, 4.2).move_to(LEFT * 3.2 + UP * 0.2)
        status = tx("ONLINE", 23, INK, weight=BOLD)
        pill = RoundedRectangle(corner_radius=0.2, width=1.7, height=0.5, fill_color="#2E7D32", fill_opacity=1,
                               stroke_width=0).move_to([board[0].get_right()[0] - 1.1, board[0].get_top()[1] - 0.6, 0])
        status.move_to(pill)
        self.P(FadeIn(head), FadeIn(board), t=1.0)
        self.at(1)
        vals = ("10", "20", "30")
        new_prices = VGroup(*[tx("₹ " + v, 40, GOLD, weight=BOLD).move_to(board[3][i].get_center())
                              for i, v in enumerate(vals)])
        self.P(*[ReplacementTransform(board[3][i], new_prices[i]) for i in range(3)], FadeIn(pill), FadeIn(status),
               t=1.4, lag_ratio=0.2)
        self.end()
        # ---- i2  check every receipt
        self.beat("i2")
        self.at(0)
        sub = tx("check against every receipt", 28, MUTE).move_to(RIGHT * 3.9 + UP * 2.5)
        self.P(FadeIn(sub), t=0.7)
        checks = [(r"10+20+30=60", C1), (r"2(10)+3(20)+30=110", C2), (r"10+2(20)+3(30)=140", C3)]
        who = ["Aman", "Riya", "Karan"]
        grp = VGroup()
        for k, (lx, col) in enumerate(checks):
            self.at(1 + 2 * k)
            nm = tx(who[k], 30, col, weight=BOLD).move_to([3.9, 1.75 - k * 1.5, 0])
            self.P(FadeIn(nm), t=0.5)
            self.at(2 + 2 * k)
            e = mt(lx, 40, col).move_to([3.9, 1.15 - k * 1.5, 0])
            ck = tx("✓", 40, "#66BB6A", weight=BOLD).next_to(e, RIGHT, buff=0.25)
            if e.get_right()[0] + 0.7 > 7.0:
                e.shift(LEFT * 0.35); ck.next_to(e, RIGHT, buff=0.25)
            self.P(FadeIn(e, shift=LEFT * 0.2), t=0.8)
            self.P(FadeIn(ck, scale=1.6), t=0.4)
            grp.add(nm, e, ck)
        self.at(7)
        allm = tx("All three match.", 32, GOLD, weight=BOLD).move_to(DOWN * 3.2)
        self.P(FadeIn(allm), t=0.8)
        self.end()


# =====================================================================  S5b the planes meet
class S5b(Narr, ThreeDScene):
    def construct(self):
        self.setup_n()
        self.set_camera_orientation(phi=68 * DEGREES, theta=-58 * DEGREES, zoom=0.78)
        ax = ThreeDAxes(x_range=[0, 40, 10], y_range=[0, 40, 10], z_range=[0, 40, 10],
                        x_length=5.4, y_length=5.4, z_length=4.6,
                        axis_config={"color": MUTE, "stroke_width": 3, "include_tip": False})
        ax.shift(-ax.c2p(20, 20, 20) + RIGHT * 0.9)
        pl = [plane(ax, NORMALS[i], color=ROWC[i]) for i in range(3)]
        dot = Dot3D(ax.c2p(10, 20, 30), radius=0.14, color=GOLD)
        lab = tx("(10, 20, 30)", 34, GOLD).move_to(ax.c2p(10, 20, 30) + UP * 1.0 + RIGHT * 1.4)
        txt = tx("short ₹10   medium ₹20   long ₹30", 32, INK).to_edge(DOWN, buff=0.5)
        eqs = equations(34, 0.26).to_corner(UL, buff=0.35)
        self.add_fixed_orientation_mobjects(lab)
        self.fix(txt, eqs)
        self.remove(lab, txt)
        self.add(ax, *pl, dot, eqs)
        self.begin_ambient_camera_rotation(rate=0.12)
        self.beat("i3")
        self.at(0); self.W(0.3)
        self.at(1)
        self.P(FadeIn(lab, scale=1.3), Indicate(dot, color=GOLD, scale_factor=2.0), t=1.0)
        self.P(FadeIn(txt), t=0.8)
        self.end()


# =====================================================================  S5c pivots <-> solutions
class S5c(Narr, Scene):
    def construct(self):
        self.setup_n()
        rows = [["1", "1", "1", "60"], ["0", "1", "-1", "-10"], ["0", "0", "3", "90"]]
        M = AugM(rows, size=54, hb=1.3, vb=0.9).shift(LEFT * 3.3 + UP * 0.3)
        head = title_bar("Pivots tell us how many solutions there are", 34)
        self.beat("i4")
        cols = VGroup(*[mt(n, 44, INK).move_to([M.xs[j] - 3.3, M.ys[0] + 1.05, 0]) for j, n in enumerate(["x", "y", "z"])])
        self.P(FadeIn(head), FadeIn(M.G()), FadeIn(cols), t=1.0)
        self.at(0)
        pbs = VGroup(M.box(0, 0), M.box(1, 1), M.box(2, 2))
        self.P(Create(pbs), t=1.0)
        self.at(1)
        uniq = VGroup(tx("pivot in every variable column", 30, GOLD),
                      tx("⇒  exactly one solution", 36, GOLD, weight=BOLD)).arrange(DOWN, buff=0.2).move_to(LEFT * 3.3 + DOWN * 2.1)
        self.P(FadeIn(uniq, shift=UP * 0.2), t=1.0)
        self.at(2)
        def card(mat, l1, l2, col, y):
            bx = RoundedRectangle(corner_radius=0.18, width=6.2, height=2.3, fill_color=PANEL, fill_opacity=1,
                                  stroke_color=MUTE, stroke_width=3)
            m = mt(mat, 40, INK).move_to(bx.get_center() + UP * 0.65)
            a = tx(l1, 24, col).move_to(bx.get_center() + DOWN * 0.18)
            b = tx(l2, 26, col, weight=BOLD).move_to(bx.get_center() + DOWN * 0.65)
            return VGroup(bx, m, a, b).move_to([3.9, y, 0])
        c1 = card(r"\left[\,0\;\;0\;\;0\;\middle|\;0\,\right]", "a row of zeros", "⇒  infinitely many solutions", C1, 1.3)
        self.P(FadeIn(c1, shift=LEFT * 0.3), t=1.0)
        self.at(3)
        c2 = card(r"\left[\,0\;\;0\;\;0\;\middle|\;c\,\right],\; c\neq 0", "zeros = a non-zero number", "⇒  no solution", C3, -1.5)
        self.P(FadeIn(c2, shift=LEFT * 0.3), t=1.0)
        self.end()


# =====================================================================  S6  summary + credits (closing frame)
class S6(Narr, Scene):
    def construct(self):
        self.setup_n()
        self.beat("t1")
        head = tx("Summary", 44, INK, weight=BOLD).move_to(UP * 3.25)
        self.at(0); self.P(FadeIn(head), t=0.8)
        takes = [("1", "A linear system is a compact", "augmented matrix  [ A | b ]"),
                 ("2", "Row operations (swap, scale, replace)", "never change the solution set"),
                 ("3", "Clear below each pivot to reach echelon form,", "then back-substitute from the bottom up")]
        cards = VGroup()
        for n, a, b in takes:
            box = RoundedRectangle(corner_radius=0.2, width=11.4, height=1.45, fill_color=PANEL, fill_opacity=1,
                                   stroke_color=GOLD, stroke_width=3)
            num = tx(n, 44, GOLD, weight=BOLD).move_to(box.get_left() + RIGHT * 0.7)
            l1 = tx(a, 29, INK); l2 = tx(b, 29, GOLD)
            VGroup(l1, l2).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(box.get_center() + RIGHT * 0.6)
            cards.add(VGroup(box, num, l1, l2))
        cards.arrange(DOWN, buff=0.35).move_to(DOWN * 0.15)
        for k, idx in enumerate([2, 4, 6]):
            self.at(idx)
            self.P(FadeIn(cards[k], shift=UP * 0.3), t=0.9)
        self.end()
        # ---- credits (closing frame)
        self.beat("t2")
        self.at(0)
        left = cards.copy()
        self.P(FadeOut(cards), t=0.6)
        mini = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.15, width=4.1, height=1.15, fill_color=PANEL,
                                                 fill_opacity=1, stroke_color=GOLD, stroke_width=2),
                               VGroup(tx(a, 21, INK), tx(b, 21, GOLD)).arrange(DOWN, buff=0.08))
                        for a, b in [("1  Augmented matrix", "[ A | b ]"), ("2  Row operations keep", "the solution set"),
                                      ("3  Echelon form, then", "back-substitution")]])
        for m in mini:
            m[1].move_to(m[0])
        sumbox = mini.arrange(RIGHT, buff=0.3).move_to(UP * 2.2)

        def col(lines, x, ytop):
            g = VGroup(*[tx(t, 24 if h else 20, GOLD if h else INK, weight=BOLD if h else NORMAL)
                         for t, h in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
            return g.move_to([x, ytop, 0], aligned_edge=LEFT + UP)
        left_c = col([("References", 1), ("G. Strang, Introduction to Linear Algebra", 0),
                      ("D. C. Lay, Linear Algebra and Its Applications", 0),
                      ("Manim Community Edition v0.22", 0), ("docs.manim.community", 0)], -6.5, 0.95)
        right_c = col([("Music", 1), ("Original ambient track generated in", 0), ("Python / NumPy (AI-assisted code)", 0),
                       ("AI disclosure", 1), ("Script, Manim code and maths checks:", 0), ("Claude (Anthropic)", 0),
                       ("Voice-over: Satyashri Mali (own recording)", 0), ("Fares are illustrative, not official", 0)], 0.4, 0.95)
        cred = VGroup(left_c, right_c)
        who = tx("Satyashri Mali  ·  E25B070895  ·  M3 Animation Video Project", 28, INK).move_to(DOWN * 3.5)
        ttl = tx("The Metro Fare Mystery", 44, INK, weight=BOLD).move_to(UP * 3.25)
        self.P(ReplacementTransform(head, ttl), FadeIn(sumbox), t=1.0)
        self.P(FadeIn(cred, shift=UP * 0.2), FadeIn(who), t=1.2)
        self.end()
        self.W(7.0)       # hold the closing frame so it can be read
