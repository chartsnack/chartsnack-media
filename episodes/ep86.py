import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("86", "days_since_year1", dict(
    hook=[(460, "How many DAYS", 104, Y1, True), (600, "have passed", 84, WHITE, True), (740, "since the year 1?", 92, WHITE, True), (900, "Fewer than you think.", 80, Y3, True)], pulse=0,
    steps=[dict(title="YOUR LIFE", col=Y1, sub="if you're 30", big=lambda p: f"{10957 * p:,.0f} days",
                bars=[("30 years", "about 11,000 days", 1.0, Y1, True)], reveal="11,000 DAYS.", reveal_sub="That's all."),
           dict(title="SINCE COLUMBUS", col=Y2, sub="1492", big=lambda p: f"{195000 * p:,.0f} days",
                bars=[("Your life", "11,000", 0.06, DGREY, False), ("Since 1492", "about 195,000 days", 1.0, Y2, True)], reveal="195,000 DAYS.", reveal_sub="Not even a quarter million."),
           dict(title="SINCE THE YEAR 1", col=Y3, sub="about 2,026 years", big=lambda p: f"{740000 * p:,.0f} days",
                bars=[("Since 1492", "195,000", 0.26, DGREY, False), ("Since year 1", "about 740,000 days", 1.0, Y3, True)], reveal="740,000 DAYS.", reveal_sub="Not even one million.")],
    recap=("Days ago:", [("YOUR LIFE", "~11,000", Y1), ("COLUMBUS", "~195,000", Y2), ("YEAR 1", "~740,000", Y3)], 64),
    teaser="How many 5-letter words exist?",
    yt_vo=["How many days since the year one? Fewer than you think.",
           "If you're thirty, you've lived about eleven thousand days. That's all.",
           "Since Columbus sailed in fourteen ninety two: about one hundred ninety five thousand days.",
           "And since the year one: only about seven hundred forty thousand days. Not even a million. One million days ago was around seven hundred B C.",
           "History is closer than it feels.",
           "Next: how many five letter words could exist?"],
    tt_vo=["Days since the year one?", "Your life: eleven thousand.", "Since Columbus: one ninety five thousand.", "Since year one: not even a million."]))
