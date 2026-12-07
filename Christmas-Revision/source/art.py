# -*- coding: utf-8 -*-
"""Vector drawings for the booklet (all inline SVG, so the PDF stays small)."""
import math

RED, GREEN, GOLD, BLUE, PINK, ORANGE = "#E53935", "#43A047", "#FBC02D", "#1E88E5", "#EC407A", "#FB8C00"
DKGREEN, DKRED = "#2E7D32", "#C62828"


def _ellipse_d(cx, cy, rx, ry):
    """An ellipse as two arcs, so many bulbs can share one <path>."""
    return (f"M{cx - rx:.1f},{cy:.1f}a{rx},{ry} 0 1 0 {2 * rx},0a{rx},{ry} 0 1 0 {-2 * rx},0Z")


def lights(width=840, n=33):
    """String of fairy lights for the top of each page.

    Kept deliberately cheap for the PDF: one path per colour, no transparency
    (semi-transparent highlights tripled the file size)."""
    step = width / n
    wire = ["M0,7"] + [f"Q{i * step + step / 2:.1f},17 {(i + 1) * step:.1f},7" for i in range(n)]
    cols = [RED, GREEN, GOLD, BLUE, PINK, ORANGE]
    shine = {RED: "#EF9A9A", GREEN: "#A5D6A7", GOLD: "#FFF59D", BLUE: "#90CAF9", PINK: "#F8BBD0",
             ORANGE: "#FFCC80"}
    by_col = {c: [] for c in cols}
    hi = {c: [] for c in cols}
    caps = []
    for i in range(n):
        x = i * step + step / 2
        c = cols[i % len(cols)]
        caps.append(f"M{x - 3:.1f},10h6v6h-6Z")
        by_col[c].append(_ellipse_d(x, 24, 5.2, 8.5))
        hi[c].append(_ellipse_d(x - 1.8, 21, 1.4, 3))
    body = "".join(f"<path d='{''.join(by_col[c])}' fill='{c}'/><path d='{''.join(hi[c])}' fill='{shine[c]}'/>"
                   for c in cols)
    return (f"<svg class='lights' viewBox='0 0 {width} 38'>"
            f"<path d='{' '.join(wire)}' fill='none' stroke='#33402B' stroke-width='1.6'/>"
            f"<path d='{''.join(caps)}' fill='#5D6D4E'/>{body}</svg>")


def badge(n, colour):
    shine = {"#C62828": "#E57373", "#2E7D32": "#66BB6A", "#1E88E5": "#64B5F6"}.get(colour, "#ffffff")
    return (f"<svg class='badge' viewBox='0 0 60 66'>"
            f"<rect x='23' y='0' width='14' height='10' rx='2' fill='{GOLD}' stroke='#C79100' stroke-width='1'/>"
            f"<circle cx='30' cy='38' r='27' fill='{colour}'/>"
            f"<ellipse cx='20' cy='26' rx='7' ry='4' fill='{shine}' transform='rotate(-30 20 26)'/>"
            f"<text x='30' y='33' text-anchor='middle' font-size='7.5' font-weight='600' fill='#fff' "
            f"letter-spacing='.6'>LESSON</text>"
            f"<text x='30' y='54' text-anchor='middle' font-size='21' font-weight='700' fill='#fff'>{n}</text>"
            f"</svg>")


def star(size=14, colour=GOLD):
    pts = []
    for k in range(10):
        r = 10 if k % 2 == 0 else 4.3
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{12 + r * math.cos(a):.2f},{12 + r * math.sin(a):.2f}")
    return (f"<svg class='ic' width='{size}' height='{size}' viewBox='0 0 24 24'>"
            f"<polygon points='{' '.join(pts)}' fill='{colour}' stroke='#E39B00' stroke-width='1'/></svg>")


def tree_icon(size=15):
    return (f"<svg class='ic' width='{size}' height='{size}' viewBox='0 0 24 24'>"
            f"<polygon points='12,2 20,20 4,20' fill='{GREEN}'/><rect x='10.5' y='20' width='3' height='3.5' fill='#795548'/>"
            f"<circle cx='12' cy='2.6' r='2' fill='{GOLD}'/><circle cx='10' cy='13' r='1.3' fill='{RED}'/>"
            f"<circle cx='14.5' cy='16' r='1.3' fill='{GOLD}'/></svg>")


