import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("104", "full_moons", dict(
    hook=[(460, "How many", 84, WHITE, True), (580, "FULL MOONS", 116, Y1, True), (740, "will you see", 84, WHITE, True), (880, "in your life?", 104, Y3, True)], pulse=1,
    steps=[dict(title="ONE YEAR", col=Y1, sub="one every 29.5 days", big=lambda p: f"{12.4 * p:.1f} full moons",
                bars=[("One year", "12 or 13", 1.0, Y1, True)], reveal="12 OR 13.", reveal_sub="The extra one: a blue moon."),
           dict(title="30 YEARS", col=Y2, sub="29.5 days each", big=lambda p: f"{371 * p:.0f} full moons",
                bars=[("One year", "12.4", 0.033, DGREY, False), ("30 years", "371", 1.0, Y2, True)], reveal="371.", reveal_sub="Seen how many?"),
           dict(title="80 YEARS", col=Y3, sub="a whole life", big=lambda p: f"{990 * p:.0f} full moons",
                bars=[("30 years", "371", 0.37, DGREY, False), ("80 years", "about 990", 1.0, Y3, True)], reveal="UNDER 1,000.", reveal_sub="Go look at the next one.")],
    recap=("Full moons:", [("1 YEAR", "12-13", Y1), ("30 YEARS", "371", Y2), ("80 YEARS", "~990", Y3)], 64),
    teaser="$1 for every cell in you?",
    yt_vo=["How many full moons will you see in your life?",
           "A full moon comes every twenty nine and a half days. Twelve or thirteen a year.",
           "By thirty, about three hundred seventy one full moons have passed.",
           "In an eighty year life: about nine hundred ninety. Fewer than a thousand full moons, ever.",
           "Go look at the next one.",
           "Next: what if you got a dollar for every cell in your body?"],
    tt_vo=["How many full moons in your life?", "A year: twelve or thirteen.", "Thirty years: three hundred seventy.", "A whole life: under a thousand."]))
