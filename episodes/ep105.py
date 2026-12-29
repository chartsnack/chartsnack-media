import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("105", "mattress_inflation", dict(
    hook=[(460, "Hide $100", 112, Y1, True), (600, "under your mattress.", 84, WHITE, True), (760, "What's it worth", 84, WHITE, True), (880, "in 30 years?", 112, Y3, True)], pulse=0,
    steps=[dict(title="2% INFLATION", col=Y1, sub="prices up 2% a year", big=lambda p: f"${100 - 45 * p:.0f}",
                bars=[("Today", "$100", 1.0, DGREY, False), ("In 30 years", "buys $55", 0.55, Y1, True)], reveal="$55.", reveal_sub="Same bill, half the groceries."),
           dict(title="3% INFLATION", col=Y2, sub="prices up 3% a year", big=lambda p: f"${100 - 59 * p:.0f}",
                bars=[("Today", "$100", 1.0, DGREY, False), ("In 30 years", "buys $41", 0.41, Y2, True)], reveal="$41.", reveal_sub="Less than half."),
           dict(title="5% INFLATION", col=Y3, sub="prices up 5% a year", big=lambda p: f"${100 - 77 * p:.0f}",
                bars=[("Today", "$100", 1.0, DGREY, False), ("In 30 years", "buys $23", 0.23, Y3, True)], reveal="$23.", reveal_sub="Your $100 bill, shrunk.")],
    recap=("$100 after 30 years:", [("2%", "$55", Y1), ("3%", "$41", Y2), ("5%", "$23", Y3)], 64),
    teaser="How long is 10! seconds?",
    yt_vo=["Hide one hundred dollars under your mattress. Worth what in thirty years?",
           "With two percent inflation a year, after thirty years it only buys what fifty five dollars buys today.",
           "With three percent: forty one dollars.",
           "With five percent inflation: just twenty three dollars. The bill still says one hundred, but it buys less than a quarter.",
           "Same bill, smaller value.",
           "Next: how long is ten factorial seconds?"],
    tt_vo=["One hundred dollars under the mattress.", "Two percent: fifty five dollars.", "Three percent: forty one.", "Five percent: twenty three."]))
