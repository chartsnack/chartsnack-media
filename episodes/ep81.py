import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("81", "dollar_per_drop", dict(
    hook=[(460, "Get $1", 120, Y1, True), (600, "for every DROP", 96, WHITE, True), (740, "of water.", 84, WHITE, True), (900, "How rich are you?", 92, Y3, True)], pulse=0,
    steps=[dict(title="A GLASS", col=Y1, sub="250 ml, about 20 drops per ml", big=lambda p: f"${5000 * p:,.0f}",
                bars=[("A glass", "$5,000", 1.0, Y1, True)], reveal="$5,000.", reveal_sub="For one glass of water."),
           dict(title="A BATHTUB", col=Y2, sub="150 liters", big=lambda p: f"${3 * p:.1f} million",
                bars=[("A glass", "$5,000", 0.01, DGREY, False), ("A bathtub", "$3 million", 1.0, Y2, True)], reveal="$3 MILLION.", reveal_sub="One bath."),
           dict(title="OLYMPIC POOL", col=Y3, sub="2.5 million liters", big=lambda p: f"${50 * p:.0f} billion",
                bars=[("A bathtub", "$3 million", 0.01, DGREY, False), ("Olympic pool", "$50 billion", 1.0, Y3, True)], reveal="$50 BILLION.", reveal_sub="50 billion drops.")],
    recap=("$1 per drop:", [("GLASS", "$5,000", Y1), ("BATHTUB", "$3 million", Y2), ("POOL", "$50 billion", Y3)], 64),
    teaser="Planets between Earth and Moon?",
    yt_vo=["Get one dollar for every drop of water. How rich are you?",
           "A milliliter is about twenty drops. So one glass of water is worth five thousand dollars.",
           "A full bathtub, one hundred fifty liters: three million dollars.",
           "An Olympic swimming pool holds two and a half million liters. That's fifty billion drops. Fifty billion dollars.",
           "Every drop counts.",
           "Next: do all the planets fit between Earth and the Moon?"],
    tt_vo=["One dollar for every drop of water.", "A glass: five thousand dollars.", "A bathtub: three million.", "A pool: fifty billion."]))
