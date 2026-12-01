import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("68", "playlist_shuffle", dict(
    hook=[(460, "Your playlist:", 84, WHITE, True), (600, "20 SONGS.", 130, Y1, True), (780, "How many shuffle", 80, WHITE, True), (900, "ORDERS are there?", 96, Y3, True)], pulse=1,
    steps=[dict(title="5 SONGS", col=Y1, sub="5 x 4 x 3 x 2 x 1", big=lambda p: f"{120 * p:.0f} orders",
                bars=[("5 songs", "120 orders", 1.0, Y1, True)], reveal="120 ORDERS.", reveal_sub="Easy to try them all."),
           dict(title="10 SONGS", col=Y2, sub="10 factorial", big=lambda p: f"{3628800 * p:,.0f}",
                bars=[("5 songs", "120", 0.01, DGREY, False), ("10 songs", "3,628,800 orders", 1.0, Y2, True)], reveal="3.6 MILLION.", reveal_sub="Just from 10 songs."),
           dict(title="20 SONGS", col=Y3, sub="one new order per second", big=lambda p: f"{77 * p:.0f} billion years",
                bars=[("Age of the universe", "13.8 billion years", 0.18, DGREY, False), ("20 songs, every order", "77 billion years", 1.0, Y3, True)], reveal="77 BILLION YEARS.", reveal_sub="2.4 quintillion orders.")],
    recap=("Shuffle orders:", [("5 SONGS", "120", Y1), ("10 SONGS", "3.6 million", Y2), ("20 SONGS", "2.4 quintillion", Y3)], 64),
    teaser="Walk around the whole Earth",
    yt_vo=["Your playlist has twenty songs. How many shuffle orders are there?",
           "Five songs can play in one hundred twenty different orders. Easy to try them all.",
           "Ten songs already have three point six million orders.",
           "Twenty songs: two point four quintillion orders. Trying one per second takes seventy seven billion years. Five times the age of the universe.",
           "Press shuffle. It's probably a brand new order.",
           "Next: how long to walk around the Earth?"],
    tt_vo=["Twenty songs. How many orders?", "Five songs: one hundred twenty.", "Ten songs: three point six million.", "Twenty songs: two point four quintillion."]))
