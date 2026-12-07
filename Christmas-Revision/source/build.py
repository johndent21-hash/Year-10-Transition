# -*- coding: utf-8 -*-
"""Build the Year 10 Transition "Merry Maths-mas!" booklet as HTML.

    python3 build.py        -> writes the .html next to this file (after check.py passes)
    node print.js           -> prints the .html to PDF with Chromium
"""
import html
import re
from pathlib import Path

import art as A
import check            # raises SystemExit if any answer, puzzle or total is wrong
import content as C

ANS = check.ANSWERS
TOTAL_PAGES = 8
HERE = Path(__file__).resolve().parent

# ------------------------------------------------------------------ helpers --
TOK = re.compile(r"\d+(?:\.\d+)?|[A-Za-z]|[-+*/=()]|\s+|.")


def atom(t):
    if re.fullmatch(r"[A-Za-z]", t):
        return f"<i class='v'>{t}</i>"
    return html.escape(t)


def m(s):
    """ASCII maths ('2*x + 1 = 9', 'x/2 = 7') -> HTML with italic pronumerals and stacked fractions."""
    toks = TOK.findall(s)
    out, i = [], 0
    while i < len(toks):
        t = toks[i]
        if (i + 2 < len(toks) and toks[i + 1] == "/" and re.fullmatch(r"\d+", toks[i + 2])
                and re.fullmatch(r"[A-Za-z]|\d+", t)):
            out.append(f"<span class='fr'><span class='fn'>{atom(t)}</span><span class='fd'>{toks[i + 2]}</span></span>")
            i += 3
            continue
        if t == "*":
            prev = toks[i - 1] if i else ""
            nxt = toks[i + 1] if i + 1 < len(toks) else ""
            if re.fullmatch(r"\d+", prev) and re.fullmatch(r"[A-Za-z]", nxt):
                i += 1          # 2*x is printed as 2x
                continue
            out.append("×")
        elif t == "-":
            out.append("−")
        else:
            out.append(atom(t))
        i += 1
    return "<span class='m'>" + "".join(out) + "</span>"


def pron(eq):
    return re.search(r"[A-Za-z]", eq).group(0)


def ansline(letter=None, pre="", post="", width=17):
    lead = f"<i class='v'>{letter}</i> = " if letter else (pre + " " if pre else "")
    tail = f" {post}" if post else ""
    return f"<div class='al'>{lead}<span class='ln' style='width:{width}mm'></span>{tail}</div>"


def eq_card(n, eq, extra_cls=""):
    return (f"<div class='qc {extra_cls}'><div class='qtop'><span class='qn'>{n}</span>"
            f"<span class='eq'>{m(eq)}</span></div>{ansline(pron(eq))}</div>")


def mixed_card(item):
    fig = f"<div class='figwrap'>{A.figure(item['fig'])}</div>" if item.get("fig") else ""
    cls = "mc hasfig" if fig else "mc"
    return (f"<div class='{cls}'><div class='mtext'><span class='qn g'>{item['n']}</span>"
            f"<span class='pill {item['tag']}'>{item['tag']}</span>{item['text']}</div>{fig}"
            f"{ansline(pre=item['pre'], post=item['post'], width=16)}</div>")


def mixed_bag(items, height):
    cards = "".join(mixed_card(it) for it in items)
    return (f"<div class='sh'>{A.gift()}<span>Santa’s Mixed Bag</span>"
            f"<span class='sub'>A little bit of everything from Year 10</span></div>"
            f"<div class='grid g3' style='height:{height}mm'>{cards}</div>")


