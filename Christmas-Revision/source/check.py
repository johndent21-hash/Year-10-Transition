# -*- coding: utf-8 -*-
"""Independent check of every question, puzzle and answer in content.py.

Run:  python3 check.py      (exits with an error if anything is wrong)

- Equations are solved with sympy, not taken from the stored answers.
- Mixed Bag answers are recalculated from each question's numbers.
- The tree, the maze and both cracker codes are rebuilt from the solved answers.
"""
import statistics
import sys
from fractions import Fraction

import sympy as sp
from sympy.parsing.sympy_parser import parse_expr

import content as C

problems = []
log = []


def fail(msg):
    problems.append(msg)


def solve(eq):
    """Solve an ASCII equation like '2*x + 1 = 9'. Returns (var, solution, a, b)
    where the left side is a*var + b."""
    lhs_s, rhs_s = eq.split("=")
    lhs, rhs = parse_expr(lhs_s), parse_expr(rhs_s)
    syms = sorted((lhs - rhs).free_symbols, key=str)
    if len(syms) != 1:
        fail(f"{eq}: expected exactly one pronumeral, found {syms}")
        return None, None, None, None
    v = syms[0]
    if rhs.free_symbols:
        fail(f"{eq}: pronumeral should be on the left only")
    sols = sp.solve(sp.Eq(lhs, rhs), v)
    if len(sols) != 1:
        fail(f"{eq}: expected exactly one solution, got {sols}")
        return v, None, None, None
    poly = sp.Poly(lhs, v)
    if poly.degree() != 1:
        fail(f"{eq}: not linear")
    a = poly.coeff_monomial(v)
    b = poly.coeff_monomial(1)
    return v, sols[0], a, b


def steps(a, b):
    """Number of inverse operations needed to solve a*v + b = c."""
    return (1 if a != 1 else 0) + (1 if b != 0 else 0)


def check_equation(label, eq, stored, want_steps):
    v, s, a, b = solve(eq)
    if s is None:
        return None
    if s != stored:
        fail(f"{label} {eq}: solved x = {s}, but the booklet prints {stored}")
    if not (s.is_integer and s > 0):
        fail(f"{label} {eq}: answer {s} is not a positive whole number")
    n = steps(a, b)
    if n != want_steps:
        fail(f"{label} {eq}: needs {n} step(s), expected {want_steps}")
    log.append(f"  {label:<10} {eq:<16} -> {v} = {s}   ({n} step{'s' if n > 1 else ''})")
    return int(s)


def as_fraction(x):
    if isinstance(x, str):
        return Fraction(x)
    return Fraction(x)


def check_mixed(label, item):
    got = eval(item["calc"], {"statistics": statistics, "Fraction": Fraction,
                              "max": max, "min": min})
    if as_fraction(got) != as_fraction(item["ans"]):
        fail(f"{label} Q{item['n']}: calculation gives {got}, booklet prints {item['ans']}")
    shown = item["show"]
    first = shown.split()[0].replace("$", "")
    if "/" in first:
        if as_fraction(first.split("=")[-1]) != as_fraction(item["ans"]):
            fail(f"{label} Q{item['n']}: answer text '{shown}' does not match {item['ans']}")
    elif Fraction(first) != as_fraction(item["ans"]):
        fail(f"{label} Q{item['n']}: answer text '{shown}' does not match {item['ans']}")
    log.append(f"  {label:<10} Q{item['n']:<3} {item['tag']:<12} {item['calc']:<44} = {got}  -> {shown}")


answers = {}   # (lesson, question) -> answer

# ---- Lesson 1 page 1
log.append("Lesson 1 page 1 (one step, +)")
for n, eq, a in C.L1P1_EQ:
    answers[(1, n)] = check_equation(f"L1 Q{n}", eq, a, 1)
    if "+" not in eq:
        fail(f"L1 Q{n}: page 1 is the + page")
for item in C.L1P1_MIX:
    check_mixed("L1", item)
tree_answers = [answers[(1, n)] for n, _, _ in C.L1P1_EQ]
if len(set(tree_answers)) != 7:
    fail("Deck the Tree: answers to Q1-7 must all be different")
if set(C.TREE_DECOYS) & set(tree_answers):
    fail("Deck the Tree: a decoy equals a correct answer")
add_errors = []
for n, eq, a in C.L1P1_EQ:
    lhs, rhs = eq.split("=")
    const = sum(int(t) for t in lhs.replace("+", " ").split() if t.isdigit())
    add_errors.append(const + int(rhs))
if sorted(add_errors) != sorted(C.TREE_DECOYS):
    fail(f"Deck the Tree: decoys {sorted(C.TREE_DECOYS)} are not the add-instead errors {sorted(add_errors)}")
