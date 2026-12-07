# Merry Maths-mas! – Year 10 Transition Christmas revision

`Yr10_Transition_Christmas_Revision_Booklet_Equations.pdf` is a simpler, shorter
version of the Year 9 "Merry Maths-mas!" booklet, written for the Year 10
Transition class: 3 lessons, 8 A4 pages, 60 questions (answers on page 8).

| Lesson | Pages | Content | Level |
|---|---|---|---|
| 1 | 2–3 | One-step equations with + and −; Deck the Tree; Cracker Code | Easy |
| 2 | 4–5 | One-step equations with × and ÷; Sleigh Ride maze; Elf Ernie's homework; simple word problems | Easy → Medium |
| 3 | 6–7 | Two-step equations with a fading backtracking scaffold; riddles; Cracker Code | Medium |

About 70% of the questions are equations (MA4-EQU-C-01). The rest is "Santa's Mixed
Bag" revision: MA5-FIN-C-01, MA4-FRC-C-01, MA4-LEN-C-01, MA4-ARE-C-01,
MA4-DAT-C-02, MA4-PRO-C-01 and MA4-ALG-C-01 (NSW Mathematics K–10 Syllabus, 2022).
Working mathematically: MAO-WM-01.

## Rebuilding

Every question lives in `source/content.py`. To change a question, edit it there and rebuild:

```bash
cd source
python3 check.py        # solves every equation and recalculates every answer and puzzle
python3 build.py        # writes the HTML (it runs the checks first and stops if one fails)
node print.js           # prints the PDF; add --png DIR to save page images
```

`python3 make_lights.py` is only needed if you change the fairy lights in `art.py`.

Needs Python 3 with sympy (and Pillow for `make_lights.py`), and Node with Playwright and Chromium.