def lesson_head(n, part, title, lead, level):
    colour = {1: "#C62828", 2: "#2E7D32", 3: "#1E88E5"}[n]
    lvl_cls = {"Easy": "easy", "Medium": "med", "Easy → Medium": "em"}[level]
    return (f"<div class='lhead'>{A.badge(n, colour)}<div class='ltitle'><h1>{title}</h1>"
            f"<div class='lsub'><b>Lesson {n} · Page {part} of 2</b> · {lead}</div></div>"
            f"<div class='lright'><span class='lvl {lvl_cls}'>{level.upper()}</span>"
            f"<div class='name'>Name<span class='nl'></span></div></div></div>")


def howto(title, left, right, tip=None):
    tip_html = f"<div class='tip'><b>★ Tip:</b> {tip}</div>" if tip else ""
    return (f"<section class='howto'>{A.holly()}<div class='hh'>{A.star()}<span>{title}</span></div>"
            f"<div class='hcols'><div class='ex'>{left}</div><div class='ex'>{right}</div></div>{tip_html}</section>")


def exh(t):
    return f"<div class='exh'>{t}</div>"


def line(body, note="", ck=""):
    n = f"<span class='note'>{note}</span>" if note else ""
    c = f"<span class='ck'>{ck}</span>" if ck else ""
    return f"<div class='l2'>{body}{n}{c}</div>"


def page(inner, foot_left, page_no, cls=""):
    return (f"<div class='page {cls}'><img class='lights' src='assets/lights.png' alt=''>{inner}"
            f"<div class='foot'><span>{foot_left}</span><span>Page {page_no} of {TOTAL_PAGES}</span></div>"
            f"<div class='candy'></div></div>")


def foot(lesson, qs):
    return f"{C.BOOKLET} · <b>Lesson {lesson}</b> · Questions {qs}"


def code_puzzle(code, qrange):
    cells = []
    for b in code["boxes"]:
        if b == " ":
            cells.append("<div class='cgap'></div>")
        else:
            cells.append(f"<div class='cell'><div class='cbox'></div><div class='clab'>Q{b}</div></div>")
    keys = sorted(code["key"].items())
    head = "".join(f"<td>{k}</td>" for k, _ in keys)
    lets = "".join(f"<td>{v}</td>" for _, v in keys)
    return (f"<div class='puz'><div class='sh red'>{A.cracker()}<span>Christmas Cracker Code</span>"
            f"<span class='sub'>{code['riddle']}</span></div>"
            f"<div class='ptext'>Each box shows a question number. Find your answer to that question in the "
            f"key, then write its letter in the box.</div>"
            f"<div class='code'><div class='cells'>{''.join(cells)}</div>"
            f"<table class='key'><tr><th>Answer</th>{head}</tr><tr><th>Letter</th>{lets}</tr></table></div></div>")


def flow_rows(eq, scaffold):
    """Backtracking boxes for a*x + b = c."""
    lhs, rhs = eq.split("=")
    mm = re.fullmatch(r"\s*(\d+)\*([a-z])\s*([+-])\s*(\d+)\s*", lhs)
    a, v, sign, b = int(mm.group(1)), mm.group(2), mm.group(3), int(mm.group(4))
    c = int(rhs)
    vv = f"<i class='v'>{v}</i>"
    op2 = f"+ {b}" if sign == "+" else f"− {b}"
    inv2 = f"− {b}" if sign == "+" else f"+ {b}"
    box = lambda t: f"<span class='fb'>{t}</span>"
    blank = "<span class='fb blank'></span>"
    arr = lambda op: f"<span class='fa'>→ <b>{op}</b></span>"
    arr_blank = "<span class='fa'>→ <span class='opb'></span></span>"
    build = (f"<div class='frow'><span class='fl'>Build</span>{box(vv)}{arr('× ' + str(a))}"
             f"{box(str(a) + vv)}{arr(op2)}{box(c)}</div>")
    if scaffold == "full":
        undo = (f"<div class='frow'><span class='fl'>Undo</span>{box(c)}{arr(inv2)}{blank}"
                f"{arr('÷ ' + str(a))}{blank}</div>")
    else:
        undo = f"<div class='frow'><span class='fl'>Undo</span>{box(c)}{arr_blank}{blank}{arr_blank}{blank}</div>"
    return f"<div class='flow'>{build}{undo}</div>"


