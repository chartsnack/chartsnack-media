import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("100", "factorial_seconds", dict(
    hook=[(460, "10! seconds", 120, Y1, True), (620, "(10 x 9 x 8 x ... x 1)", 72, WHITE, True), (780, "How long", 84, WHITE, True), (900, "is that?", 116, Y3, True)], pulse=0,
    steps=[dict(title="10! SECONDS", col=Y1, sub="3,628,800 seconds", big=lambda p: f"{6 * p:.1f} weeks",
                bars=[("10! seconds", "6 weeks", 1.0, Y1, True)], reveal="EXACTLY 6 WEEKS.", reveal_sub="To the second."),
           dict(title="13! SECONDS", col=Y2, sub="6.2 billion seconds", big=lambda p: f"{197 * p:.0f} years",
                bars=[("10!", "6 weeks", 0.001, DGREY, False), ("13!", "197 years", 1.0, Y2, True)], reveal="197 YEARS.", reveal_sub="3 more numbers, 1,700x longer."),
           dict(title="20! SECONDS", col=Y3, sub="2.4 quintillion seconds", big=lambda p: f"{77 * p:.0f} billion years",
                bars=[("Age of universe", "13.8 B years", 0.18, DGREY, False), ("20! seconds", "77 B years", 1.0, Y3, True)], reveal="77 BILLION YEARS.", reveal_sub="5.6x the age of the universe.")],
    recap=("Factorial seconds:", [("10!", "6 weeks", Y1), ("13!", "197 yrs", Y2), ("20!", "77 B yrs", Y3)], 64),
    teaser="Mammoths and pyramids?",
    yt_vo=["Ten factorial seconds. How long is that?",
           "Ten times nine times eight, all the way down to one: three million six hundred twenty eight thousand eight hundred seconds. Exactly six weeks.",
           "Thirteen factorial seconds: one hundred ninety seven years.",
           "Twenty factorial seconds: seventy seven billion years. More than five times the age of the universe.",
           "Factorials explode.",
           "Next: were mammoths alive when the pyramids were built?"],
    tt_vo=["Ten factorial seconds. How long?", "Exactly six weeks.", "Thirteen factorial: one hundred ninety seven years.", "Twenty factorial: seventy seven billion years."]))
