import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("88", "meals_lifetime", dict(
    hook=[(460, "How many MEALS", 104, Y1, True), (600, "do you eat", 84, WHITE, True), (740, "in your whole life?", 88, WHITE, True), (900, "Guess first.", 84, Y3, True)], pulse=0,
    steps=[dict(title="ONE YEAR", col=Y1, sub="3 meals a day", big=lambda p: f"{1095 * p:,.0f} meals",
                bars=[("One year", "1,095 meals", 1.0, Y1, True)], reveal="1,095 MEALS.", reveal_sub="Every single year."),
           dict(title="80 YEARS", col=Y2, sub="a whole life", big=lambda p: f"{87600 * p:,.0f} meals",
                bars=[("One year", "1,095", 0.0125, DGREY, False), ("80 years", "87,600 meals", 1.0, Y2, True)], reveal="87,600 MEALS.", reveal_sub="Plus the snacks."),
           dict(title="TIME SPENT EATING", col=Y3, sub="20 minutes per meal", big=lambda p: f"{3.3 * p:.1f} years",
                bars=[("Per year", "15 days", 0.04, DGREY, False), ("Whole life", "3.3 years", 1.0, Y3, True)], reveal="3.3 YEARS.", reveal_sub="Just eating, nonstop.")],
    recap=("Meals in a life:", [("YEAR", "1,095", Y1), ("80 YEARS", "87,600", Y2), ("TIME", "3.3 years", Y3)], 64),
    teaser="Shuffle the letters of MISSISSIPPI",
    yt_vo=["How many meals do you eat in your whole life?",
           "Three meals a day is one thousand ninety five meals every year.",
           "Over eighty years: eighty seven thousand six hundred meals. Plus all the snacks.",
           "At twenty minutes per meal, that's three point three years of your life, just eating.",
           "Enjoy the next one.",
           "Next: how many ways to shuffle the letters of Mississippi?"],
    tt_vo=["How many meals in a lifetime?", "A year: about eleven hundred.", "Eighty years: eighty seven thousand.", "Three years just eating."]))