def gift(size=15, box=RED, ribbon=GOLD):
    return (f"<svg class='ic' width='{size}' height='{size}' viewBox='0 0 24 24'>"
            f"<rect x='3' y='9' width='18' height='13' rx='1.5' fill='{box}'/>"
            f"<rect x='2' y='6.5' width='20' height='4.5' rx='1.2' fill='{box}' stroke='#fff' stroke-width='.6'/>"
            f"<rect x='10.5' y='6.5' width='3' height='15.5' fill='{ribbon}'/>"
            f"<path d='M12,6.5 C8,1 4,4 7,6.5 Z M12,6.5 C16,1 20,4 17,6.5 Z' fill='{ribbon}'/></svg>")


def bauble(size=15, colour=RED):
    return (f"<svg class='ic' width='{size}' height='{size}' viewBox='0 0 24 24'>"
            f"<rect x='9.5' y='2' width='5' height='4' rx='1' fill='{GOLD}'/>"
            f"<circle cx='12' cy='14' r='8.5' fill='{colour}'/>"
            f"<ellipse cx='9' cy='11' rx='2.4' ry='1.4' fill='#F6B4B4'/></svg>")


def cracker(size=17):
    return (f"<svg class='ic' width='{size}' height='{size}' viewBox='0 0 28 24'>"
            f"<rect x='8' y='7' width='12' height='10' rx='2' fill='{RED}'/>"
            f"<polygon points='8,9 2,4 2,20 8,15' fill='{GOLD}'/><polygon points='20,9 26,4 26,20 20,15' fill='{GOLD}'/>"
            f"<rect x='12.5' y='7' width='3' height='10' fill='#FBE3E3'/></svg>")


def reindeer(size=17):
    return (f"<svg class='ic' width='{size}' height='{size}' viewBox='0 0 24 24'>"
            f"<path d='M7,8 L4,2 M5.2,4.5 L2,4 M17,8 L20,2 M18.8,4.5 L22,4' stroke='#6D4C41' stroke-width='1.6' "
            f"stroke-linecap='round' fill='none'/>"
            f"<ellipse cx='12' cy='14' rx='6.5' ry='7.5' fill='#8D6E63'/>"
            f"<circle cx='9.6' cy='12' r='1' fill='#222'/><circle cx='14.4' cy='12' r='1' fill='#222'/>"
            f"<circle cx='12' cy='18.5' r='2.4' fill='{RED}'/></svg>")


def sleigh(size=19):
    return (f"<svg class='ic' width='{size}' height='{size}' viewBox='0 0 28 24'>"
            f"<path d='M3,9 h13 a6,6 0 0 1 6,6 v1 H6 a3,3 0 0 1 -3,-3 Z' fill='{RED}'/>"
            f"<path d='M2,20 H22 q4,0 4,-4' stroke='{GOLD}' stroke-width='2' fill='none' stroke-linecap='round'/>"
            f"<line x1='8' y1='16' x2='8' y2='20' stroke='{GOLD}' stroke-width='1.6'/>"
            f"<line x1='18' y1='16' x2='18' y2='20' stroke='{GOLD}' stroke-width='1.6'/>"
            f"<rect x='9' y='4' width='6' height='6' fill='{GREEN}'/><rect x='11.4' y='4' width='1.2' height='6' fill='{GOLD}'/></svg>")


def elf_hat(size=16):
    return (f"<svg class='ic' width='{size}' height='{size}' viewBox='0 0 24 24'>"
            f"<path d='M4,18 C8,10 13,4 21,5 C16,8 15,13 16,18 Z' fill='{GREEN}'/>"
            f"<rect x='3' y='17' width='15' height='4' rx='2' fill='#fff' stroke='#ccc' stroke-width='.6'/>"
            f"<circle cx='21' cy='5' r='2.4' fill='{RED}'/></svg>")


def holly(w=46):
    return (f"<svg class='holly' width='{w}' viewBox='0 0 60 30'>"
            f"<path d='M30,16 C24,4 12,6 4,9 C9,11 8,15 13,15 C14,19 19,18 21,21 C24,18 28,19 30,16 Z' fill='{DKGREEN}'/>"
            f"<path d='M30,16 C36,4 48,6 56,9 C51,11 52,15 47,15 C46,19 41,18 39,21 C36,18 32,19 30,16 Z' fill='{GREEN}'/>"
            f"<circle cx='27' cy='19' r='3.4' fill='{RED}'/><circle cx='33' cy='19' r='3.4' fill='{DKRED}'/>"
            f"<circle cx='30' cy='14' r='3.4' fill='{RED}'/></svg>")


