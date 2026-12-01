import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("89", "mississippi", dict(
    hook=[(460, "Shuffle the letters", 84, WHITE, True), (600, "MISSISSIPPI.", 120, Y1, True), (760, "How many different", 80, WHITE, True), (880, "words?", 120, Y3, True)], pulse=1,
    steps=[dict(title="CAT", col=Y1, sub="3 different letters", big=lambda p: f"{6 * p:.0f} orders",
                bars=[("CAT", "6 orders", 1.0, Y1, True)], reveal="6 ORDERS.", reveal_sub="CAT, ACT, TAC ..."),
           dict(title="BANANA", col=Y2, sub="repeats cut it down", big=lambda p: f"{60 * p:.0f} orders",
                bars=[("CAT", "6", 0.1, DGREY, False), ("BANANA", "60 orders", 1.0, Y2, True)], reveal="60 ORDERS.", reveal_sub="Not 720."),
           dict(title="MISSISSIPPI", col=Y3, sub="11 letters, only 4 different", big=lambda p: f"{34650 * p:,.0f}",
                bars=[("MISSISSIPPI", "34,650", 0.01, Y3, True), ("11 different letters", "39,916,800", 1.0, DGREY, False)], reveal="34,650.", reveal_sub="Over 1,000 times fewer than 11 unique letters.")],
    recap=("Letter shuffles:", [("CAT", "6", Y1), ("BANANA", "60", Y2), ("MISSISSIPPI", "34,650", Y3)], 64),
    teaser="A new chart snack tomorrow",
    yt_vo=["Shuffle the letters of Mississippi. How many different words?",
           "Cat has three different letters: six orders.",
           "Banana has six letters, but repeats. Only sixty different orders, not seven hundred twenty.",
           "Mississippi: eleven letters, only four different. Thirty four thousand six hundred fifty orders. With eleven unique letters, it would be almost forty million.",
           "Repeats make it much smaller.",
           "See you at the next chart snack."],
    tt_vo=["Shuffle the letters of Mississippi.", "Cat: six orders.", "Banana: only sixty.", "Mississippi: thirty four thousand."]))