# -------------------------------------------------------------------- pages --
def cover():
    cards = [
        (1, "#C62828", "Lesson 1: Equations with + and −", "Deck the Tree and the Cracker Code · pages 2–3", "Easy"),
        (2, "#2E7D32", "Lesson 2: Equations with × and ÷", "Sleigh Ride maze and Elf Ernie · pages 4–5", "Easy → Medium"),
        (3, "#1E88E5", "Lesson 3: Two-step equations", "Backtracking, riddles and the final code · pages 6–7", "Medium"),
    ]
    lc = "".join(
        f"<div class='lcard' style='border-color:{c}'><div class='lnum' style='background:{c}'>{n}</div>"
        f"<div><div class='lct'>{t}</div><div class='lcs'>{s}</div><div class='lcl'>{lv}</div></div></div>"
        for n, c, t, s, lv in cards)
    baubles = "".join(f"<div class='cdb'><svg viewBox='0 0 40 46'><rect x='14' y='0' width='12' height='8' rx='2' "
                      f"fill='{A.GOLD}'/><circle cx='20' cy='26' r='18' fill='#fff' stroke='{col}' stroke-width='3'/>"
                      f"<text x='20' y='32' text-anchor='middle' font-size='16' font-weight='700' fill='#212121'>{k}"
                      f"</text></svg></div>" for k, col in [(1, "#C62828"), (2, "#2E7D32"), (3, "#1E88E5")])
    focus = C.OUTCOMES_FOCUS
    mixed = ", ".join(C.OUTCOMES_MIXED)
    inner = f"""
<div class='chead'><img class='logo' src='assets/kingscliff-logo.png' alt='Kingscliff High School'>
<div class='cname'><span>Name</span><span class='nl' style='width:62mm'></span><span>Class</span><span class='nl' style='width:24mm'></span></div></div>
<div class='kicker'>YEAR 10 TRANSITION · CHRISTMAS REVISION</div>
<div class='ctitle'><span class='r'>Merry</span> <span class='g'>Maths-mas!</span></div>
<div class='csub'>3 festive lessons · 60 questions · mostly <b>equations</b>, plus a little bit of everything</div>
{A.cover_scene()}
<div class='lcards'>{lc}</div>
<div class='countdown'><div><div class='cdt'>My Christmas countdown</div><div class='cds'>Colour a bauble when you finish each lesson.</div></div>
<div class='cdbs'>{baubles}<div class='cdb'>{A.star(40)}</div></div></div>
<div class='howuse'><div class='hut'>How to use this booklet</div><ul>
<li>Each lesson is <b>2 pages</b> for one hour, with <b>10 questions a page</b>.</li>
<li>Start each page with the <b>How to</b> box. It shows you the steps.</li>
<li><b class='gr'>Elf Equation Workshop</b> is equation practice. <b class='rd'>Santa’s Mixed Bag</b> revises money, percentages, measurement, statistics and probability.</li>
<li>Solve the puzzles and crack the codes. Then check your work with the answers on page 8.</li></ul></div>
<div class='outc'><b>NSW Mathematics K–10 Syllabus (2022) outcomes.</b> Focus (70%): {focus} (linear equations of up to 2 steps). Mixed revision (30%): {mixed}. Working mathematically: MAO-WM-01. Calculator allowed.
Diagrams are not drawn to scale.</div>"""
    return page(inner, C.BOOKLET, 1, "cover")


