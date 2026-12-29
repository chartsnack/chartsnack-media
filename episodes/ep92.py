import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("92", "age_on_planets", dict(
    hook=[(460, "You're 30 on Earth.", 92, WHITE, True), (600, "How old are you", 84, WHITE, True), (740, "on other", 84, WHITE, True), (880, "PLANETS?", 124, Y1, True)], pulse=3,
    steps=[dict(title="MERCURY", col=Y1, sub="1 year = 88 Earth days", big=lambda p: f"{124 * p:.0f} years old",
                bars=[("Earth", "30", 0.24, DGREY, False), ("Mercury", "124 years old", 1.0, Y1, True)], reveal="124 YEARS OLD.", reveal_sub="Happy birthday every 3 months."),
           dict(title="MARS", col=Y2, sub="1 year = 687 Earth days", big=lambda p: f"{15.9 * p:.1f} years old",
                bars=[("Earth", "30", 1.0, DGREY, False), ("Mars", "15.9 years old", 0.53, Y2, True)], reveal="NOT EVEN 16.", reveal_sub="A teenager again."),
           dict(title="NEPTUNE", col=Y3, sub="1 year = 165 Earth years", big=lambda p: f"{0.18 * p:.2f} years old",
                bars=[("Earth", "30", 1.0, DGREY, False), ("Neptune", "0.18 years", 0.02, Y3, True)], reveal="0.18 YEARS.", reveal_sub="You'll never have a Neptune birthday.")],
    recap=("Age 30 on Earth =", [("MERCURY", "124", Y1), ("MARS", "15.9", Y2), ("NEPTUNE", "0.18", Y3)], 64),
    teaser="$1 = 1 millimeter. How far is $1 trillion?",
    yt_vo=["You're thirty on Earth. How old are you on other planets?",
           "Mercury circles the Sun in eighty eight days. You'd be one hundred twenty four years old.",
           "A year on Mars lasts six hundred eighty seven days. You'd be not even sixteen.",
           "Neptune needs one hundred sixty five Earth years for one orbit. You'd be zero point one eight years old. No human will ever live to see a Neptune birthday.",
           "Same life, very different birthdays.",
           "Next: if one dollar is one millimeter, how far is a trillion?"],
    tt_vo=["You're thirty. How old on other planets?", "Mercury: one hundred twenty four.", "Mars: not even sixteen.", "Neptune: not even one."]))
