import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("74", "ten_dice_sixes", dict(
    hook=[(460, "Roll 10 DICE.", 110, Y1, True), (600, "You need", 80, WHITE, True), (720, "ALL SIXES.", 120, WHITE, True), (900, "How long?", 104, Y3, True)], pulse=2,
    steps=[dict(title="1 DIE", col=Y1, sub="one six", big=lambda p: f"1 in {6 * p:.0f}",
                bars=[("1 die", "1 in 6", 1.0, Y1, True)], reveal="1 IN 6.", reveal_sub="A few seconds."),
           dict(title="5 DICE", col=Y2, sub="one roll per second", big=lambda p: f"1 in {7776 * p:,.0f}",
                bars=[("1 die", "1 in 6", 0.01, DGREY, False), ("5 dice", "1 in 7,776 = about 2 hours", 1.0, Y2, True)], reveal="1 IN 7,776.", reveal_sub="About 2 hours on average."),
           dict(title="10 DICE", col=Y3, sub="one roll per second, nonstop", big=lambda p: f"{700 * p:.0f} days",
                bars=[("5 dice", "2 hours", 0.01, DGREY, False), ("10 dice", "1 in 60 million = 700 days", 1.0, Y3, True)], reveal="700 DAYS.", reveal_sub="Almost 2 years of rolling.")],
    recap=("All sixes:", [("1 DIE", "1 in 6", Y1), ("5 DICE", "1 in 7,776", Y2), ("10 DICE", "1 in 60 million", Y3)], 64),
    teaser="How many Earths fit in the Sun?",
    yt_vo=["Roll ten dice. You need all sixes. How long does it take?",
           "One die: one in six. A few seconds of rolling.",
           "Five dice: one in seven thousand seven hundred seventy six. About two hours at one roll per second.",
           "Ten dice: one in sixty million. Rolling once per second, nonstop, you'd wait about seven hundred days on average.",
           "Every die multiplies it by six.",
           "Next: how many Earths fit inside the Sun?"],
    tt_vo=["Ten dice. All sixes. How long?", "One die: one in six.", "Five dice: about two hours.", "Ten dice: seven hundred days."]))
