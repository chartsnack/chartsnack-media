import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("90", "spend_in_a_day", dict(
    hook=[(460, "Spend $1 TRILLION", 100, Y1, True), (600, "in just ONE day.", 88, WHITE, True), (760, "How much", 84, WHITE, True), (880, "per second?", 112, Y3, True)], pulse=0,
    steps=[dict(title="$1 MILLION", col=Y1, sub="spent in 24 hours", big=lambda p: f"${11.57 * p:,.2f} / sec",
                bars=[("$1 million", "$11.57 / sec", 1.0, Y1, True)], reveal="$11.57 A SECOND.", reveal_sub="Nonstop, all day and all night."),
           dict(title="$1 BILLION", col=Y2, sub="spent in 24 hours", big=lambda p: f"${11574 * p:,.0f} / sec",
                bars=[("$1 million", "$11.57", 0.001, DGREY, False), ("$1 billion", "$11,574 / sec", 1.0, Y2, True)], reveal="$11,574 A SECOND.", reveal_sub="That's $694,444 every minute."),
           dict(title="$1 TRILLION", col=Y3, sub="spent in 24 hours", big=lambda p: f"${11.57 * p:,.2f} M / sec", big_size=96,
                bars=[("$1 billion", "$11,574", 0.001, DGREY, False), ("$1 trillion", "$11.6 MILLION / sec", 1.0, Y3, True)], reveal="$11.6 MILLION.", reveal_sub="Every. Single. Second.")],
    recap=("Spend it in 1 day:", [("$1M", "$11.57/s", Y1), ("$1B", "$11,574/s", Y2), ("$1T", "$11.6M/s", Y3)], 64),
    teaser="How many routes across a city?",
    yt_vo=["Spend one trillion dollars in one day. How much per second?",
           "One million dollars in twenty four hours: eleven dollars fifty seven, every second.",
           "One billion: eleven thousand five hundred seventy four dollars a second. Almost seven hundred thousand a minute.",
           "One trillion: eleven point six million dollars, every single second, for a whole day and night.",
           "A billion is big. A trillion is absurd.",
           "Next: how many different routes across a city?"],
    tt_vo=["Spend a trillion dollars in one day.", "A million: eleven dollars a second.", "A billion: eleven thousand a second.", "A trillion: eleven million a second."]))