if sorted(C.TREE_ORDER) != sorted(tree_answers + C.TREE_DECOYS) or len(C.TREE_ORDER) != 14:
    fail("Deck the Tree: bauble list must be the 7 answers + 7 decoys, once each")
log.append(f"  Tree: colour {sorted(tree_answers)}; decoys {sorted(C.TREE_DECOYS)} (14 baubles, exactly 7 coloured)")


def check_code(lesson, code, eqs):
    nums = {n for n, *_ in eqs}
    word = ""
    for b in code["boxes"]:
        if b == " ":
            word += " "
            continue
        if b not in nums:
            fail(f"Code L{lesson}: box uses Q{b}, which is not on this page")
            continue
        ans = answers[(lesson, b)]
        if ans not in code["key"]:
            fail(f"Code L{lesson}: answer {ans} to Q{b} is not in the key")
            continue
        word += code["key"][ans]
    if word != code["word"]:
        fail(f"Code L{lesson}: decodes to '{word}', expected '{code['word']}'")
    letters = list(code["key"].values())
    used = {answers[(lesson, b)] for b in code["boxes"] if b != " "}
    # a correct answer must not share its letter with any other key entry
    for ans in used:
        if letters.count(code["key"][ans]) != 1:
            fail(f"Code L{lesson}: letter {code['key'][ans]} appears twice in the key")
    log.append(f"  Code: '{code['riddle']}' -> {word}  (key has {len(code['key'])} entries, "
               f"{len(code['key']) - len(used)} decoys)")


# ---- Lesson 1 page 2
log.append("Lesson 1 page 2 (one step, - and one +)")
for n, eq, a in C.L1P2_EQ:
    answers[(1, n)] = check_equation(f"L1 Q{n}", eq, a, 1)
for item in C.L1P2_MIX:
    check_mixed("L1", item)
check_code(1, C.CODE1, C.L1P2_EQ)

# ---- Lesson 2 page 1: maze
log.append("Lesson 2 page 1 (one step, x): Sleigh Ride maze")
tags = {}
for q, tag, eq, a, r, c in C.MAZE["nodes"]:
    answers[(2, q)] = check_equation(f"L2 Q{q}", eq, a, 1)
    if "*" not in eq:
        fail(f"L2 Q{q}: maze equations should be multiplying equations")
    tags[tag] = (q, answers[(2, q)])
cells = [(r, c) for *_, r, c in C.MAZE["nodes"]] + [(r, c) for _, r, c in C.MAZE["oops"]]
if len(set(cells)) != 9:
    fail("Maze: two boxes share a grid cell")
oops_tags = [t for t, _, _ in C.MAZE["oops"]]
all_tags = list(tags) + oops_tags + [C.MAZE["finish"]]
if len(set(map(str, all_tags))) != len(all_tags):
    fail("Maze: tags are not all different")
correct = {a for _, a in tags.values()}
if set(oops_tags) & correct:
    fail("Maze: an Oops tag equals a correct answer")
path, here, seen = ["START"], "START", set()
while True:
    q, a = tags[here]
    if q in seen:
        fail("Maze: path loops")
        break
    seen.add(q)
    if a == C.MAZE["finish"]:
        path.append(str(a))
        break
    if a not in tags:
        fail(f"Maze: answer {a} to Q{q} has no present")
        break
    path.append(str(a))
    here = a
if seen != set(range(1, 8)):
    fail(f"Maze: path visits {sorted(seen)}, should visit all of Q1-7")
order = [q for q, *_ in C.MAZE["nodes"]]
if order != list(range(1, 8)):
    fail("Maze: questions must be numbered in path order")
if 2 * 8 not in oops_tags or 21 - 3 not in oops_tags:
    fail("Maze: Oops tags should be the slips 2 x 8 = 16 and 21 - 3 = 18")
log.append("  Path: " + " -> ".join(path) + " (North Pole); Oops tags " + str(oops_tags))
MAZE_PATH = path
for item in C.L2P1_MIX:
    check_mixed("L2", item)

# ---- Lesson 2 page 2
log.append("Lesson 2 page 2 (Elf Ernie, dividing, words)")
ERNIE_RESULT = {}
for q, eq, lines, ernie in C.ERNIE:
    v, sol, a, b = solve(eq)
    if steps(a, b) != 1 or not (sol.is_integer and sol > 0):
        fail(f"Ernie Q{q}: should be a one-step equation with a whole-number answer")
    right = (sol == ernie)
    ERNIE_RESULT[q] = (right, int(sol))
    answers[(2, q)] = int(sol)
    # Ernie's last line must state the answer he wrote
    if not lines[-1].endswith(str(ernie)):
        fail(f"Ernie Q{q}: last line does not show his answer {ernie}")
    log.append(f"  L2 Q{q:<6} {eq:<16} Ernie: {ernie:<3} true: {sol}  -> {'RIGHT' if right else 'WRONG'}")
