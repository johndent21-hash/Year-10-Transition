# -*- coding: utf-8 -*-
"""Every question in the Year 10 Transition "Merry Maths-mas!" booklet.

Equations are stored in plain ASCII ("2*x + 1 = 9", "x/2 = 7") so that
check.py can solve each one with sympy, and build.py prints exactly the
equation that was checked. Mixed Bag items carry a `calc` expression that
check.py evaluates independently of the printed answer.
"""

BOOKLET = "Year 10 Christmas Revision"
FILE_STEM = "Yr10_Transition_Christmas_Revision_Booklet_Equations"

OUTCOMES_FOCUS = "MA4-EQU-C-01"
OUTCOMES_MIXED = ["MA5-FIN-C-01", "MA4-FRC-C-01", "MA4-LEN-C-01", "MA4-ARE-C-01",
                  "MA4-DAT-C-02", "MA4-PRO-C-01", "MA4-ALG-C-01"]

# ---------------------------------------------------------------- Lesson 1 ---
# Page 1: one-step equations with +.  (number, equation, answer)
L1P1_EQ = [
    (1, "x + 3 = 8", 5),
    (2, "x + 5 = 9", 4),
    (3, "a + 4 = 12", 8),
    (4, "m + 10 = 13", 3),
    (5, "6 + k = 15", 9),
    (6, "y + 20 = 30", 10),
    (7, "p + 9 = 16", 7),
]
# Deck the Tree: the 7 answers plus 7 decoys (each decoy is what you get by
# adding instead of taking away, e.g. x + 3 = 8 -> 11).
TREE_DECOYS = [11, 14, 16, 23, 21, 50, 25]
TREE_ORDER = [7, 23, 3, 14, 9, 50, 5, 16, 10, 25, 4, 21, 8, 11]   # top to bottom

L1P1_MIX = [
    dict(n=8, tag="MONEY",
         text="Jess earns <b>$20 per hour</b> at the surf club kiosk. "
              "How much does she earn for <b>3 hours</b>?",
         calc="20 * 3", ans=60, show="$60", pre="$", post=""),
    dict(n=9, tag="MEASUREMENT",
         text="A Christmas card is a rectangle 10 cm long and 6 cm wide. Find its perimeter.",
         calc="10 + 6 + 10 + 6", ans=32, show="32 cm", pre="", post="cm",
         fig=("rect", "10 cm", "6 cm", 10, 6)),
    dict(n=10, tag="STATISTICS",
         text="Five friends ate 3, 5, 5, 6 and 8 prawns at Christmas lunch. "
              "Find the <b>mode</b>.",
         calc="statistics.mode([3, 5, 5, 6, 8])", ans=5, show="5 prawns", pre="", post="prawns"),
]

# Page 2: one-step equations with - (Q17 mixes in a + equation).
L1P2_EQ = [
    (11, "x - 2 = 5", 7),
    (12, "x - 4 = 6", 10),
    (13, "y - 5 = 3", 8),
    (14, "m - 10 = 10", 20),
    (15, "a - 7 = 5", 12),
    (16, "n - 6 = 9", 15),
    (17, "x + 8 = 13", 5),
]
# Christmas Cracker Code. Boxes name the question whose answer gives the letter.
CODE1 = dict(
    riddle="What do you call a snowman in an Aussie summer?",
    word="A PUDDLE",
    boxes=[17, " ", 13, 11, 16, 16, 12, 14],
    # answers to Q11-17 used in the code, plus decoys from doing the wrong
    # operation (x - 2 = 5 -> 3, x - 4 = 6 -> 2, m - 10 = 10 -> 0, x + 8 = 13 -> 21)
    key={0: "O", 2: "S", 3: "N", 5: "A", 7: "U", 8: "P", 10: "L", 15: "D", 20: "E", 21: "R"},
)
L1P2_MIX = [
    dict(n=18, tag="PERCENTAGES",
         text="A $30 beach towel is <b>half price</b> in the Boxing Day sale. "
              "What is the sale price?",
         calc="30 * 50 / 100", ans=15, show="$15", pre="$", post=""),
    dict(n=19, tag="PROBABILITY",
         text="A bag has 3 red baubles and 2 gold baubles. One is taken out without "
              "looking. Find P(red).",
         calc="Fraction(3, 3 + 2)", ans="3/5", show="3/5 (or 0.6 or 60%)", pre="P(red) =", post="",
         fig=("bag", 3, 2)),
    dict(n=20, tag="MEASUREMENT",
         text="A picnic rug is a rectangle 4 m long and 3 m wide. Find its area.",
         calc="4 * 3", ans=12, show="12 m²", pre="", post="m²",
         fig=("rect", "4 m", "3 m", 4, 3)),
]

