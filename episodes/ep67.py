import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("67", "dollar_per_word", dict(
    hook=[(460, "Get $1", 120, Y1, True), (600, "for every WORD", 92, WHITE, True), (740, "you say out loud.", 80, WHITE, True), (900, "How rich are you?", 92, Y3, True)], pulse=0,
    steps=[dict(title="ONE DAY", col=Y1, sub="about 16,000 words, study average", big=lambda p: f"${16000 * p:,.0f}",
                bars=[("One day", "$16,000", 1.0, Y1, True)], reveal="$16,000 A DAY.", reveal_sub="Just for talking."),
           dict(title="ONE YEAR", col=Y2, sub="365 days of talking", big=lambda p: f"${5.84 * p:.2f} million",
                bars=[("One day", "$16,000", 0.01, DGREY, False), ("One year", "$5.84 million", 1.0, Y2, True)], reveal="$5.84 MILLION.", reveal_sub="Every year."),
           dict(title="60 YEARS", col=Y3, sub="a lifetime of conversations", big=lambda p: f"${350 * p:.0f} million",
                bars=[("One year", "$5.84 million", 0.017, DGREY, False), ("60 years", "$350 million", 1.0, Y3, True)], reveal="$350 MILLION.", reveal_sub="350 million words.")],
    recap=("$1 per word:", [("DAY", "$16,000", Y1), ("YEAR", "$5.84 million", Y2), ("60 YEARS", "$350 million", Y3)], 64),
    teaser="Shuffle a playlist of 20 songs",
    yt_vo=["One dollar for every word you say. How rich are you?",
           "Studies found people speak about sixteen thousand words a day. That's sixteen thousand dollars a day.",
           "Talk like that for a year, and you have five point eight four million dollars.",
           "Over sixty years of talking: three hundred fifty million words. And three hundred fifty million dollars.",
           "Talk is cheap? Not here.",
           "Next: how many ways can you shuffle twenty songs?"],
    tt_vo=["One dollar for every word you say.", "Sixteen thousand dollars a day.", "Almost six million a year.", "Three hundred fifty million in a life."]))
