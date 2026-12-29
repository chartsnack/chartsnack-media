import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("96", "pizza_cuts", dict(
    hook=[(460, "Cut a pizza with", 88, WHITE, True), (580, "STRAIGHT cuts.", 104, Y1, True), (740, "Most pieces", 88, WHITE, True), (880, "possible?", 120, Y3, True)], pulse=1,
    steps=[dict(title="3 CUTS", col=Y1, sub="no stacking, no folding", big=lambda p: f"{7 * p:.0f} pieces",
                bars=[("3 cuts", "7 pieces", 1.0, Y1, True)], reveal="7 PIECES.", reveal_sub="Not 6 – the trick is in the middle."),
           dict(title="10 CUTS", col=Y2, sub="every cut crosses every other", big=lambda p: f"{56 * p:.0f} pieces",
                bars=[("3 cuts", "7", 0.125, DGREY, False), ("10 cuts", "56 pieces", 1.0, Y2, True)], reveal="56 PIECES.", reveal_sub="A party pizza."),
           dict(title="100 CUTS", col=Y3, sub="same rule", big=lambda p: f"{5051 * p:,.0f} pieces",
                bars=[("10 cuts", "56", 0.011, DGREY, False), ("100 cuts", "5,051 pieces", 1.0, Y3, True)], reveal="5,051 PIECES.", reveal_sub="Crumbs for a whole stadium.")],
    recap=("Max pizza pieces:", [("3 CUTS", "7", Y1), ("10 CUTS", "56", Y2), ("100 CUTS", "5,051", Y3)], 64),
    teaser="$1 a day vs $1 a second?",
    yt_vo=["Cut a pizza with straight cuts. What's the most pieces?",
           "Three cuts: not six pieces, but seven, if the cuts don't all meet in the middle.",
           "Ten cuts, every one crossing all the others: fifty six pieces.",
           "One hundred cuts: five thousand fifty one pieces. Each new cut adds one more piece than the last.",
           "Same pizza, way more slices.",
           "Next: one dollar a day, or one dollar a second?"],
    tt_vo=["Straight cuts. Most pizza pieces?", "Three cuts: seven.", "Ten cuts: fifty six.", "A hundred cuts: five thousand."]))
