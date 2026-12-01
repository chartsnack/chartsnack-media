import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("80", "doubling_steps", dict(
    hook=[(460, "Day 1: one step.", 84, WHITE, True), (600, "DOUBLE IT", 120, Y1, True), (740, "every day.", 84, WHITE, True), (900, "Day 30: where are you?", 80, Y3, True)], pulse=1,
    steps=[dict(title="DAY 10", col=Y1, sub="512 steps, 75 cm each", big=lambda p: f"{384 * p:.0f} meters",
                bars=[("Day 10", "384 m", 1.0, Y1, True)], reveal="384 METERS.", reveal_sub="A short walk."),
           dict(title="DAY 20", col=Y2, sub="524,288 steps", big=lambda p: f"{393 * p:.0f} km",
                bars=[("Day 10", "384 m", 0.01, DGREY, False), ("Day 20", "393 km", 1.0, Y2, True)], reveal="393 KM.", reveal_sub="In one single day."),
           dict(title="DAY 30", col=Y3, sub="537 million steps", big=lambda p: f"{402653 * p:,.0f} km",
                bars=[("Moon", "384,400 km", 0.95, DGREY, False), ("Day 30", "402,653 km", 1.0, Y3, True)], reveal="PAST THE MOON.", reveal_sub="In a single day.")],
    recap=("Doubling your steps:", [("DAY 10", "384 m", Y1), ("DAY 20", "393 km", Y2), ("DAY 30", "past the Moon", Y3)], 64),
    teaser="$1 for every drop of water",
    yt_vo=["One step. Double it daily. Where are you on day thirty?",
           "On day ten, you walk five hundred twelve steps. About three hundred eighty four meters.",
           "Day twenty: over half a million steps. Three hundred ninety three kilometers in one day.",
           "Day thirty: five hundred thirty seven million steps. Four hundred thousand kilometers. Farther than the Moon. In a single day.",
           "Doubling always wins.",
           "Next: get one dollar for every drop of water."],
    tt_vo=["One step. Double it every day.", "Day ten: a short walk.", "Day twenty: almost four hundred kilometers.", "Day thirty: past the Moon."]))
