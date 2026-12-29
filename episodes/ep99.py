import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("99", "one_percent", dict(
    hook=[(460, "Get 1% BETTER", 104, Y1, True), (600, "every single day.", 84, WHITE, True), (760, "Where are you", 84, WHITE, True), (880, "in a year?", 116, Y3, True)], pulse=0,
    steps=[dict(title="30 DAYS", col=Y1, sub="1.01 x 1.01 x 1.01 ...", big=lambda p: f"{1 + 0.35 * p:.2f}x",
                bars=[("Start", "1x", 0.74, DGREY, False), ("30 days", "1.35x", 1.0, Y1, True)], reveal="1.35x.", reveal_sub="Barely noticeable."),
           dict(title="ONE YEAR", col=Y2, sub="365 days of 1%", big=lambda p: f"{1 + 36.8 * p:.1f}x",
                bars=[("30 days", "1.35x", 0.036, DGREY, False), ("1 year", "37.8x", 1.0, Y2, True)], reveal="37.8x BETTER.", reveal_sub="Small steps compound."),
           dict(title="1% WORSE", col=Y3, sub="0.99 every day for a year", big=lambda p: f"{1 - 0.97 * p:.2f}x",
                bars=[("Start", "1x", 1.0, DGREY, False), ("1% worse", "0.03x", 0.03, Y3, True)], reveal="0.03x.", reveal_sub="Almost nothing left.")],
    recap=("After one year:", [("+1%/DAY", "37.8x", Y1), ("30 DAYS", "1.35x", Y2), ("-1%/DAY", "0.03x", Y3)], 64),
    teaser="$100 under the mattress?",
    yt_vo=["Get one percent better every day. Where are you in a year?",
           "After thirty days, you're only one point three five times better. You barely notice.",
           "After a full year: thirty seven point eight times better. That's compounding.",
           "But one percent worse every day, for a year, leaves you at zero point zero three. Almost nothing.",
           "Tiny changes, giant results.",
           "Next: what happens to one hundred dollars under the mattress?"],
    tt_vo=["One percent better every day.", "Thirty days: barely noticeable.", "One year: thirty eight times better.", "One percent worse: almost zero."]))