def l1p1():
    cards = "".join(eq_card(n, eq) for n, eq, _ in C.L1P1_EQ)
    ticks = "".join(f"<span class='tk'>{n}</span>" for n, *_ in C.L1P1_EQ)
    cards += (f"<div class='qc check'><div class='cht'>✔ Check it!</div><div class='chs'>Put each answer back into "
              f"its equation. Is it true? Tick the number.</div><div class='tks'>{ticks}</div></div>")
    gift = A.gift_box_inline()
    left = (exh("EXAMPLE 1 · MISSING NUMBER")
            + line(f"<span class='m'>{gift} + 4 = 10</span>")
            + line("What number plus 4 makes 10?")
            + line(f"<span class='m'>{gift} = 6</span>"))
    right = (exh("EXAMPLE 2 · THE SAME PUZZLE WITH <i class='v'>x</i>")
             + line(m("x + 4 = 10"))
             + line(m("x = 10 - 4"), "(undo + 4: take away 4)")
             + line("<b>" + m("x = 6") + "</b>", "", "Check: 6 + 4 = 10 ✓"))
    inner = (lesson_head(1, 1, "Equations with +", "Undo + by taking away (subtracting).", "Easy")
             + howto("How to solve an equation with +", left, right,
                     "<i class='v'>x</i> is just a missing number. Whatever you do to one side, do to the other side.")
             + f"""<div class='wrow' style='height:134mm'>
<div class='wleft'><div class='sh'>{A.tree_icon()}<span>Elf Equation Workshop</span><span class='sub'>Solve each equation.</span></div>
<div class='grid g2' style='flex:1'>{cards}</div></div>
<div class='puz tree'><div class='sh red'>{A.bauble()}<span>Deck the Tree</span><span class='sub'>Q1–7</span></div>
<div class='ptext'>Colour every bauble that shows one of your answers to Q1–7. Leave the others white. If all your
answers are right, you will colour exactly <b>7</b> baubles.</div>{A.deck_tree(C.TREE_ORDER)}</div></div>"""
             + mixed_bag(C.L1P1_MIX, 63))
    return page(inner, foot(1, "1–10"), 2)


def l1p2():
    row1 = "".join(eq_card(n, eq) for n, eq, _ in C.L1P2_EQ[:4])
    row2 = "".join(eq_card(n, eq) for n, eq, _ in C.L1P2_EQ[4:])
    left = (exh("EXAMPLE")
            + line(m("x - 3 = 5"))
            + line(m("x = 5 + 3"), "(undo − 3: add 3)")
            + line("<b>" + m("x = 8") + "</b>", "", "Check: 8 − 3 = 5 ✓"))
    right = (exh("DO THE OPPOSITE")
             + "<table class='opp'><tr><td>See <b>+ 4</b></td><td>→</td><td>take away 4</td></tr>"
             + "<tr><td>See <b>− 4</b></td><td>→</td><td>add 4</td></tr></table>"
             + line("<span class='small'>Look at the sign in front of the number, then do the opposite.</span>"))
    inner = (lesson_head(1, 2, "Equations with −", "Undo − by adding.", "Easy")
             + howto("How to solve an equation with −", left, right,
                     "Always check by putting your answer back into the equation.")
             + f"<div class='sh'>{A.tree_icon()}<span>Elf Equation Workshop</span>"
               f"<span class='sub'>Solve each equation. Watch out: Q17 has a +.</span></div>"
             + f"<div class='grid g4' style='height:35mm'>{row1}</div>"
             + f"<div class='grid g3' style='height:35mm'>{row2}</div>"
             + code_puzzle(C.CODE1, "Q11–17")
             + mixed_bag(C.L1P2_MIX, 66))
    return page(inner, foot(1, "11–20"), 3)