# ---------------------------------------------------------------- Lesson 2 ---
# Page 1: Sleigh Ride maze, one-step equations with x.
# Q1 is the START present; each answer is the tag of the next present.
MAZE = dict(
    nodes=[  # (question, tag, equation, answer, grid row, grid col)
        (1, "START", "2*x = 8", 4, 0, 1),
        (2, 4, "3*x = 21", 7, 1, 2),
        (3, 7, "5*x = 30", 6, 0, 0),
        (4, 6, "4*x = 36", 9, 0, 2),
        (5, 9, "10*x = 50", 5, 1, 1),
        (6, 5, "2*x = 16", 8, 2, 0),
        (7, 8, "3*x = 60", 20, 2, 2),
    ],
    # wrong chimneys: 16 = 2 x 8 (multiplied instead of dividing), 18 = 21 - 3
    oops=[(16, 1, 0), (18, 2, 1)],
    finish=20,
)
L2P1_MIX = [
    dict(n=8, tag="MONEY",
         text="Sam earns $15 per hour at the bakery. On Christmas Day his boss pays "
              "<b>double time</b>: 2 × $15 = $30 per hour. How much does he earn for "
              "<b>4 hours</b> on Christmas Day?",
         calc="2 * 15 * 4", ans=120, show="$120", pre="$", post=""),
    dict(n=9, tag="STATISTICS",
         text="Christmas Day temperatures in Kingscliff over four years were "
              "26 °C, 29 °C, 31 °C and 28 °C. Find the <b>range</b>.",
         calc="max([26, 29, 31, 28]) - min([26, 29, 31, 28])", ans=5, show="5 °C",
         pre="", post="°C"),
    dict(n=10, tag="ALGEBRA",
         text="Find the value of <span class='m'>3<i class='v'>a</i> + 2</span> "
              "when <span class='m'><i class='v'>a</i> = 4</span>.",
         calc="3 * 4 + 2", ans=14, show="14", pre="", post=""),
]

# Page 2: dividing equations, Elf Ernie's homework, word problems.
ERNIE = [  # (question, equation, Ernie's two lines of working, Ernie's answer)
    (11, "4*x = 20", ["x = 20 ÷ 4", "x = 5"], 5),
    (12, "x/2 = 8", ["x = 8 ÷ 2", "x = 4"], 4),
    (13, "x + 7 = 10", ["x = 10 + 7", "x = 17"], 17),
]
L2P2_EQ = [
    (14, "x/2 = 7", 14),
    (15, "x/3 = 5", 15),
]
L2P2_WORDS = [  # (question, words, equation, answer, letter)
    (16, "I think of a number and multiply it by 5. The answer is 40. "
         "Let <i class='v'>n</i> be the number.", "5*n = 40", 8, "n"),
    (17, "Santa shares some lollies equally between 4 elves. Each elf gets 6 lollies. "
         "How many lollies were there? Let <i class='v'>n</i> be the number of lollies.",
     "n/4 = 6", 24, "n"),
]
L2P2_MIX = [
    dict(n=18, tag="PERCENTAGES",
         text="An $80 cricket bat is <b>10% off</b> in the Boxing Day sale. "
              "How much do you save?",
         calc="80 * 10 / 100", ans=8, show="$8", pre="$", post=""),
    dict(n=19, tag="STATISTICS",
         text="Three cousins got 4, 6 and 8 presents. Find the <b>mean</b>.",
         calc="statistics.mean([4, 6, 8])", ans=6, show="6 presents", pre="", post="presents"),
    dict(n=20, tag="MEASUREMENT",
         text="A square pool cover has sides of 4 m. Find its area.",
         calc="4 * 4", ans=16, show="16 m²", pre="", post="m²",
         fig=("square", "4 m")),
]

