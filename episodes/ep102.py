import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("102", "leap_day", dict(
    hook=[(460, "Born on", 84, WHITE, True), (580, "FEBRUARY 29?", 116, Y1, True), (740, "How many real", 84, WHITE, True), (880, "birthdays?", 116, Y3, True)], pulse=1,
    steps=[dict(title="THE ODDS", col=Y1, sub="Feb 29 comes once every 4 years", big=lambda p: f"1 in {1461 * p:,.0f}",
                bars=[("Leap day birthday", "1 in 1,461", 1.0, Y1, True)], reveal="1 IN 1,461.", reveal_sub="One day in every four years."),
           dict(title="WORLDWIDE", col=Y2, sub="8.2 billion people", big=lambda p: f"~{5.6 * p:.1f} million",
                bars=[("Everyone", "8.2 billion", 1.0, DGREY, False), ("Leap day babies", "~5.6 million", 0.02, Y2, True)], reveal="~5.6 MILLION.", reveal_sub="People with a leap day birthday."),
           dict(title="BY AGE 80", col=Y3, sub="real Feb 29 birthdays", big=lambda p: f"{20 * p:.0f} birthdays",
                bars=[("Everyone else", "80", 1.0, DGREY, False), ("Leap day babies", "about 20", 0.25, Y3, True)], reveal="ONLY ABOUT 20.", reveal_sub="Turn 80, celebrate your 20th.")],
    recap=("Born on Feb 29:", [("ODDS", "1 in 1,461", Y1), ("PEOPLE", "~5.6 M", Y2), ("AT 80", "~20", Y3)], 60),
    teaser="1% better every day?",
    yt_vo=["Born on February twenty ninth? How many real birthdays?",
           "February twenty ninth comes once in every one thousand four hundred sixty one days.",
           "Out of eight point two billion people, that's roughly five point six million leap day babies.",
           "By age eighty, everyone else had eighty birthdays. Leap day babies get about twenty real ones.",
           "Eighty years old, twenty birthdays.",
           "Next: what if you get one percent better every day?"],
    tt_vo=["Born on February twenty ninth?", "One in fourteen hundred sixty one.", "About five million people.", "At eighty: only twenty birthdays."]))