def gift_box_inline():
    """A little present used as the 'missing number' box."""
    return ("<svg class='mbox' viewBox='0 0 24 24'>"
            f"<rect x='2' y='6' width='20' height='16' rx='2' fill='#fff' stroke='{RED}' stroke-width='2'/>"
            f"<rect x='10.5' y='6' width='3' height='16' fill='{GOLD}'/>"
            f"<path d='M12,6 C8,0 3,3 7,6 Z M12,6 C16,0 21,3 17,6 Z' fill='{GOLD}'/></svg>")


# ------------------------------------------------------------- Deck the Tree --
def deck_tree(numbers):
    """Christmas tree with 14 numbered baubles (top to bottom, left to right)."""
    rows = [(78, [120]), (118, [98, 142]), (165, [82, 120, 158]),
            (212, [62, 101, 139, 178]), (262, [52, 96, 144, 188])]
    spots = [(x, y) for y, xs in rows for x in xs]
    assert len(spots) == len(numbers) == 14
    parts = [
        "<svg class='decktree' viewBox='0 0 240 335'>",
        "<polygon points='120,34 62,128 178,128' fill='#2E7D32'/>",
        "<polygon points='120,84 38,222 202,222' fill='#388E3C'/>",
        "<polygon points='120,150 8,292 232,292' fill='#2E7D32'/>",
        "<rect x='104' y='292' width='32' height='32' fill='#6D4C41'/>",
        f"<path d='M70,128 Q120,150 170,128' stroke='{GOLD}' stroke-width='3' stroke-dasharray='1 5' "
        "stroke-linecap='round' fill='none'/>",
        f"<path d='M48,222 Q120,250 192,222' stroke='{GOLD}' stroke-width='3' stroke-dasharray='1 5' "
        "stroke-linecap='round' fill='none'/>",
    ]
    pts = []
    for k in range(10):
        r = 17 if k % 2 == 0 else 7.5
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{120 + r * math.cos(a):.1f},{26 + r * math.sin(a):.1f}")
    parts.append(f"<polygon points='{' '.join(pts)}' fill='{GOLD}' stroke='#E39B00' stroke-width='1.5'/>")
    for (x, y), num in zip(spots, numbers):
        parts.append(
            f"<rect x='{x - 4}' y='{y - 21}' width='8' height='6' rx='1' fill='{GOLD}'/>"
            f"<circle cx='{x}' cy='{y}' r='16' fill='#fff' stroke='{RED}' stroke-width='2.4'/>"
            f"<text x='{x}' y='{y + 5}' text-anchor='middle' font-size='14.5' font-weight='700' "
            f"fill='#212121'>{num}</text>")
    parts.append("</svg>")
    return "".join(parts)


# ------------------------------------------------------------ Mixed Bag figs --
def fig_rect(wlab, hlab, w, h, maxw=88, maxh=50):
    s = min(maxw / w, maxh / h)
    W, H = w * s, h * s
    vw, vh = W + 50, H + 26
    x0, y0 = 6, 6
    return (f"<svg class='fig' viewBox='0 0 {vw:.0f} {vh:.0f}' width='{vw * 0.9:.0f}'>"
            f"<rect x='{x0}' y='{y0}' width='{W:.1f}' height='{H:.1f}' fill='#E8F5E9' stroke='#2E7D32' stroke-width='1.6'/>"
            f"<text x='{x0 + W / 2:.1f}' y='{y0 + H + 15:.1f}' text-anchor='middle' font-size='11'>{wlab}</text>"
            f"<text x='{x0 + W + 6:.1f}' y='{y0 + H / 2 + 4:.1f}' font-size='11'>{hlab}</text></svg>")


