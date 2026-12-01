import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("66", "handshakes", dict(
    hook=[(460, "Everyone on Earth", 84, WHITE, True), (580, "shakes hands with", 80, WHITE, True), (720, "EVERYONE.", 130, Y1, True), (900, "How long?", 104, Y3, True)], pulse=2,
    steps=[dict(title="A ROOM OF 30", col=Y1, sub="everyone shakes once", big=lambda p: f"{435 * p:.0f} handshakes",
                bars=[("30 people", "435 handshakes", 1.0, Y1, True)], reveal="435 HANDSHAKES.", reveal_sub="About 7 minutes, 1 per second."),
           dict(title="A STADIUM OF 50,000", col=Y2, sub="one handshake per second", big=lambda p: f"{40 * p:.0f} years",
                bars=[("Room of 30", "7 minutes", 0.01, DGREY, False), ("Stadium", "1.25 billion = 40 years", 1.0, Y2, True)], reveal="40 YEARS.", reveal_sub="1.25 billion handshakes."),
           dict(title="ALL 8.2 BILLION", col=Y3, sub="one handshake per second", big=lambda p: f"{1.07 * p:.2f} trillion years",big_size=86,
                bars=[("Stadium", "40 years", 0.01, DGREY, False), ("Everyone on Earth", "1.07 trillion years", 1.0, Y3, True)], reveal="1 TRILLION YEARS.", reveal_sub="77 x the age of the universe.")],
    recap=("Everyone shakes hands:", [("30 PEOPLE", "7 minutes", Y1), ("50,000", "40 years", Y2), ("EVERYONE", "1 trillion years", Y3)], 64),
    teaser="$1 for every word you say",
    yt_vo=["Everyone on Earth shakes hands with everyone. How long does it take?",
           "In a room of thirty people, that's four hundred thirty five handshakes. About seven minutes at one per second.",
           "A stadium of fifty thousand: one point two five billion handshakes. Forty years, one after another.",
           "All eight point two billion people: thirty three quintillion handshakes. About one trillion years. Seventy seven times the age of the universe.",
           "Nice to meet you. Again and again.",
           "Next: get one dollar for every word you say."],
    tt_vo=["Everyone shakes hands with everyone.", "Thirty people: seven minutes.", "A stadium: forty years.", "Everyone: a trillion years."]))
