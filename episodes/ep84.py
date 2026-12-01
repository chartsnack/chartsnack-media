import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("84", "your_birthday", dict(
    hook=[(460, "How many people", 88, WHITE, True), (600, "until someone shares", 80, WHITE, True), (740, "YOUR birthday?", 110, Y1, True), (900, "Guess first.", 84, Y3, True)], pulse=2,
    steps=[dict(title="ONE STRANGER", col=Y1, sub="same day as you", big=lambda p: f"1 in {365 * p:.0f}",
                bars=[("One person", "1 in 365", 1.0, Y1, True)], reveal="1 IN 365.", reveal_sub="Ignoring leap years."),
           dict(title="ANY TWO PEOPLE", col=Y2, sub="50 % chance of a shared birthday", big=lambda p: f"{23 * p:.0f} people",
                bars=[("Any pair matches", "23 people", 1.0, Y2, True)], reveal="23 PEOPLE.", reveal_sub="The famous birthday paradox."),
           dict(title="YOUR BIRTHDAY", col=Y3, sub="50 % chance someone matches YOU", big=lambda p: f"{253 * p:.0f} people",
                bars=[("Any pair", "23 people", 0.09, DGREY, False), ("Matching you", "253 people", 1.0, Y3, True)], reveal="253 PEOPLE.", reveal_sub="11 times more.")],
    recap=("50 % chance:", [("ANY PAIR", "23 people", Y2), ("MATCHING YOU", "253 people", Y3), ("ONE PERSON", "1 in 365", Y1)], 64),
    teaser="Stack $100 bills to the Moon",
    yt_vo=["How many people until someone shares your birthday? Guess first.",
           "One random stranger has a one in three hundred sixty five chance.",
           "For any two people in a room to share a birthday, you only need twenty three people for a fifty percent chance.",
           "But for someone to share your birthday, you need two hundred fifty three people. Eleven times more.",
           "Any match is easy. Your match is hard.",
           "Next: how much money reaches the Moon?"],
    tt_vo=["Who shares your birthday?", "One stranger: one in three sixty five.", "Any pair: twenty three people.", "Your birthday: two hundred fifty three."]))
