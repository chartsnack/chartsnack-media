import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("93", "dollar_millimeter", dict(
    hook=[(460, "$1 = 1 millimeter.", 96, Y1, True), (620, "How far is", 84, WHITE, True), (780, "$1 TRILLION?", 120, Y3, True)], pulse=2,
    steps=[dict(title="$1 MILLION", col=Y1, sub="1 dollar = 1 mm", big=lambda p: f"{1000 * p:,.0f} meters",
                bars=[("$1 million", "1 km", 1.0, Y1, True)], reveal="1 KILOMETER.", reveal_sub="A 12-minute walk."),
           dict(title="$1 BILLION", col=Y2, sub="1 dollar = 1 mm", big=lambda p: f"{1000 * p:,.0f} km",
                bars=[("$1 million", "1 km", 0.001, DGREY, False), ("$1 billion", "1,000 km", 1.0, Y2, True)], reveal="1,000 KM.", reveal_sub="10 hours on the highway."),
           dict(title="$1 TRILLION", col=Y3, sub="1 dollar = 1 mm", big=lambda p: f"{1000000 * p:,.0f} km",
                bars=[("Earth to Moon", "384,400 km", 0.38, DGREY, False), ("$1 trillion", "1,000,000 km", 1.0, Y3, True)], reveal="1 MILLION KM.", reveal_sub="2.6 times the distance to the Moon.")],
    recap=("$1 = 1 mm:", [("$1M", "1 km", Y1), ("$1B", "1,000 km", Y2), ("$1T", "1M km", Y3)], 64),
    teaser="How many ways to make $1 in coins?",
    yt_vo=["One dollar is one millimeter. How far is a trillion?",
           "One million dollars is one kilometer. A twelve minute walk.",
           "One billion dollars is one thousand kilometers. Ten hours on the highway.",
           "One trillion dollars is one million kilometers. That's past the Moon, two point six times the distance.",
           "From a short walk to beyond the Moon.",
           "Next: how many ways can you make one dollar in coins?"],
    tt_vo=["One dollar is one millimeter.", "A million: one kilometer.", "A billion: one thousand kilometers.", "A trillion: past the Moon."]))
