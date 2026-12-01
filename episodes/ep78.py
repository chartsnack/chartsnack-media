import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("78", "ice_cream_scoops", dict(
    hook=[(460, "31 ICE CREAM", 110, Y1, True), (580, "FLAVORS.", 110, Y1, True), (760, "A new cone every day.", 76, WHITE, True), (880, "How long can you go?", 86, Y3, True)], pulse=0,
    steps=[dict(title="1 SCOOP", col=Y1, sub="one cone per day", big=lambda p: f"{31 * p:.0f} days",
                bars=[("1 scoop", "31 cones", 1.0, Y1, True)], reveal="31 DAYS.", reveal_sub="One month."),
           dict(title="2 SCOOPS", col=Y2, sub="order matters: bottom, top", big=lambda p: f"{961 * p:.0f} cones",
                bars=[("1 scoop", "31", 0.03, DGREY, False), ("2 scoops", "961 = 2.6 years", 1.0, Y2, True)], reveal="2.6 YEARS.", reveal_sub="961 different cones."),
           dict(title="3 SCOOPS", col=Y3, sub="31 x 31 x 31", big=lambda p: f"{81.6 * p:.1f} years",
                bars=[("2 scoops", "2.6 years", 0.03, DGREY, False), ("3 scoops", "29,791 = 81.6 years", 1.0, Y3, True)], reveal="81.6 YEARS.", reveal_sub="A whole lifetime of cones.")],
    recap=("One new cone a day:", [("1 SCOOP", "31 days", Y1), ("2 SCOOPS", "2.6 years", Y2), ("3 SCOOPS", "81.6 years", Y3)], 64),
    teaser="Can you even write a googolplex?",
    yt_vo=["Thirty one flavors. A new cone daily. How long?",
           "With one scoop, you're through all thirty one flavors in a month.",
           "Two scoops, where the order matters: nine hundred sixty one cones. That's two point six years.",
           "Three scoops: twenty nine thousand seven hundred ninety one cones. Eighty one point six years. A whole lifetime of ice cream.",
           "Every scoop multiplies by thirty one.",
           "Next: could you ever write down a googolplex?"],
    tt_vo=["Thirty one flavors. A new cone daily.", "One scoop: a month.", "Two scoops: two and a half years.", "Three scoops: eighty one years."]))