def l2p1():
    left = (exh("EXAMPLE 1")
            + line(m("3*x = 12"), "(3<i class='v'>x</i> means 3 × <i class='v'>x</i>)")
            + line(m("x = 12 ÷ 3"), "(undo × 3: divide by 3)")
            + line("<b>" + m("x = 4") + "</b>", "", "Check: 3 × 4 = 12 ✓"))
    right = (exh("EXAMPLE 2")
             + line(m("10*a = 50"))
             + line(m("a = 50 ÷ 10"), "(undo × 10: divide by 10)")
             + line("<b>" + m("a = 5") + "</b>", "", "Check: 10 × 5 = 50 ✓"))
    cells = {}
    for q, tag, eq, a, r, c in C.MAZE["nodes"]:
        start = tag == "START"
        cells[(r, c)] = (f"<div class='mcell{' start' if start else ''}'><span class='mtag'>{tag}</span>"
                         f"<div class='meq'>{m(eq)}</div>"
                         f"<div class='mans'><i class='v'>x</i> = <span class='ln' style='width:11mm'></span> "
                         f"→ go to <span class='ln' style='width:9mm'></span></div></div>")
    for tag, r, c in C.MAZE["oops"]:
        cells[(r, c)] = (f"<div class='mcell oops'><span class='mtag'>{tag}</span><div class='oo'>Oops! Wrong "
                         f"chimney.<br>Go back and check your last answer.</div></div>")
    grid = "".join(cells[(r, c)] for r in range(3) for c in range(3))
    path = " → ".join(["START"] + ["<span class='pb'></span>"] * 6 + ["20"])
    pole = (f"<div class='pole'>{A.gift(30)}{A.gift(26, A.GREEN, A.RED)}<div class='pn'>{C.MAZE['finish']}</div>"
            f"<div class='pl'>North Pole</div></div>")
    inner = (lesson_head(2, 1, "Equations with ×", "Undo × by dividing.", "Easy")
             + howto("How to solve an equation with ×", left, right,
                     "Use your times tables. For 3<i class='v'>x</i> = 12, ask: what number times 3 makes 12?")
             + f"""<div class='puz maze'><div class='sh red'>{A.sleigh()}<span>Sleigh Ride to the North Pole</span>
<span class='sub'>Q1–7</span></div>
<div class='ptext'>Start at the <b>START</b> present. Solve its equation, then go to the present whose tag shows your
answer. Keep going until your answer is <b>20</b>, the North Pole!</div>
<div class='pathrec'>Record your path: {path}</div>
<div class='mwrap'><div class='mgrid'>{grid}</div>{pole}</div></div>"""
             + mixed_bag(C.L2P1_MIX, 78))
    return page(inner, foot(2, "1–10"), 4)


def l2p2():
    left = (exh("EXAMPLE")
            + line(m("x/2 = 5"), "(this means <i class='v'>x</i> ÷ 2 = 5)")
            + line(m("x = 5 * 2"), "(undo ÷ 2: multiply by 2)")
            + line("<b>" + m("x = 10") + "</b>", "", "Check: 10 ÷ 2 = 5 ✓"))
    right = (exh("KEY WORDS")
             + "<table class='kw'><tr><td>plus, more than</td><td>→ +</td><td>times, lots of</td><td>→ ×</td></tr>"
             + "<tr><td>minus, take away</td><td>→ −</td><td>shared, divided by</td><td>→ ÷</td></tr>"
             + "<tr><td>is, equals, gets</td><td>→ =</td><td>a number</td><td>→ <i class='v'>n</i></td></tr></table>")
    ern = []
    for q, eq, lines, _ in C.ERNIE:
        work = "".join(f"<div>{m(l)}</div>" for l in lines)
        ern.append(f"<div class='ecard'><div class='ework'><span class='qn'>{q}</span><div><div class='eq'>{m(eq)}"
                   f"</div>{work}</div></div><div class='emark'><div>Right ✓ or wrong ✗? "
                   f"<span class='ln' style='width:12mm'></span></div><div>Correct answer: "
                   f"<span class='ln' style='width:14mm'></span></div></div></div>")
    eqc = "".join(eq_card(n, eq) for n, eq, _ in C.L2P2_EQ)
    words = "".join(
        f"<div class='qc words'><div class='wtxt'><span class='qn'>{n}</span>{txt}</div>"
        f"<div class='al2'>Equation: <span class='ln' style='width:20mm'></span> "
        f"<i class='v'>{v}</i> = <span class='ln' style='width:12mm'></span></div></div>"
        for n, txt, eq, a, v in C.L2P2_WORDS)
    inner = (lesson_head(2, 2, "Equations with ÷, and words", "Undo ÷ by multiplying.",
                         "Easy → Medium")
             + howto("How to solve an equation with ÷", left, right)
             + f"""<div class='puz'><div class='sh red'>{A.elf_hat()}<span>Elf Ernie’s Homework</span>
<span class='sub'>Ernie rushed his homework before the holidays. Mark each one. Fix any mistakes.</span></div>
<div class='grid g3' style='height:40mm'>{''.join(ern)}</div></div>"""
             + f"<div class='sh'>{A.tree_icon()}<span>Elf Equation Workshop</span>"
               f"<span class='sub'>Q14–15: solve. Q16–17: write an equation, then solve it.</span></div>"
             + f"<div class='grid gw' style='height:57mm'>{eqc}{words}</div>"
             + mixed_bag(C.L2P2_MIX, 78))
    return page(inner, foot(2, "11–20"), 5)


