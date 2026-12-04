"""Builds the three Part III story charts (CTC timeline, safety net, who fell back) as self-contained HTML/SVG blocks for Shorthand.

Run from the data folder: python part-three/build_story_charts.py . part-three/output
"""
import csv, sys, html, os
DATA, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
BLUE, ORANGE, GRAY, LG, INK, MUTED = "#4E79A7", "#F28E2B", "#9A9893", "#E4E2DC", "#2B2B2B", "#6B6B6B"
W = 900
def esc(s): return html.escape(str(s), quote=True)
def T(x, y, s, size=14, anchor="start", fill=INK, weight=400, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}" {extra}>{esc(s)}</text>'
def wrap(cls, title, svg, h, caption):
    return (f'<div class="{cls}" style="width:min(900px,94vw);position:relative;left:50%;transform:translateX(-50%);font-family:inherit">'
            f'<svg viewBox="0 0 {W} {h}" width="100%" role="img" aria-label="{esc(title)}" style="display:block;font-family:inherit;overflow:visible">'
            f'<title>{esc(title)}</title>{svg}</svg></div>\n'
            f'<p style="font-size:14px;line-height:1.45;color:#6b6b6b;margin-top:8px">{caption}</p>')

# ---------- Chart A: CTC timeline ----------
steps = [(1998,1999,400),(1999,2001,500),(2001,2003,600),(2003,2018,1000),(2018,2021,2000),(2021,2022,3000),(2022,2025,2000),(2025,2026,2200)]
L, R, TOP, BOT = 70, 880, 40, 300
X = lambda y: L + (y - 1997) / (2026 - 1997) * (R - L)
Y = lambda v: BOT - v / 3600 * (BOT - TOP)
s = []
for v in [0, 1000, 2000, 3000]:
    s.append(f'<line x1="{L}" x2="{R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{LG if v else "#9A9893"}"/>')
    s.append(T(L - 10, Y(v) + 5, f"${v:,}", 13, "end", MUTED))
for yr in [2000, 2005, 2010, 2015, 2020, 2025]:
    s.append(T(X(yr), BOT + 22, yr, 13, "middle", MUTED))
# max credit step line
d = "M" + " L".join(f"{X(a):.1f},{Y(v):.1f} {X(b):.1f},{Y(v):.1f}" for a, b, v in steps)
s.append(f'<path d="{d}" fill="none" stroke="{GRAY}" stroke-width="3"/>')
for a, b, v in steps:
    s.append(f'<rect x="{X(a):.1f}" y="{Y(v)-10:.1f}" width="{X(b)-X(a):.1f}" height="20" fill="transparent"><title>{a}{"" if b-a==1 else "–"+str(b-1)}: maximum ${v:,} per child</title></rect>')
# zero-earnings line: 0 except 2021
z = f"M{X(1998):.1f},{Y(0):.1f} L{X(2021):.1f},{Y(0):.1f} L{X(2021):.1f},{Y(3000):.1f} L{X(2022):.1f},{Y(3000):.1f} L{X(2022):.1f},{Y(0):.1f} L{X(2026):.1f},{Y(0):.1f}"
s.append(f'<path d="{z}" fill="none" stroke="{ORANGE}" stroke-width="4"/>')
s.append(f'<rect x="{X(2021):.1f}" y="{Y(3000):.1f}" width="{X(2022)-X(2021):.1f}" height="{Y(0)-Y(3000):.1f}" fill="{ORANGE}" opacity=".18"><title>2021: fully refundable, so families with no earnings got the full $3,000 per child</title></rect>')
# legend
s.append(f'<line x1="{L}" x2="{L+28}" y1="14" y2="14" stroke="{GRAY}" stroke-width="3"/>' + T(L + 36, 19, "Maximum credit per child (ages 6–16)", 14))
s.append(f'<line x1="{L+330}" x2="{L+358}" y1="14" y2="14" stroke="{ORANGE}" stroke-width="4"/>' + T(L + 366, 19, "Credit for a child whose parents had no earnings", 14, fill="#B8611A", weight=600))
# annotations
ann = [(X(1998.2), Y(1550), ["1997: credit created", "at $400 per child"], "start"),
       (X(2017.6), Y(2350), ["2017 tax law:", "raised to $2,000"], "end"),
       (X(2020.8), Y(3250), ["2021 only: fully refundable,", "half paid monthly"], "end"),
       (X(2026), Y(2550), ["2025 law: $2,200"], "end")]
