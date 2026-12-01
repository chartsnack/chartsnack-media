import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("87", "letter_strings", dict(
    hook=[(460, "Every possible", 88, WHITE, True), (580, "5-LETTER WORD.", 110, Y1, True), (740, "Even the nonsense.", 80, WHITE, True), (900, "How many?", 110, Y3, True)], pulse=1,
    steps=[dict(title="3 LETTERS", col=Y1, sub="26 x 26 x 26", big=lambda p: f"{17576 * p:,.0f}",
                bars=[("3 letters", "17,576 combos", 1.0, Y1, True)], reveal="17,576.", reveal_sub="Five hours, one per second."),
           dict(title="5 LETTERS", col=Y2, sub="one per second", big=lambda p: f"{11.9 * p:.1f} million",
                bars=[("3 letters", "17,576", 0.01, DGREY, False), ("5 letters", "11.9 million = 138 days", 1.0, Y2, True)], reveal="138 DAYS.", reveal_sub="11.9 million combos."),
           dict(title="10 LETTERS", col=Y3, sub="one per second", big=lambda p: f"{4.5 * p:.1f} million years",
                bars=[("5 letters", "138 days", 0.01, DGREY, False), ("10 letters", "141 trillion = 4.5M years", 1.0, Y3, True)], reveal="4.5 MILLION YEARS.", reveal_sub="141 trillion combos.")],
    recap=("All letter combos:", [("3 LETTERS", "17,576", Y1), ("5 LETTERS", "11.9 million", Y2), ("10 LETTERS", "141 trillion", Y3)], 64),
    teaser="How many meals in a lifetime?",
    yt_vo=["Every possible five letter word, even nonsense. How many?",
           "Three letters: seventeen thousand five hundred seventy six combinations. About five hours at one per second.",
           "Five letters: eleven point nine million. Typing one per second takes one hundred thirty eight days.",
           "Ten letters: one hundred forty one trillion. That's four and a half million years of typing.",
           "And English uses only a tiny fraction of them.",
           "Next: how many meals do you eat in a lifetime?"],
    tt_vo=["Every possible five letter word.", "Three letters: seventeen thousand.", "Five letters: twelve million.", "Ten letters: a hundred forty trillion."]))