def l3p1():
    vx = "<i class='v'>x</i>"
    left = (exh("EXAMPLE")
            + line(m("2*x + 1 = 7"))
            + line(m("2*x = 7 - 1 = 6"), "(step 1: undo + 1)")
            + line(m("x = 6 ÷ 2 = 3"), "(step 2: undo × 2)")
            + line("", "", "Check: 2 × 3 + 1 = 7 ✓"))
    right = (exh("BACKTRACKING")
             + f"<div class='frow'><span class='fl'>Build</span><span class='fb'>{vx}</span><span class='fa'>→ <b>× 2"
               f"</b></span><span class='fb'>2{vx}</span><span class='fa'>→ <b>+ 1</b></span><span class='fb'>7</span></div>"
             + "<div class='frow'><span class='fl'>Undo</span><span class='fb'>7</span><span class='fa'>→ <b>− 1</b>"
               "</span><span class='fb'>6</span><span class='fa'>→ <b>÷ 2</b></span><span class='fb'>3</span></div>"
             + line(f"So {vx} = 3. Undo the <b>last</b> step <b>first</b>!"))
    cards = []
    for n, eq, a, sc in C.L3P1_EQ:
        body = flow_rows(eq, sc) if sc != "none" else ""
        cards.append(f"<div class='qc {sc}'><div class='qtop'><span class='qn'>{n}</span><span class='eq'>{m(eq)}"
                     f"</span></div>{body}{ansline(pron(eq))}</div>")
    inner = (lesson_head(3, 1, "Two-step equations", "Undo the + or − first, then undo the × or ÷.", "Medium")
             + howto("Two steps: undo in reverse order", left, right)
             + f"<div class='sh'>{A.tree_icon()}<span>Elf Equation Workshop</span><span class='sub'>Q1–4: fill in "
               f"the boxes to backtrack. Q5–7: on your own!</span></div>"
             + f"<div class='grid g2' style='height:37mm'>{''.join(cards[:2])}</div>"
             + f"<div class='grid g2' style='height:37mm'>{''.join(cards[2:4])}</div>"
             + f"<div class='grid g3' style='height:36mm'>{''.join(cards[4:])}</div>"
             + mixed_bag(C.L3P1_MIX, 68))
    return page(inner, foot(3, "1–10"), 6)


