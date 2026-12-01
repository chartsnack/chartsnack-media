import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("73", "dollar_per_blink", dict(
    hook=[(460, "Get $1", 120, Y1, True), (600, "every time", 84, WHITE, True), (720, "you BLINK.", 110, WHITE, True), (900, "How rich are you?", 92, Y3, True)], pulse=2,
    steps=[dict(title="ONE DAY", col=Y1, sub="about 15 blinks a minute, 16 h awake", big=lambda p: f"${14400 * p:,.0f}",
                bars=[("One day", "$14,400", 1.0, Y1, True)], reveal="$14,400 A DAY.", reveal_sub="Without lifting a finger."),
           dict(title="ONE YEAR", col=Y2, sub="365 days", big=lambda p: f"${5.26 * p:.2f} million",
                bars=[("One day", "$14,400", 0.01, DGREY, False), ("One year", "$5.26 million", 1.0, Y2, True)], reveal="$5.26 MILLION.", reveal_sub="Every year."),
           dict(title="80 YEARS", col=Y3, sub="a lifetime of blinking", big=lambda p: f"${420 * p:.0f} million",
                bars=[("One year", "$5.26 million", 0.0125, DGREY, False), ("80 years", "$420 million", 1.0, Y3, True)], reveal="$420 MILLION.", reveal_sub="420 million blinks.")],
    recap=("$1 per blink:", [("DAY", "$14,400", Y1), ("YEAR", "$5.26 million", Y2), ("80 YEARS", "$420 million", Y3)], 64),
    teaser="Roll 10 dice: all sixes?",
    yt_vo=["Get one dollar every time you blink. How rich are you?",
           "You blink about fifteen times a minute. Over sixteen waking hours, that's fourteen thousand four hundred dollars a day.",
           "In one year: five point two six million dollars.",
           "Over eighty years: about four hundred twenty million blinks. And four hundred twenty million dollars.",
           "Don't blink. Or do.",
           "Next: roll ten dice. How long until all sixes?"],
    tt_vo=["One dollar every time you blink.", "Fourteen thousand dollars a day.", "Five million a year.", "Four hundred twenty million in a life."]))
