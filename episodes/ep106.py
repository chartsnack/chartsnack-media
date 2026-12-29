import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("106", "lemonade_million", dict(
    hook=[(460, "Sell lemonade", 92, WHITE, True), (580, "for $1 a cup.", 100, Y1, True), (740, "How many cups", 84, WHITE, True), (880, "for $1 MILLION?", 104, Y3, True)], pulse=3,
    steps=[dict(title="IN 1 YEAR", col=Y1, sub="1 million cups total", big=lambda p: f"{2740 * p:,.0f} a day",
                bars=[("In 1 year", "2,740 cups/day", 1.0, Y1, True)], reveal="2,740 A DAY.", reveal_sub="Every day, all year."),
           dict(title="IN 10 YEARS", col=Y2, sub="1 million cups total", big=lambda p: f"{274 * p:.0f} a day",
                bars=[("1 year", "2,740", 1.0, DGREY, False), ("10 years", "274 cups/day", 0.1, Y2, True)], reveal="274 A DAY.", reveal_sub="One every 3 minutes, 14 hours a day."),
           dict(title="IN 30 YEARS", col=Y3, sub="1 million cups total", big=lambda p: f"{91 * p:.0f} a day",
                bars=[("10 years", "274", 1.0, DGREY, False), ("30 years", "91 cups/day", 0.33, Y3, True)], reveal="91 A DAY.", reveal_sub="Before any costs.")],
    recap=("$1M in lemonade:", [("1 YEAR", "2,740/day", Y1), ("10 YEARS", "274/day", Y2), ("30 YEARS", "91/day", Y3)], 60),
    teaser="Full moons in a lifetime?",
    yt_vo=["Sell lemonade for one dollar. How many cups for a million?",
           "A million dollars means a million cups. In one year, that's two thousand seven hundred forty cups every single day.",
           "Over ten years: two hundred seventy four cups a day.",
           "Over thirty years: ninety one cups a day. And that's before paying for lemons and sugar.",
           "A million is a lot of lemonade.",
           "Next: how many full moons will you see in your life?"],
    tt_vo=["One dollar lemonade. A million?", "One year: twenty seven hundred a day.", "Ten years: two hundred seventy four.", "Thirty years: ninety one a day."]))