def fig_square(lab, side=46):
    x0, y0 = 6, 6
    t = lambda x1, y1, x2, y2: f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#2E7D32' stroke-width='1.4'/>"
    m = side / 2
    ticks = (t(x0 + m, y0 - 3, x0 + m, y0 + 3) + t(x0 + m, y0 + side - 3, x0 + m, y0 + side + 3)
             + t(x0 - 3, y0 + m, x0 + 3, y0 + m) + t(x0 + side - 3, y0 + m, x0 + side + 3, y0 + m))
    return (f"<svg class='fig' viewBox='0 0 {side + 44} {side + 26}' width='{(side + 44) * 0.9:.0f}'>"
            f"<rect x='{x0}' y='{y0}' width='{side}' height='{side}' fill='#E3F2FD' stroke='#2E7D32' stroke-width='1.6'/>"
            + ticks +
            f"<text x='{x0 + m}' y='{y0 + side + 16}' text-anchor='middle' font-size='11'>{lab}</text></svg>")


def fig_flag(blab, hlab):
    """Bunting flag: base along the top, apex below. Base 20 : height 30, drawn to that ratio.
    The base is labelled above the string; the height is shown twice: as a dashed line inside
    (with a right-angle mark) and as a labelled measuring line outside, so no label sits on a line."""
    s = 2.0
    b, h = 20 * s, 30 * s
    x0, y0 = 10, 22
    ax, ay = x0 + b / 2, y0 + h
    mx = x0 + b + 9                     # measuring line for the height
    return (f"<svg class='fig' viewBox='0 0 {b + 62:.0f} {h + 30:.0f}' width='{(b + 62) * 1.0:.0f}'>"
            f"<line x1='2' y1='{y0}' x2='{x0 + b + 4}' y2='{y0}' stroke='#8D6E63' stroke-width='1.5'/>"
            f"<polygon points='{x0},{y0} {x0 + b},{y0} {ax},{ay}' fill='#FFEBEE' stroke='{RED}' stroke-width='1.6'/>"
            f"<line x1='{ax}' y1='{y0}' x2='{ax}' y2='{ay}' stroke='#555' stroke-width='1.1' stroke-dasharray='3 2'/>"
            f"<polyline points='{ax},{y0 + 5} {ax + 5},{y0 + 5} {ax + 5},{y0}' fill='none' stroke='#555' stroke-width='1'/>"
            f"<line x1='{mx}' y1='{y0}' x2='{mx}' y2='{ay}' stroke='#555' stroke-width='1'/>"
            f"<line x1='{mx - 3}' y1='{y0}' x2='{mx + 3}' y2='{y0}' stroke='#555' stroke-width='1'/>"
            f"<line x1='{mx - 3}' y1='{ay}' x2='{mx + 3}' y2='{ay}' stroke='#555' stroke-width='1'/>"
            f"<line x1='{ax}' y1='{ay}' x2='{mx}' y2='{ay}' stroke='#999' stroke-width='.8' stroke-dasharray='2 2'/>"
            f"<text x='{x0 + b / 2}' y='{y0 - 6}' text-anchor='middle' font-size='10.5'>{blab}</text>"
            f"<text x='{mx + 4}' y='{y0 + h / 2 + 4}' font-size='10.5'>{hlab}</text></svg>")


def fig_bag(nred, ngold):
    items = []
    x = 12
    for i in range(nred + ngold):
        c = RED if i < nred else GOLD
        items.append(f"<rect x='{x - 3}' y='4' width='6' height='5' rx='1' fill='#9E9E9E'/>"
                     f"<circle cx='{x}' cy='17' r='9' fill='{c}' stroke='#555' stroke-width='.8'/>"
                     f"<ellipse cx='{x - 3}' cy='14' rx='2.5' ry='1.5' fill='{'#F6B4B4' if c == RED else '#FFF2B3'}'/>")
        x += 22
    return (f"<svg class='fig' viewBox='0 0 {x - 4} 40' width='{(x - 4) * 0.95:.0f}'>" + "".join(items)
            + f"<text x='{12 + 22 * (nred - 1) / 2}' y='38' text-anchor='middle' font-size='9'>red</text>"
            + f"<text x='{12 + 22 * nred + 22 * (ngold - 1) / 2}' y='38' text-anchor='middle' font-size='9'>gold</text>"
            + "</svg>")


