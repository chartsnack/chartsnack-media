import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("63", "dollar_per_step", dict(
    hook=[(460, "Get $1", 120, Y1, True), (600, "for every STEP", 92, WHITE, True), (760, "10,000 steps a day.", 80, WHITE, True), (900, "How rich are you?", 92, Y3, True)], pulse=0,
    steps=[dict(title="ONE DAY", col=Y1, sub="10,000 steps", big=lambda p: f"${10000 * p:,.0f}",
                bars=[("One day", "$10,000", 1.0, Y1, True)], reveal="$10,000 A DAY.", reveal_sub="Just for walking."),
           dict(title="ONE YEAR", col=Y2, sub="365 days of walking", big=lambda p: f"${3.65 * p:.2f} million",
                bars=[("One day", "$10,000", 0.01, DGREY, False), ("One year", "$3.65 million", 1.0, Y2, True)], reveal="$3.65 MILLION.", reveal_sub="Every single year."),
           dict(title="80 YEARS", col=Y3, sub="a whole life of steps", big=lambda p: f"${292 * p:.0f} million",
                bars=[("One year", "$3.65 million", 0.0125, DGREY, False), ("80 years", "$292 million", 1.0, Y3, True)], reveal="$292 MILLION.", reveal_sub="292 million steps.")],
    recap=("$1 per step:", [("DAY", "$10,000", Y1), ("YEAR", "$3.65 million", Y2), ("80 YEARS", "$292 million", Y3)], 64),
    teaser="Every possible Minecraft world",
    yt_vo=["Get one dollar for every step. Ten thousand steps a day.",
           "Ten thousand steps a day means ten thousand dollars a day. Just for walking.",
           "Keep walking for a year, and you have three point six five million dollars.",
           "Over eighty years, that's two hundred ninety two million steps. And two hundred ninety two million dollars.",
           "Small steps. Huge money.",
           "Next: could you visit every Minecraft world?"],
    tt_vo=["One dollar for every step.", "Ten thousand dollars a day.", "Three point six million a year.", "Two hundred ninety two million in a life."]))