verdicts = [ERNIE_RESULT[q][0] for q, *_ in C.ERNIE]
if all(verdicts) or not any(verdicts):
    fail("Ernie: should have a mix of right and wrong answers")
for n, eq, a in C.L2P2_EQ:
    answers[(2, n)] = check_equation(f"L2 Q{n}", eq, a, 1)
    if "/" not in eq:
        fail(f"L2 Q{n}: should be a dividing equation")
independent = {16: Fraction(40, 5), 17: Fraction(6 * 4)}
for n, words, eq, a, letter in C.L2P2_WORDS:
    answers[(2, n)] = check_equation(f"L2 Q{n}", eq, a, 1)
    if independent[n] != a:
        fail(f"L2 Q{n}: working from the words gives {independent[n]}, booklet prints {a}")
for item in C.L2P2_MIX:
    check_mixed("L2", item)

# ---- Lesson 3 page 1
log.append("Lesson 3 page 1 (two steps, backtracking)")
BACKTRACK = {}   # what goes in the Undo boxes, worked out step by step
for n, eq, a, scaffold in C.L3P1_EQ:
    answers[(3, n)] = check_equation(f"L3 Q{n}", eq, a, 2)
    if scaffold not in ("full", "ops", "none"):
        fail(f"L3 Q{n}: unknown scaffold {scaffold}")
    v, sol, coef, const = solve(eq)
    c = parse_expr(eq.split("=")[1])
    middle = c - const                       # undo the + or - first
    last = middle / coef                     # then undo the x
    if last != sol or not middle.is_integer:
        fail(f"L3 Q{n}: backtracking gives {c} -> {middle} -> {last}, not {sol}")
    undo1 = f"− {const}" if const > 0 else f"+ {-const}"
    BACKTRACK[n] = [str(c), undo1, str(middle), f"÷ {coef}", str(last)]
    log.append(f"  L3 Q{n} undo boxes: " + " -> ".join(BACKTRACK[n]))
for item in C.L3P1_MIX:
    check_mixed("L3", item)

# ---- Lesson 3 page 2
log.append("Lesson 3 page 2 (two steps, riddles, story, final code)")
for n, eq, a in C.L3P2_EQ:
    answers[(3, n)] = check_equation(f"L3 Q{n}", eq, a, 2)
independent = {15: Fraction(13 - 1, 2), 16: Fraction(19 + 2, 3), 17: Fraction(30 - 10, 5)}
for n, words, eq, a, letter in C.L3P2_WORDS:
    answers[(3, n)] = check_equation(f"L3 Q{n}", eq, a, 2)
    if independent[n] != a:
        fail(f"L3 Q{n}: working from the words gives {independent[n]}, booklet prints {a}")
check_code(3, C.CODE2, C.L3P2_EQ + [(n, e, a) for n, _, e, a, _ in C.L3P2_WORDS])
for item in C.L3P2_MIX:
    check_mixed("L3", item)

# ---- Totals
mixed_by_lesson = {1: C.L1P1_MIX + C.L1P2_MIX, 2: C.L2P1_MIX + C.L2P2_MIX,
                   3: C.L3P1_MIX + C.L3P2_MIX}
mixed = [m for lesson in (1, 2, 3) for m in mixed_by_lesson[lesson]]
for lesson in (1, 2, 3):
    have = [q for (l, q) in answers if l == lesson] + [m["n"] for m in mixed_by_lesson[lesson]]
    if sorted(have) != list(range(1, 21)):
        fail(f"Lesson {lesson}: questions are {sorted(have)}, expected 1-20 once each")
n_eq = len(answers)
n_all = n_eq + len(mixed)
log.append(f"Totals: {n_all} questions; {n_eq} equation questions ({100 * n_eq // n_all}%), "
           f"{len(mixed)} Mixed Bag ({100 * len(mixed) // n_all}%)")
if n_all != 60:
    fail(f"Expected 60 questions, found {n_all}")

ANSWERS = answers

if __name__ == "__main__":
    print("\n".join(log))
    if problems:
        print("\nPROBLEMS:")
        print("\n".join("  - " + p for p in problems))
        sys.exit(1)
    print("\nAll checks passed.")
elif problems:
    raise SystemExit("check.py found problems:\n" + "\n".join(problems))
