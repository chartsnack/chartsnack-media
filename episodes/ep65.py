import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("65", "ants_per_human", dict(
    hook=[(460, "How many ANTS", 104, Y1, True), (600, "are there", 80, WHITE, True), (720, "for EVERY human", 92, WHITE, True), (880, "on Earth?", 110, Y3, True)], pulse=0,
    steps=[dict(title="ALL ANTS ON EARTH", col=Y1, sub="study estimate, 2022", big=lambda p: f"{20 * p:.0f} quadrillion",
                bars=[("Ants", "about 20,000,000,000,000,000", 1.0, Y1, True)], reveal="20 QUADRILLION.", reveal_sub="A 2 with 16 zeros."),
           dict(title="PER HUMAN", col=Y2, sub="8.2 billion people", big=lambda p: f"{2.4 * p:.1f} million",
                bars=[("Humans", "1", 0.01, DGREY, False), ("Ants per human", "about 2.4 million", 1.0, Y2, True)], reveal="2.4 MILLION ANTS.", reveal_sub="For every single person."),
           dict(title="COUNT YOUR ANTS", col=Y3, sub="1 ant per second, nonstop", big=lambda p: f"{28 * p:.0f} days",
                bars=[("One day", "86,400 ants", 0.036, DGREY, False), ("Your share", "about 28 days", 1.0, Y3, True)], reveal="28 DAYS.", reveal_sub="Day and night.")],
    recap=("Ants on Earth:", [("TOTAL", "~20 quadrillion", Y1), ("PER HUMAN", "~2.4 million", Y2), ("COUNTING", "~28 days", Y3)], 64),
    teaser="Shake hands with everyone",
    yt_vo=["How many ants are there for every human on Earth?",
           "A twenty twenty two study estimated about twenty quadrillion ants. A two with sixteen zeros.",
           "Split among eight point two billion people, that's about two point four million ants each.",
           "Counting your share at one ant per second, day and night, takes about twenty eight days.",
           "Tiny ants. Gigantic numbers.",
           "Next: what if everyone shook hands with everyone?"],
    tt_vo=["How many ants per human?", "Twenty quadrillion ants in total.", "About two point four million each.", "Counting yours: twenty eight days."]))
