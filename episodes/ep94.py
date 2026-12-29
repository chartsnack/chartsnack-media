import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("94", "change_for_a_dollar", dict(
    hook=[(460, "Pennies, nickels,", 88, WHITE, True), (580, "dimes, quarters...", 88, WHITE, True), (740, "How many ways", 88, Y1, True), (880, "to make $1?", 116, Y3, True)], pulse=3,
    steps=[dict(title="10 CENTS", col=Y1, sub="any mix of coins", big=lambda p: f"{4 * p:.0f} ways",
                bars=[("10 cents", "4 ways", 1.0, Y1, True)], reveal="4 WAYS.", reveal_sub="Easy to list by hand."),
           dict(title="25 CENTS", col=Y2, sub="any mix of coins", big=lambda p: f"{13 * p:.0f} ways",
                bars=[("10 cents", "4", 0.31, DGREY, False), ("25 cents", "13 ways", 1.0, Y2, True)], reveal="13 WAYS.", reveal_sub="Already getting messy."),
           dict(title="1 DOLLAR", col=Y3, sub="1c, 5c, 10c, 25c, 50c", big=lambda p: f"{292 * p:.0f} ways",
                bars=[("25 cents", "13", 0.045, DGREY, False), ("1 dollar", "292 ways", 1.0, Y3, True)], reveal="292 WAYS.", reveal_sub="293 if you count the $1 coin.")],
    recap=("Ways to make change:", [("10c", "4", Y1), ("25c", "13", Y2), ("$1", "292", Y3)], 64),
    teaser="How many squares on a chessboard?",
    yt_vo=["Pennies, nickels, dimes, quarters. How many ways to make one dollar?",
           "Ten cents: just four ways. A dime, two nickels, a nickel and five pennies, or ten pennies.",
           "A quarter: thirteen different ways. Already hard to keep track.",
           "One dollar, with pennies, nickels, dimes, quarters and half dollars: two hundred ninety two different ways. Count the one dollar coin too, and it's two hundred ninety three.",
           "Small amounts, lots of ways.",
           "Next: how many squares are on a chessboard? It's not sixty four."],
    tt_vo=["How many ways to make one dollar?", "Ten cents: four ways.", "A quarter: thirteen.", "A dollar: two hundred ninety two."]))
