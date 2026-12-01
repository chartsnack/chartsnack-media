import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("76", "fifteen_puzzle", dict(
    hook=[(460, "The little", 84, WHITE, True), (580, "SLIDING PUZZLE.", 104, Y1, True), (760, "How many positions", 80, WHITE, True), (880, "can it have?", 100, Y3, True)], pulse=1,
    steps=[dict(title="3 x 3 PUZZLE", col=Y1, sub="8 tiles, reachable positions", big=lambda p: f"{181440 * p:,.0f}",
                bars=[("8-puzzle", "181,440", 1.0, Y1, True)], reveal="181,440.", reveal_sub="Two days at one per second."),
           dict(title="4 x 4 PUZZLE", col=Y2, sub="15 tiles: 16! / 2", big=lambda p: f"{10.46 * p:.2f} trillion",
                bars=[("8-puzzle", "181,440", 0.01, DGREY, False), ("15-puzzle", "10.46 trillion", 1.0, Y2, True)], reveal="10.46 TRILLION.", reveal_sub="Only half of all orders work."),
           dict(title="ONE PER SECOND", col=Y3, sub="every 15-puzzle position", big=lambda p: f"{331500 * p:,.0f} years",
                bars=[("Since the pyramids", "4,500 years", 0.014, DGREY, False), ("All positions", "331,500 years", 1.0, Y3, True)], reveal="331,500 YEARS.", reveal_sub="Nonstop sliding.")],
    recap=("Sliding puzzles:", [("3 x 3", "181,440", Y1), ("4 x 4", "10.46 trillion", Y2), ("1 PER SECOND", "331,500 years", Y3)], 64),
    teaser="Cover a soccer field in $100 bills",
    yt_vo=["The little sliding puzzle. How many positions can it have?",
           "The small three by three version has one hundred eighty one thousand four hundred forty reachable positions.",
           "The classic fifteen puzzle: ten point four six trillion. And that's only half of all orders, the other half can't be solved.",
           "Seeing every position at one per second takes three hundred thirty one thousand years. Nonstop.",
           "A toy in your pocket. A number from space.",
           "Next: cover a soccer field in hundred dollar bills."],
    tt_vo=["How many positions does this puzzle have?", "Three by three: one hundred eighty thousand.", "Four by four: ten trillion.", "One per second: three hundred thousand years."]))
