import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("82", "planets_gap", dict(
    hook=[(460, "Could ALL planets", 92, Y1, True), (600, "fit between", 84, WHITE, True), (740, "Earth and the", 84, WHITE, True), (880, "MOON?", 140, Y3, True)], pulse=3,
    steps=[dict(title="THE GAP", col=Y1, sub="average Earth-Moon distance", big=lambda p: f"{384400 * p:,.0f} km",
                bars=[("Earth to Moon", "384,400 km", 1.0, Y1, True)], reveal="384,400 KM.", reveal_sub="About 30 Earths side by side."),
           dict(title="ALL 7 PLANETS", col=Y2, sub="Mercury to Neptune, diameters", big=lambda p: f"{380010 * p:,.0f} km",
                bars=[("Jupiter + Saturn", "256,280 km", 0.67, DGREY, False), ("All 7 together", "380,010 km", 1.0, Y2, True)], reveal="380,010 KM.", reveal_sub="Jupiter and Saturn do most of it."),
           dict(title="DO THEY FIT?", col=Y3, sub="on average, yes", big=lambda p: f"{4390 * p:,.0f} km left",
                bars=[("All planets", "380,010 km", 0.99, DGREY, False), ("The gap", "384,400 km", 1.0, Y3, True)], reveal="YES, BARELY.", reveal_sub="With 4,390 km to spare.")],
    recap=("Earth to Moon:", [("GAP", "384,400 km", Y1), ("7 PLANETS", "380,010 km", Y2), ("LEFT OVER", "4,390 km", Y3)], 64),
    teaser="How many ways up 30 stairs?",
    yt_vo=["Could all the other planets fit between Earth and the Moon?",
           "On average, the Moon is three hundred eighty four thousand four hundred kilometers away. About thirty Earths side by side.",
           "Line up Mercury, Venus, Mars, Jupiter, Saturn, Uranus and Neptune: three hundred eighty thousand kilometers.",
           "So on average, yes. They fit, with about four thousand four hundred kilometers to spare.",
           "Space is mostly space.",
           "Next: how many ways can you climb thirty stairs?"],
    tt_vo=["All planets between Earth and Moon?", "The gap: three hundred eighty four thousand kilometers.", "All seven planets: three hundred eighty thousand.", "They fit. Barely."]))