def l3p2():
    left = (exh("RIDDLE")
            + line("Rudolph thinks of a number. He doubles it and adds 3. He gets 11.")
            + line(m("2*n + 3 = 11"))
            + line(m("2*n = 8"), "(undo + 3)", "")
            + line("<b>" + m("n = 4") + "</b>", "(undo × 2)"))
    right = (exh("STORY")
             + line("Pizzas cost $10 each, plus $5 delivery. The total is $35. How many pizzas?")
             + line(m("10*p + 5 = 35"))
             + line(m("10*p = 30"), "(undo + 5)")
             + line("<b>" + m("p = 3") + "</b>", "(undo × 10)", "3 pizzas"))
    row = "".join(eq_card(n, eq) for n, eq, _ in C.L3P2_EQ)
    words = "".join(
        f"<div class='qc words'><div class='wtxt'><span class='qn'>{n}</span>{txt}</div>"
        f"<div class='al2'>Equation: <span class='ln' style='width:18mm'></span> "
        f"<i class='v'>{v}</i> = <span class='ln' style='width:10mm'></span></div></div>"
        for n, txt, eq, a, v in C.L3P2_WORDS)
    inner = (lesson_head(3, 2, "Riddles and stories",
                         "Write a two-step equation, then backtrack.", "Medium")
             + howto("From words to an equation", left, right)
             + f"<div class='sh'>{A.tree_icon()}<span>Elf Equation Workshop</span>"
               f"<span class='sub'>Solve each equation.</span></div>"
             + f"<div class='grid g4' style='height:31mm'>{row}</div>"
             + f"""<div class='puz'><div class='sh red'>{A.reindeer()}<span>Reindeer Riddles and a beach story</span>
<span class='sub'>Write an equation using the letter shown, then solve it.</span></div>
<div class='grid g3' style='height:38mm'>{words}</div></div>"""
             + code_puzzle(C.CODE2, "Q11–16")
             + mixed_bag(C.L3P2_MIX, 57))
    return page(inner, foot(3, "11–20"), 7)


