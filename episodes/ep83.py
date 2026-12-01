import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("83", "stairs_ways", dict(
    hook=[(460, "Climb stairs:", 84, WHITE, True), (600, "1 or 2 STEPS", 110, Y1, True), (740, "at a time.", 84, WHITE, True), (900, "How many ways?", 100, Y3, True)], pulse=1,
    steps=[dict(title="10 STAIRS", col=Y1, sub="every mix of 1s and 2s", big=lambda p: f"{89 * p:.0f} ways",
                bars=[("10 stairs", "89 ways", 1.0, Y1, True)], reveal="89 WAYS.", reveal_sub="Three months, one per day."),
           dict(title="20 STAIRS", col=Y2, sub="one new way per day", big=lambda p: f"{10946 * p:,.0f} ways",
                bars=[("10 stairs", "89", 0.01, DGREY, False), ("20 stairs", "10,946 = 30 years", 1.0, Y2, True)], reveal="30 YEARS.", reveal_sub="10,946 different ways."),
           dict(title="30 STAIRS", col=Y3, sub="one new way per day", big=lambda p: f"{3688 * p:,.0f} years",
                bars=[("20 stairs", "30 years", 0.01, DGREY, False), ("30 stairs", "1,346,269 = 3,688 years", 1.0, Y3, True)], reveal="3,688 YEARS.", reveal_sub="1.3 million ways.")],
    recap=("Ways up the stairs:", [("10 STAIRS", "89", Y1), ("20 STAIRS", "10,946", Y2), ("30 STAIRS", "1,346,269", Y3)], 64),
    teaser="Who shares YOUR birthday?",
    yt_vo=["Climb stairs one or two steps at a time. How many ways?",
           "Ten stairs: eighty nine different ways. One new way per day takes three months.",
           "Twenty stairs: ten thousand nine hundred forty six ways. Thirty years of climbing.",
           "Thirty stairs: one point three million ways. Three thousand six hundred eighty eight years. It's the Fibonacci sequence.",
           "Every staircase hides a famous pattern.",
           "Next: how many people until someone shares your birthday?"],
    tt_vo=["One or two steps at a time.", "Ten stairs: eighty nine ways.", "Twenty: ten thousand ways.", "Thirty: one point three million."]))