for tx, ty, lines, anchor in ann:
    for i, ln in enumerate(lines):
        s.append(T(tx, ty + 17 * i, ln, 13.5, anchor, INK, 600 if i == 0 else 400))
s.append(f'<line x1="{X(1998.6):.1f}" y1="{Y(1550)+24:.1f}" x2="{X(1998.6):.1f}" y2="{Y(400)-6:.1f}" stroke="{GRAY}"/>')
s.append(T(X(2009.5), Y(0) - 10, "Families with no earnings got nothing, every year but 2021", 13.5, "middle", "#B8611A"))
A = wrap("ctc-timeline", "Child Tax Credit, 1998–2025: maximum credit vs. credit for families with no earnings", "".join(s), 330,
 "<strong>How to read:</strong> the gray line is the largest credit a family could get for each child; the orange line is what a family with no earnings got. "
 "Only in 2021 did the two meet. Hover over a line for details.<br>Sources: Taxpayer Relief Act of 1997; Tax Policy Center; Tax Foundation; IRS. Shown for a child age 6–16.")

# ---------- Chart B: safety net, with vs without ----------
rows = list(csv.DictReader(open(f"{DATA}/part-two/safety_net_1967_2022.csv")))
d = {}
for r in rows: d.setdefault(int(r["year"]), {})[r["measure"]] = float(r["child_poverty_rate_pct"])
years = sorted(d)
L, R, TOP, BOT = 60, 830, 30, 330
X = lambda y: L + (y - 1967) / (2022 - 1967) * (R - L)
Y = lambda v: BOT - v / 40 * (BOT - TOP)
s = []
for v in [0, 10, 20, 30, 40]:
    s.append(f'<line x1="{L}" x2="{R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{LG if v else GRAY}"/>' + T(L - 10, Y(v) + 5, f"{v}%", 13, "end", MUTED))