def answers_page():
    def eqa(lesson, n, eq):
        return f"<span class='an'>{n}</span>{m(pron(eq) + ' = ' + str(ANS[(lesson, n)]))}"

    def mix(items):
        return [f"<span class='an'>{it['n']}</span>{it['show']}" for it in items]

    def grid(items):
        return "<div class='agrid'>" + "".join(f"<div>{x}</div>" for x in items) + "</div>"

    l1a = [eqa(1, n, eq) for n, eq, _ in C.L1P1_EQ] + mix(C.L1P1_MIX)
    l1b = [eqa(1, n, eq) for n, eq, _ in C.L1P2_EQ] + mix(C.L1P2_MIX)
    l2a = [f"<span class='an'>{q}</span>{m('x = ' + str(ANS[(2, q)]))}"
           + (" <span class='sm'>(START)</span>" if tag == "START" else f" <span class='sm'>(tag {tag})</span>")
           for q, tag, eq, a, r, c in C.MAZE["nodes"]] + mix(C.L2P1_MIX)
    l2b = []
    for q, eq, lines, ernie in C.ERNIE:
        right, sol = check.ERNIE_RESULT[q]
        l2b.append(f"<span class='an'>{q}</span>" + ("✓ right" if right else f"✗ wrong: {m(pron(eq) + ' = ' + str(sol))}"))
    l2b += [eqa(2, n, eq) for n, eq, _ in C.L2P2_EQ]
    l2b += [f"<span class='an'>{n}</span>{m(eq)}, {m(v + ' = ' + str(ANS[(2, n)]))}"
            for n, txt, eq, a, v in C.L2P2_WORDS]
    l2b += mix(C.L2P2_MIX)
    l3a = [eqa(3, n, eq) for n, eq, _, _ in C.L3P1_EQ] + mix(C.L3P1_MIX)
    l3b = [eqa(3, n, eq) for n, eq, _ in C.L3P2_EQ]
    l3b += [f"<span class='an'>{n}</span>{m(eq)}, {m(v + ' = ' + str(ANS[(3, n)]))}"
            for n, txt, eq, a, v in C.L3P2_WORDS]
    l3b += mix(C.L3P2_MIX)
    tree = ", ".join(str(x) for x in sorted(ANS[(1, n)] for n, *_ in C.L1P1_EQ))
    boxes = "".join(f"<div class='bt'>Q{n}: " + " → ".join(x.replace(' ', '') for x in check.BACKTRACK[n]) + "</div>"
                    for n, eq, a, sc in C.L3P1_EQ if sc != "none")
    path = " → ".join(check.MAZE_PATH)

    def block(lesson, title_a, items_a, extra_a, title_b, items_b, extra_b, colour):
        return (f"<div class='ablock' style='border-color:{colour}'><div class='acol'><div class='aht' style='color:{colour}'>"
                f"Lesson {lesson} · Page 1</div>{grid(items_a)}<div class='aex'>{extra_a}</div></div>"
                f"<div class='acol'><div class='aht' style='color:{colour}'>Lesson {lesson} · Page 2</div>{grid(items_b)}"
                f"<div class='aex'>{extra_b}</div></div></div>")

    inner = (f"<div class='ahead'><h1>Answers</h1><div class='asub'>Check your work. If your answer is different, "
             f"find your mistake before moving on. Fractions can be in simplest form or not, and equations can be "
             f"written another correct way (for example <span class='m'><i class='v'>n</i> ÷ 4 = 6</span>).</div></div>"
             + block(1, "", l1a, f"<b>Tree:</b> colour {tree}", "", l1b,
                     f"<b>Code:</b> {C.CODE1['riddle']} <b>{C.CODE1['word']}</b>", "#C62828")
             + block(2, "", l2a, f"<b>Sleigh path:</b> {path} (North Pole)", "", l2b, "", "#2E7D32")
             + block(3, "", l3a, f"<b>Undo boxes for Q1–4:</b>{boxes}", "", l3b,
                     f"<b>Code:</b> {C.CODE2['riddle']} <b>{C.CODE2['word']}</b>", "#1E88E5")
             + f"<div class='merry'>{A.star(26)}<div><div class='mt'>Merry Christmas!</div>"
               f"<div class='ms'>Have a safe and happy summer holiday.</div></div>{A.star(26)}</div>"
             f"<div class='tnote'>Teacher note: the lessons build from Easy (Lesson 1) to Medium (Lesson 3). "
             f"To keep the answers back, print pages 1–7 only.</div>")
    return page(inner, f"{C.BOOKLET} · Answers", 8, "answers")


CSS = (HERE / "style.css").read_text(encoding="utf-8")


SVG_BLOCK = re.compile(r"(<svg\b.*?</svg>)", re.S)


def symbols(doc):
    """Print tick and cross marks in a font that has them. Drawings are skipped:
    SVG text sets its own font, and an HTML span inside an SVG makes the browser
    close the drawing early and print the mark below it."""
    parts = SVG_BLOCK.split(doc)
    for i in range(0, len(parts), 2):          # even parts are outside <svg> blocks
        for ch in "✓✗✔":
            parts[i] = parts[i].replace(ch, f"<span class='sym'>{ch}</span>")
    doc = "".join(parts)
    for block in SVG_BLOCK.findall(doc):
        assert "<svg" not in block[4:], "nested <svg> would confuse the symbol pass"
        assert not re.search(r"<(span|div|b|i|br|p)\b", block), "HTML tag inside an SVG drawing"
    return doc


def build():
    pages = [cover(), l1p1(), l1p2(), l2p1(), l2p2(), l3p1(), l3p2(), answers_page()]
    assert len(pages) == TOTAL_PAGES
    doc = (f"<!DOCTYPE html><html lang='en-AU'><head><meta charset='utf-8'><title>Year 10 Christmas Revision</title>"
           f"<style>{CSS}</style></head><body>{symbols(''.join(pages))}</body></html>")
    out = HERE / f"{C.FILE_STEM}.html"
    out.write_text(doc, encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    build()
