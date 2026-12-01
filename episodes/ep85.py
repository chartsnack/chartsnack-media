import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("85", "bills_to_moon", dict(
    hook=[(460, "Stack $100 bills", 92, Y1, True), (600, "all the way", 84, WHITE, True), (740, "to the MOON.", 110, WHITE, True), (900, "How much money?", 96, Y3, True)], pulse=2,
    steps=[dict(title="MOUNT EVEREST", col=Y1, sub="8,849 m, bill = 0.11 mm", big=lambda p: f"${8.1 * p:.1f} billion",
                bars=[("Everest", "$8.1 billion", 1.0, Y1, True)], reveal="$8.1 BILLION.", reveal_sub="81 million bills."),
           dict(title="SPACE STATION", col=Y2, sub="about 408 km up", big=lambda p: f"${374 * p:.0f} billion",
                bars=[("Everest", "$8.1 billion", 0.02, DGREY, False), ("ISS", "$374 billion", 1.0, Y2, True)], reveal="$374 BILLION.", reveal_sub="Straight up to orbit."),
           dict(title="THE MOON", col=Y3, sub="384,400 km", big=lambda p: f"${353 * p:.0f} trillion",
                bars=[("ISS", "$374 billion", 0.01, DGREY, False), ("Moon", "$353 trillion", 1.0, Y3, True)], reveal="$353 TRILLION.", reveal_sub="3.5 trillion bills.")],
    recap=("A stack of $100 bills:", [("EVEREST", "$8.1 billion", Y1), ("ISS", "$374 billion", Y2), ("MOON", "$353 trillion", Y3)], 64),
    teaser="Days since the year 1",
    yt_vo=["Stack hundred dollar bills to the Moon. How much?",
           "A bill is about a tenth of a millimeter thick. To reach the top of Mount Everest, you need eight point one billion dollars.",
           "Up to the International Space Station: three hundred seventy four billion dollars.",
           "All the way to the Moon: three hundred fifty three trillion dollars. Three point five trillion bills.",
           "The Moon is expensive.",
           "Next: how many days since the year one?"],
    tt_vo=["Stack hundred dollar bills to the Moon.", "Everest: eight billion.", "The space station: three seventy four billion.", "The Moon: three fifty three trillion."]))