# ---------------------------------------------------------------- Lesson 3 ---
# Page 1: two-step equations with a fading backtracking scaffold.
# scaffold: "full" = operations printed, "ops" = student writes operations too,
# "none" = open working space.
L3P1_EQ = [
    (1, "2*x + 1 = 9", 4, "full"),
    (2, "3*x + 2 = 17", 5, "full"),
    (3, "5*x + 3 = 13", 2, "ops"),
    (4, "2*x - 3 = 9", 6, "ops"),
    (5, "10*x + 4 = 74", 7, "none"),
    (6, "4*x - 2 = 10", 3, "none"),
    (7, "3*x + 5 = 29", 8, "none"),
]
L3P1_MIX = [
    dict(n=8, tag="PERCENTAGES",
         text="A pool cleaner charges <b>$60 plus 10% GST</b>. Find the total charge.",
         calc="60 + 60 * 10 / 100", ans=66, show="$66", pre="$", post=""),
    dict(n=9, tag="PROBABILITY",
         text="This Christmas spinner has 4 equal parts. Find P(red).",
         calc="Fraction(2, 4)", ans="1/2", show="2/4 = 1/2 (or 0.5 or 50%)",
         pre="P(red) =", post="", fig=("spinner", ["red", "green", "red", "gold"])),
    dict(n=10, tag="STATISTICS",
         text="Five students got 3, 7, 4, 9 and 5 Christmas cards. Find the <b>median</b>.",
         calc="statistics.median([3, 7, 4, 9, 5])", ans=5, show="5 cards", pre="", post="cards"),
]

# Page 2: two-step equations, riddles, a story and the final code.
L3P2_EQ = [
    (11, "2*x + 5 = 11", 3),
    (12, "3*x - 1 = 11", 4),
    (13, "5*x + 5 = 30", 5),
    (14, "2*x + 7 = 27", 10),
]
L3P2_WORDS = [  # (question, words, equation, answer, letter)
    (15, "Dasher thinks of a number. She doubles it and adds 1. She gets 13. "
         "Let <i class='v'>n</i> be the number.",
     "2*n + 1 = 13", 6, "n"),
    (16, "Comet thinks of a number. He multiplies it by 3 and takes away 2. He gets 19. "
         "Let <i class='v'>n</i> be the number.",
     "3*n - 2 = 19", 7, "n"),
    (17, "Beach umbrella hire costs $5 per hour, plus $10 for two chairs. Lisa pays $30 "
         "in total. How many hours did she hire the umbrella? Let <i class='v'>h</i> be "
         "the number of hours.", "5*h + 10 = 30", 4, "h"),
]
CODE2 = dict(
    riddle="Who delivers presents to baby sharks at Christmas?",
    word="SANTA JAWS",
    boxes=[14, 11, 15, 13, 11, " ", 16, 11, 12, 14],
    # decoys are common slips: (11 + 5) / 2 = 8, 11 + 1 = 12 (forgot to divide),
    # (27 + 7) / 2 = 17, and 2
    key={2: "K", 3: "A", 4: "W", 5: "T", 6: "N", 7: "J", 8: "E", 10: "S", 12: "R", 17: "O"},
)
L3P2_MIX = [
    dict(n=18, tag="MEASUREMENT",
         text="A triangle flag has a base of 20 cm and a height of 30 cm. Find its area. "
              "Use <span class='m'><i class='v'>A</i> = ½ × <i class='v'>b</i> × "
              "<i class='v'>h</i></span>.",
         calc="Fraction(1, 2) * 20 * 30", ans=300, show="300 cm²", pre="", post="cm²",
         fig=("flag", "20 cm", "30 cm")),
    dict(n=19, tag="MONEY",
         text="Elf Ernie is paid <b>$2 for each present</b> he wraps. He wraps 25 presents. "
              "How much is he paid?",
         calc="2 * 25", ans=50, show="$50", pre="$", post=""),
    dict(n=20, tag="PERCENTAGES",
         text="A $50 pair of thongs is <b>20% off</b>. What is the sale price?",
         calc="50 - 50 * 20 / 100", ans=40, show="$40", pre="$", post=""),
]