def fig_spinner(colours):
    """Spinner with equal parts, each labelled with its colour (so it still works in black and white)."""
    fills = {"red": "#EF9A9A", "green": "#A5D6A7", "gold": "#FFE082", "blue": "#90CAF9"}
    cx, cy, r = 44, 44, 40
    n = len(colours)
    parts = ["<svg class='fig' viewBox='0 0 88 88' width='92'>"]
    for i, c in enumerate(colours):
        a0 = -math.pi / 2 + i * 2 * math.pi / n
        a1 = a0 + 2 * math.pi / n
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        parts.append(f"<path d='M{cx},{cy} L{x0:.2f},{y0:.2f} A{r},{r} 0 0 1 {x1:.2f},{y1:.2f} Z' "
                     f"fill='{fills[c]}' stroke='#333' stroke-width='1.2'/>")
        am = (a0 + a1) / 2
        parts.append(f"<text x='{cx + 22 * math.cos(am):.1f}' y='{cy + 22 * math.sin(am) + 3.5:.1f}' "
                     f"text-anchor='middle' font-size='10' font-weight='600'>{c}</text>")
    parts.append(f"<circle cx='{cx}' cy='{cy}' r='2.6' fill='#212121'/></svg>")
    return "".join(parts)


def figure(spec):
    kind = spec[0]
    if kind == "rect":
        return fig_rect(*spec[1:])
    if kind == "square":
        return fig_square(spec[1])
    if kind == "flag":
        return fig_flag(*spec[1:])
    if kind == "bag":
        return fig_bag(*spec[1:])
    if kind == "spinner":
        return fig_spinner(spec[1])
    raise ValueError(kind)