for yr in [1970, 1980, 1990, 2000, 2010, 2020]: s.append(T(X(yr), BOT + 22, yr, 13, "middle", MUTED))
wo = [(y, d[y]["Without benefits and taxes"]) for y in years]; wi = [(y, d[y]["With benefits and taxes"]) for y in years]
area = "M" + " L".join(f"{X(y):.1f},{Y(v):.1f}" for y, v in wo) + " L" + " L".join(f"{X(y):.1f},{Y(v):.1f}" for y, v in reversed(wi)) + " Z"
s.append(f'<path d="{area}" fill="{BLUE}" opacity=".13"/>')
s.append(f'<path d="M{" L".join(f"{X(y):.1f},{Y(v):.1f}" for y, v in wo)}" fill="none" stroke="{GRAY}" stroke-width="2.5" stroke-dasharray="6 4"/>')
s.append(f'<path d="M{" L".join(f"{X(y):.1f},{Y(v):.1f}" for y, v in wi)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
s.append(T(X(2022) + 8, Y(wo[-1][1]) + 5, "Without benefits", 14, fill=MUTED, weight=600) + T(X(2022) + 8, Y(wo[-1][1]) + 22, "and tax credits", 14, fill=MUTED))
s.append(T(X(2022) + 8, Y(wi[-1][1]) + 5, "With them", 14, fill=BLUE, weight=700))
for y in (2021, 2022):
    v = d[y]["With benefits and taxes"]; s.append(f'<circle cx="{X(y):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{BLUE}"/>')
s.append(T(X(2021) - 8, Y(d[2021]["With benefits and taxes"]) + 22, f"2021: {d[2021]['With benefits and taxes']:.1f}%", 13.5, "end", BLUE, 700))
s.append(T(X(2000), Y(9), "The shaded gap is the safety net at work:", 14, "middle", INK, 600))
s.append(T(X(2000), Y(9) + 18, "children kept out of poverty by benefits and tax credits", 14, "middle", INK))
for y in years:
    s.append(f'<rect x="{X(y)-6:.1f}" y="{TOP}" width="12" height="{BOT-TOP}" fill="transparent"><title>{y}: {d[y]["Without benefits and taxes"]:.1f}% without benefits and taxes, {d[y]["With benefits and taxes"]:.1f}% with them</title></rect>')
s.append(T(L - 48, TOP - 12, "Children in poverty", 13, "start", MUTED))
B = wrap("ctc-safetynet", "Child poverty with and without government benefits and taxes, 1967–2022", "".join(s), 360,
 "<strong>How to read:</strong> the dashed line is the share of children who would be poor counting only family earnings; the blue line counts benefits and tax credits too. "
 "The wider the shaded gap, the more the safety net did. Hover over any year for its values.<br>"
 "Source: Center on Budget and Policy Priorities (Trisi, 2024), Supplemental Poverty Measure anchored at the 2022 poverty line. Its 2021–2022 figures differ slightly from the Census figures in the first chart.")

# ---------- Chart C: dumbbell ----------
rows = list(csv.DictReader(open(f"{DATA}/part-two/who_fell_back_2021_2022.csv")))
g = {}
for r in rows: g.setdefault((int(r["sort_order"]), r["group"]), {})[int(r["year"])] = float(r["child_poverty_rate_pct"])
groups = sorted(g.items())
L, R, TOP = 350, 870, 50
X = lambda v: L + v / 30 * (R - L); rowh = 40
s = []
h = TOP + rowh * len(groups) + 40
for v in [0, 10, 20, 30]:
    s.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{TOP-14}" y2="{h-34}" stroke="{LG}"/>' + T(X(v), h - 14, f"{v}%", 13, "middle", MUTED))
s.append(f'<circle cx="{L}" cy="16" r="6" fill="{BLUE}"/>' + T(L + 12, 21, "2021, expanded credit", 14, fill=BLUE, weight=600))
s.append(f'<circle cx="{L+200}" cy="16" r="6" fill="{ORANGE}"/>' + T(L + 212, 21, "2022, after it expired", 14, fill="#B8611A", weight=600))
for i, (key, vals) in enumerate(groups):
    y = TOP + i * rowh + 10; a, b = vals[2021], vals[2022]; bold = key[1] == "All children"
    if bold: s.append(f'<rect x="0" y="{y-18}" width="{R+30}" height="36" fill="#F1EFEA"/>')
    s.append(T(L - 82, y + 5, key[1], 14.5, "end", INK, 700 if bold else 400))
    s.append(f'<line x1="{X(a):.1f}" x2="{X(b):.1f}" y1="{y}" y2="{y}" stroke="{GRAY}" stroke-width="3"/>')
    s.append(f'<circle cx="{X(a):.1f}" cy="{y}" r="7" fill="{BLUE}"><title>{esc(key[1])}, 2021: {a:.1f}%</title></circle>')
    s.append(f'<circle cx="{X(b):.1f}" cy="{y}" r="7" fill="{ORANGE}"><title>{esc(key[1])}, 2022: {b:.1f}%</title></circle>')
    s.append(T(X(b) + 12, y + 5, f"{b:.0f}%", 13.5, "start", "#B8611A", 600))
    s.append(T(X(a) - 12, y + 5, f"{a:.0f}%", 13.5, "end", BLUE, 600))
    s.append(T(L - 10, y + 5, f"+{b-a:.1f} pts", 13.5, "end", MUTED, 600))
s.append(T(L - 10, TOP - 22, "Change", 12.5, "end", MUTED))
C = wrap("ctc-fellback", "Child poverty in 2021 vs. 2022 by family type and race or ethnicity", "".join(s), h,
 "<strong>How to read:</strong> each row is a group of children; the blue dot is its poverty rate in 2021 and the orange dot in 2022. "
 "Longer gray lines mean a bigger jump. Groups are sorted by how far they fell back. Race groups other than Latino exclude Latino children.<br>"
 "Source: Center on Budget and Policy Priorities (Trisi, 2024), Supplemental Poverty Measure anchored at the 2022 poverty line.")

for name, snip in [("chartA_timeline", A), ("chartB_safetynet", B), ("chartC_fellback", C)]:
    open(f"{OUT}/{name}.html", "w").write(snip)
    open(f"{OUT}/{name}_preview.html", "w").write('<!doctype html><meta charset="utf-8"><body style="font-family:IBM Plex Sans,Helvetica,Arial,sans-serif;background:#F3F3F1;padding:30px 0;overflow-x:hidden"><div style="width:600px;margin:0 auto">' + snip + "</div>")
print({k: len(v) for k, v in [("A", A), ("B", B), ("C", C)]})
