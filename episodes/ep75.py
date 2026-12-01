import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("75", "earths_in_sun", dict(
    hook=[(460, "How many EARTHS", 96, Y1, True), (600, "fit inside", 84, WHITE, True), (740, "the SUN?", 130, Y3, True), (920, "Guess first.", 80, WHITE, True)], pulse=2,
    steps=[dict(title="MOONS IN EARTH", col=Y1, sub="by volume", big=lambda p: f"{50 * p:.0f} Moons",
                bars=[("Moons", "about 50", 1.0, Y1, True)], reveal="ABOUT 50.", reveal_sub="Earth is not that big."),
           dict(title="EARTHS IN JUPITER", col=Y2, sub="by volume", big=lambda p: f"{1321 * p:,.0f} Earths",
                bars=[("Moons in Earth", "50", 0.04, DGREY, False), ("Earths in Jupiter", "1,321", 1.0, Y2, True)], reveal="1,321 EARTHS.", reveal_sub="Jupiter is huge."),
           dict(title="EARTHS IN THE SUN", col=Y3, sub="by volume", big=lambda p: f"{1.3 * p:.1f} million",
                bars=[("Earths in Jupiter", "1,321", 0.01, DGREY, False), ("Earths in the Sun", "about 1.3 million", 1.0, Y3, True)], reveal="1.3 MILLION.", reveal_sub="The Sun is something else.")],
    recap=("What fits inside:", [("EARTH", "50 Moons", Y1), ("JUPITER", "1,321 Earths", Y2), ("SUN", "1.3 million Earths", Y3)], 64),
    teaser="A new chart snack tomorrow",
    yt_vo=["How many Earths fit inside the Sun? Guess first.",
           "Start small. About fifty Moons would fit inside the Earth.",
           "Jupiter could hold about one thousand three hundred twenty one Earths.",
           "And the Sun? About one point three million Earths. By volume, it's on a completely different level.",
           "Our star is enormous.",
           "See you at the next chart snack."],
    tt_vo=["How many Earths fit in the Sun?", "Earth holds fifty Moons.", "Jupiter: thirteen hundred Earths.", "The Sun: one point three million."]))
