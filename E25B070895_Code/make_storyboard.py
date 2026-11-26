"""Builds the 6-scene storyboard PDF required by the brief (reportlab)."""
import sys, json
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from narration import SCRIPT
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
out = sys.argv[1]
D = json.load(open("durations.json"))
T = lambda keys: sum(D[k]["beat"] for sc in keys for k, _ in SCRIPT[sc])
NAVY, TEAL = colors.HexColor("#10294A"), colors.HexColor("#0E7C86")
H1 = ParagraphStyle("h1", fontName="DVB", fontSize=20, leading=26, textColor=NAVY, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="DVB", fontSize=12.5, textColor=TEAL, spaceBefore=8, spaceAfter=4)
B = ParagraphStyle("b", fontName="DV", fontSize=9, leading=12)
S = ParagraphStyle("s", fontName="DV", fontSize=7.6, leading=9.6)
SH = ParagraphStyle("sh", fontName="DVB", fontSize=8, leading=10, textColor=colors.white)
def tm(sec): return "%d:%02d" % (sec // 60, round(sec % 60))
def P(t, st=S): return Paragraph(t, st)

rows = [["Scene", "Time", "Purpose", "Visual plan", "Narration / math plan"]]
plan = [
 ("0  Opening frame", ["s0"], "Title, concept, student name and ID.",
  "Title card with a three-colour metro line; name and ID shown.",
  "One-line spoken title. No maths."),
 ("1  Hook / Context", ["s1", "s1b"], "Spark curiosity: a broken fare display and three weekly smart-card totals.",
  "Fare board marked OUT OF ORDER; train animation; table of Aman / Riya / Karan trips and totals; the three equations; then three coloured planes in 3D fare space with an unknown gold point.",
  "Define x, y, z = fares of short, medium, long trip. Receipts become x+y+z=60, 2x+3y+z=110, x+2y+3z=140. Each equation is a plane; the fares are the single common point."),
 ("2  Concept introduction", ["s2"], "Define the augmented matrix, the three row operations, pivot and echelon form.",
  "Equations morph into [A | b] with braces for A and b; three cards (swap, scale, replace); template echelon matrix with pivot boxes and a gold staircase.",
  "Notation: R_i = row i; Ri ↔ Rj; Ri → cRi (c ≠ 0); Ri → Ri + cRj. Pivot = first non-zero entry of a row. Goal: zeros below every pivot, then back-substitute."),
 ("3  Visual intuition", ["s3", "s3b"], "Show WHY row operations keep the solution (geometry before algebra).",
  "2D: lines x+y=3 and 2x+y=4 meet at (1,2); R2 → R2 − 2R1 gives y=2, a different line through the same point. 3D: one plane tilts into y−z=−10 but still contains (10,20,30).",
  "(2x+y) − 2(x+y) = 4 − 6 gives −y = −2. A point solving both equations solves any combination; the step is reversible (add 2R1 back), so no solution is gained or lost."),
 ("4  Worked example", ["s4"], "Solve the 3 × 3 system step by step with every intermediate calculation shown.",
  "Row-coloured matrix; pivot boxes; entry-by-entry arithmetic panel synced to the voice; staircase; back-substitution with answers collected in a gold box.",
  "R2 → R2 − 2R1: (0, 1, −1 | −10).  R3 → R3 − R1: (0, 1, 2 | 80).  R3 → R3 − R2: (0, 0, 3 | 90).  Then z = 30, y − 30 = −10 so y = 20, x + 20 + 30 = 60 so x = 10."),
 ("5  Interpretation", ["s5", "s5b", "s5c"], "Connect the numbers back to the story and the geometry.",
  "Fare board switches ONLINE showing ₹10 / ₹20 / ₹30; receipts checked with ticks; three planes meeting at (10, 20, 30); pivot-count cards (unique / infinite / none).",
  "Check: 10+20+30 = 60; 2(10)+3(20)+30 = 110; 10+2(20)+3(30) = 140. A pivot in every variable column means exactly one solution; a zero row 0 0 0 | 0 means infinitely many; 0 0 0 | c (c ≠ 0) means none."),
 ("6  Summary & credits", ["s6"], "Three takeaways, references, music credit, AI disclosure (closing frame).",
  "Three takeaway cards, then a closing frame with references, music credit, AI disclosure, name and ID.",
  "1) Linear system → augmented matrix [A | b].  2) Row operations never change the solution set.  3) Eliminate below pivots, then back-substitute."),
]
tot = 0
for name, keys, purpose, vis, math in plan:
    sec = T(keys) + (7 if "s6" in keys else 0); tot += sec
    rows.append([P("<b>%s</b>" % name), P(tm(sec)), P(purpose), P(vis), P(math)])
rows.append([P("<b>Total</b>"), P("<b>%s</b>" % tm(tot)), P("Target 5 min (7 min maximum)"), "", ""])
doc = SimpleDocTemplate(out, pagesize=landscape(A4), leftMargin=14*mm, rightMargin=14*mm, topMargin=12*mm, bottomMargin=12*mm,
                        title="Storyboard - The Metro Fare Mystery", author="Satyashri Mali")
el = [Paragraph("Storyboard: The Metro Fare Mystery", H1),
      Paragraph("M3 Internal Assessment · Project Option 1: Animation Video · Concept: Gaussian elimination on a 3 × 3 system", B),
      Paragraph("Student: <b>Satyashri Mali</b> · ID: <b>E25B070895</b> · Tool: Manim Community v0.22 (Python)", B),
      Paragraph("Learning objective", H2),
      Paragraph("By the end of this video, the viewer will be able to <b>explain</b> how row operations turn a 3 × 3 linear system into "
                "echelon form without changing its solution, and <b>use</b> back-substitution to solve it.", B),
      Paragraph("Story", H2),
      Paragraph("The fare display at a metro station is broken. Three friends only know their weekly totals, each from a different mix of "
                "short, medium and long trips. Each total is one linear equation; Gaussian elimination recovers the three fares "
                "(₹10, ₹20, ₹30 — illustrative numbers, not official fares).", B),
      Paragraph("6-scene storyboard (plus opening frame)", H2)]
tb = Table([[P(c, SH) if i == 0 else c for c in r] if i == 0 else r for i, r in enumerate(rows)],
           colWidths=[30*mm, 14*mm, 48*mm, 78*mm, 92*mm], repeatRows=1)
tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#B8C4D6")),
                        ("ROWBACKGROUNDS", (0, 1), (-1, -2), [colors.white, colors.HexColor("#F3F6FA")]),
                        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
el += [tb, PageBreak(), Paragraph("Colour coding and visual rules", H2),
       Paragraph("Row 1 / Aman = blue · Row 2 / Riya = green · Row 3 / Karan = pink · pivots and answers = gold. "
                 "Dark background, one step animated at a time, every matrix row labelled R1–R3, all notation defined before use.", B),
       Paragraph("Mathematical verification", H2),
       Paragraph("Every number in the video is re-computed in exact arithmetic by <font name='DV'>verify_math.py</font> (included in the code folder): "
                 "R2−2R1 = (0,1,−1|−10); R3−R1 = (0,1,2|80); R3−R2 = (0,0,3|90); z = 30, y = 20, x = 10; all three receipts "
                 "(60, 110, 140) and the 2 × 2 example (1, 2) check out.", B),
       Paragraph("Narration script (recorded by the student; AI used only for scripting help)", H2)]
for sc, beats in SCRIPT.items():
    for k, txt in beats:
        el.append(Paragraph("<b>%s</b>  %s" % (k, txt), S)); el.append(Spacer(1, 2))
doc.build(el); print("wrote", out, "total", tm(tot))
