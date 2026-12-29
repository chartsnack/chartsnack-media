import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("97", "day_vs_second", dict(
    hook=[(460, "$1 a DAY since year 1", 84, Y1, True), (600, "or", 80, WHITE, True), (720, "$1 a SECOND", 100, Y3, True), (840, "for one year?", 88, WHITE, True)], pulse=2,
    steps=[dict(title="$1 A DAY", col=Y1, sub="every day since the year 1", big=lambda p: f"${740 * p:,.0f},000",
                bars=[("$1 a day", "$740,000", 1.0, Y1, True)], reveal="ABOUT $740,000.", reveal_sub="2,026 years of saving."),
           dict(title="$1 A SECOND", col=Y2, sub="for just one year", big=lambda p: f"${31.6 * p:.1f} million",
                bars=[("$1 a day", "$740k", 0.023, DGREY, False), ("$1 a second", "$31.6 million", 1.0, Y2, True)], reveal="$31.6 MILLION.", reveal_sub="In 365 days."),
           dict(title="THE WINNER", col=Y3, sub="one year vs 2,026 years", big=lambda p: f"{43 * p:.0f}x more",
                bars=[("Since year 1", "$740k", 0.023, DGREY, False), ("One year", "43x more", 1.0, Y3, True)], reveal="43 TIMES MORE.", reveal_sub="Seconds beat centuries.")],
    recap=("Who's richer?", [("$1/DAY", "$740k", Y1), ("$1/SEC", "$31.6M", Y2), ("GAP", "43x", Y3)], 64),
    teaser="Add up 1 to a billion?",
    yt_vo=["One dollar a day since year one, or one dollar a second?",
           "One dollar every day since the year one: about seven hundred forty thousand dollars.",
           "One dollar every second, for just one year: thirty one point six million dollars.",
           "One single year of seconds beats more than two thousand years of days, forty three times over.",
           "Never underestimate a second.",
           "Next: add up every number from one to a billion."],
    tt_vo=["A dollar a day, or a dollar a second?", "Since year one: seven hundred forty thousand.", "One year of seconds: thirty one million.", "Forty three times more."]))
