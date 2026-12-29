import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("98", "gauss_sum", dict(
    hook=[(460, "Add up EVERY number", 88, WHITE, True), (600, "from 1 to", 84, WHITE, True), (740, "A BILLION.", 120, Y1, True), (900, "What's the total?", 84, Y3, True)], pulse=2,
    steps=[dict(title="1 TO 100", col=Y1, sub="1 + 2 + 3 + ... + 100", big=lambda p: f"{5050 * p:,.0f}",
                bars=[("1 to 100", "5,050", 1.0, Y1, True)], reveal="5,050.", reveal_sub="Pair them up: 50 pairs of 101."),
           dict(title="1 TO 1 MILLION", col=Y2, sub="same trick", big=lambda p: f"{500 * p:.0f} billion",
                bars=[("1 to 100", "5,050", 0.001, DGREY, False), ("1 to 1 million", "500 billion", 1.0, Y2, True)], reveal="500 BILLION.", reveal_sub="500,000,500,000 exactly."),
           dict(title="1 TO 1 BILLION", col=Y3, sub="same trick again", big=lambda p: f"{500 * p:.0f} quadrillion", big_size=88,
                bars=[("1 to 1 million", "500 billion", 0.001, DGREY, False), ("1 to 1 billion", "500 quadrillion", 1.0, Y3, True)], reveal="500 QUADRILLION.", reveal_sub="A 5 with 17 zeros.")],
    recap=("Add it all up:", [("1-100", "5,050", Y1), ("1-1M", "500 B", Y2), ("1-1B", "500 Q", Y3)], 64),
    teaser="Born on February 29?",
    yt_vo=["Add up every number from one to a billion. The total?",
           "One to one hundred: pair the first and last, fifty pairs of one hundred one. Five thousand fifty.",
           "One to a million, same trick: five hundred billion.",
           "One to a billion: five hundred quadrillion. A five with seventeen zeros, solved in two seconds.",
           "Math is a shortcut.",
           "Next: what if you're born on February twenty ninth?"],
    tt_vo=["Add every number up to a billion.", "Up to a hundred: five thousand fifty.", "A million: five hundred billion.", "A billion: five hundred quadrillion."]))
