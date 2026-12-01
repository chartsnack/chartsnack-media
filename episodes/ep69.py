import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("69", "walk_around_earth", dict(
    hook=[(460, "Walk around", 92, WHITE, True), (580, "the WHOLE EARTH.", 104, Y1, True), (760, "No breaks.", 80, WHITE, True), (880, "How long?", 120, Y3, True)], pulse=1,
    steps=[dict(title="A MARATHON", col=Y1, sub="42.2 km at 5 km/h", big=lambda p: f"{8.4 * p:.1f} hours",
                bars=[("Marathon", "8.4 hours", 1.0, Y1, True)], reveal="8.4 HOURS.", reveal_sub="Walking, not running."),
           dict(title="AROUND THE EARTH", col=Y2, sub="40,075 km, nonstop", big=lambda p: f"{334 * p:.0f} days",
                bars=[("Marathon", "8.4 hours", 0.01, DGREY, False), ("Around the equator", "334 days", 1.0, Y2, True)], reveal="334 DAYS.", reveal_sub="Almost a year, no sleep."),
           dict(title="TO THE MOON", col=Y3, sub="384,400 km, nonstop", big=lambda p: f"{8.8 * p:.1f} years",
                bars=[("Around the Earth", "334 days", 0.1, DGREY, False), ("To the Moon", "8.8 years", 1.0, Y3, True)], reveal="8.8 YEARS.", reveal_sub="Walking day and night.")],
    recap=("Walking at 5 km/h:", [("MARATHON", "8.4 hours", Y1), ("EARTH", "334 days", Y2), ("MOON", "8.8 years", Y3)], 64),
    teaser="A pizza with every topping combo",
    yt_vo=["Walk around the whole Earth. No breaks. How long does it take?",
           "At five kilometers per hour, even a marathon takes eight point four hours of walking.",
           "Around the equator is forty thousand kilometers. Nonstop, that's three hundred thirty four days. Almost a year without sleep.",
           "And if you could walk to the Moon: eight point eight years, day and night.",
           "One step at a time.",
           "Next: how many different pizzas can you make?"],
    tt_vo=["Walk around the whole Earth.", "A marathon: eight hours.", "The Earth: three hundred thirty four days.", "The Moon: almost nine years."]))