# --------------------------------------------------------------- Cover scene --
def cover_scene():
    p = ["<svg class='scene' viewBox='0 0 600 292'>",
         "<defs><clipPath id='sc'><rect x='0' y='0' width='600' height='292' rx='16'/></clipPath></defs>",
         "<g clip-path='url(#sc)'>",
         "<rect x='0' y='0' width='600' height='292' fill='#DCEFFA'/>",
         "<rect x='0' y='168' width='600' height='40' fill='#8ACFE6'/>",
         "<path d='M0,176 Q40,170 80,176 T160,176 T240,176 T320,176 T400,176 T480,176 T560,176 T640,176' "
         "stroke='#CDEBF5' stroke-width='2' fill='none'/>",
         "<path d='M0,200 Q150,186 300,198 T600,194 V292 H0 Z' fill='#F6E2AE'/>"]
    # sun
    rays = "".join(f"<line x1='{520 + 40 * math.cos(a):.1f}' y1='{58 + 40 * math.sin(a):.1f}' "
                   f"x2='{520 + 52 * math.cos(a):.1f}' y2='{58 + 52 * math.sin(a):.1f}' stroke='#FDD835' "
                   f"stroke-width='4' stroke-linecap='round'/>" for a in [k * math.pi / 6 for k in range(12)])
    p.append(rays + "<circle cx='520' cy='58' r='32' fill='#FFEB3B' stroke='#FDD835' stroke-width='3'/>")
    # sparkles
    for (x, y, s) in [(40, 40, 1), (215, 28, .8), (420, 112, .9), (150, 150, .7), (575, 140, .8)]:
        p.append(f"<g transform='translate({x},{y}) scale({s})' stroke='#fff' stroke-width='2.4' "
                 f"stroke-linecap='round'><line x1='-8' y1='0' x2='8' y2='0'/><line x1='0' y1='-8' x2='0' y2='8'/>"
                 f"<line x1='-5.5' y1='-5.5' x2='5.5' y2='5.5'/><line x1='-5.5' y1='5.5' x2='5.5' y2='-5.5'/></g>")
    # tree
    p += ["<polygon points='300,38 246,112 354,112' fill='#2E7D32'/>",
          "<polygon points='300,78 226,168 374,168' fill='#388E3C'/>",
          "<polygon points='300,122 206,222 394,222' fill='#2E7D32'/>",
          "<rect x='288' y='222' width='24' height='24' fill='#6D4C41'/>",
          f"<path d='M254,112 Q300,128 346,112' stroke='{GOLD}' stroke-width='3' stroke-dasharray='1 5' "
          "stroke-linecap='round' fill='none'/>",
          f"<path d='M234,168 Q300,186 366,168' stroke='{GOLD}' stroke-width='3' stroke-dasharray='1 5' "
          "stroke-linecap='round' fill='none'/>"]
    pts = []
    for k in range(10):
        r = 20 if k % 2 == 0 else 8.5
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{300 + r * math.cos(a):.1f},{32 + r * math.sin(a):.1f}")
    p.append(f"<polygon points='{' '.join(pts)}' fill='{GOLD}' stroke='#E39B00' stroke-width='2'/>")
    for (x, y, c) in [(282, 96, RED), (318, 100, BLUE), (262, 150, GOLD), (300, 140, RED), (340, 152, GOLD),
                      (246, 205, BLUE), (282, 200, RED), (322, 206, BLUE), (360, 198, RED)]:
        p.append(f"<circle cx='{x}' cy='{y}' r='8' fill='{c}'/><ellipse cx='{x - 2.5}' cy='{y - 2.5}' rx='2.4' "
                 f"ry='1.5' fill='#fff'/>")
    for (x, y, s) in [(300, 70, "÷"), (296, 128, "+"), (300, 186, "=")]:
        p.append(f"<text x='{x}' y='{y}' text-anchor='middle' font-size='17' font-weight='700' fill='#fff'>{s}</text>")
    # presents

    def present(x, y, w, h, box, rib):
        return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{box}'/>"
                f"<rect x='{x + w / 2 - 3}' y='{y}' width='6' height='{h}' fill='{rib}'/>"
                f"<rect x='{x}' y='{y + h * .35:.1f}' width='{w}' height='5' fill='{rib}'/>"
                f"<path d='M{x + w / 2},{y} c-8,-10 -16,-2 -7,1 Z M{x + w / 2},{y} c8,-10 16,-2 7,1 Z' fill='{rib}'/>")
    p += [present(196, 214, 44, 36, RED, GOLD), present(244, 226, 32, 24, BLUE, "#fff"),
          present(326, 222, 40, 28, GREEN, RED), present(370, 232, 30, 18, GOLD, RED)]
    # beach umbrella and thongs
    seg = []
    cx, cy, R = 492, 132, 62
    for i in range(6):
        a0 = math.pi + i * math.pi / 6
        a1 = a0 + math.pi / 6
        col = RED if i % 2 == 0 else "#fff"
        seg.append(f"<path d='M{cx},{cy} L{cx + R * math.cos(a0):.1f},{cy + R * math.sin(a0):.1f} "
                   f"A{R},{R} 0 0 1 {cx + R * math.cos(a1):.1f},{cy + R * math.sin(a1):.1f} Z' fill='{col}' "
                   f"stroke='{RED}' stroke-width='1.5'/>")
    p.append(f"<line x1='{cx}' y1='{cy - 8}' x2='{cx + 10}' y2='238' stroke='#8D6E63' stroke-width='4'/>"
             + "".join(seg))
    p.append("<g transform='translate(440,236) rotate(-12)'><ellipse cx='0' cy='0' rx='7' ry='15' fill='#26A69A'/>"
             "<path d='M-6,-2 L0,-11 L6,-2' stroke='#fff' stroke-width='2' fill='none'/></g>"
             "<g transform='translate(458,238) rotate(8)'><ellipse cx='0' cy='0' rx='7' ry='15' fill='#26A69A'/>"
             "<path d='M-6,-2 L0,-11 L6,-2' stroke='#fff' stroke-width='2' fill='none'/></g>")
    # equation bubbles
    p.append("<rect x='34' y='70' width='160' height='46' rx='23' fill='#fff' stroke='#E53935' stroke-width='3'/>"
             "<text x='114' y='101' text-anchor='middle' font-size='22' font-weight='700' fill='#212121'>"
             "<tspan font-family='Liberation Serif, serif' font-style='italic' font-weight='400' font-size='25'>x"
             "</tspan> + 5 = 12</text>"
             "<rect x='52' y='132' width='124' height='40' rx='20' fill='#fff' stroke='#43A047' stroke-width='3'/>"
             "<text x='114' y='159' text-anchor='middle' font-size='20' font-weight='700' fill='#C62828'>"
             "<tspan font-family='Liberation Serif, serif' font-style='italic' font-weight='400' font-size='23'>x"
             "</tspan> = 7 <tspan font-family='DejaVu Sans, sans-serif'>✓</tspan></text>")
    p.append("</g></svg>")
    return "".join(p)
