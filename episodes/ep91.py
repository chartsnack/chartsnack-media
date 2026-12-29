import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("91", "grid_routes", dict(
    hook=[(460, "Walk across a city.", 88, WHITE, True), (600, "Only RIGHT or DOWN.", 92, Y1, True), (760, "How many", 84, WHITE, True), (880, "routes?", 124, Y3, True)], pulse=1,
    steps=[dict(title="3 x 3 BLOCKS", col=Y1, sub="right or down only", big=lambda p: f"{20 * p:.0f} routes",
                bars=[("3 x 3", "20 routes", 1.0, Y1, True)], reveal="20 ROUTES.", reveal_sub="A tiny neighborhood."),
           dict(title="10 x 10 BLOCKS", col=Y2, sub="a small town", big=lambda p: f"{184756 * p:,.0f}",
                bars=[("3 x 3", "20", 0.001, DGREY, False), ("10 x 10", "184,756 routes", 1.0, Y2, True)], reveal="184,756.", reveal_sub="From just 10 by 10 blocks."),
           dict(title="20 x 20 BLOCKS", col=Y3, sub="a real city", big=lambda p: f"{137.8 * p:.1f} billion",
                bars=[("10 x 10", "184,756", 0.001, DGREY, False), ("20 x 20", "137.8 BILLION", 1.0, Y3, True)], reveal="137.8 BILLION.", reveal_sub="One new route a second: 4,368 years.")],
    recap=("Routes across a grid:", [("3 x 3", "20", Y1), ("10 x 10", "184,756", Y2), ("20 x 20", "137.8 B", Y3)], 64),
    teaser="How old are you on other planets?",
    yt_vo=["Walk across a city, only right or down. How many routes?",
           "Three by three blocks: just twenty different routes.",
           "Ten by ten blocks: one hundred eighty four thousand seven hundred fifty six routes.",
           "Twenty by twenty: one hundred thirty seven point eight billion. Walk one new route every second, and you need four thousand three hundred sixty eight years.",
           "Double the size, a million times the routes.",
           "Next: how old are you on other planets?"],
    tt_vo=["Only right or down. How many routes?", "Three by three: twenty.", "Ten by ten: one hundred eighty thousand.", "Twenty by twenty: one hundred thirty seven billion."]))
