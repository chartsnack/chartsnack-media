import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("71", "guess_test", dict(
    hook=[(460, "You GUESS", 120, Y1, True), (600, "every answer", 84, WHITE, True), (720, "on a test.", 84, WHITE, True), (880, "Chance of 100%?", 100, Y3, True)], pulse=0,
    steps=[dict(title="5 QUESTIONS", col=Y1, sub="4 options each: A B C D", big=lambda p: f"1 in {1024 * p:,.0f}",
                bars=[("5 questions", "1 in 1,024", 1.0, Y1, True)], reveal="1 IN 1,024.", reveal_sub="Possible, with luck."),
           dict(title="10 QUESTIONS", col=Y2, sub="4 x 4 x 4 ... ten times", big=lambda p: f"1 in {1.05 * p:.2f} million",
                bars=[("5 questions", "1 in 1,024", 0.01, DGREY, False), ("10 questions", "1 in 1,048,576", 1.0, Y2, True)], reveal="1 IN A MILLION.", reveal_sub="Literally."),
           dict(title="20 QUESTIONS", col=Y3, sub="every answer sheet, 1 per second", big=lambda p: f"{34800 * p:,.0f} years",
                bars=[("10 questions", "12 days", 0.01, DGREY, False), ("20 questions", "1.1 trillion = 34,800 years", 1.0, Y3, True)], reveal="34,800 YEARS.", reveal_sub="1 in 1.1 trillion.")],
    recap=("All guessed right:", [("5 Q", "1 in 1,024", Y1), ("10 Q", "1 in 1 million", Y2), ("20 Q", "1 in 1.1 trillion", Y3)], 64),
    teaser="Every possible photo",
    yt_vo=["You guess every answer on a test. Chance of a perfect score?",
           "Five questions with four options each: one in one thousand twenty four. Possible with luck.",
           "Ten questions: one in about a million. Literally one in a million.",
           "Twenty questions: one in one point one trillion. Filling in every answer sheet at one per second takes thirty four thousand eight hundred years.",
           "Maybe just study.",
           "Next: how many photos are even possible?"],
    tt_vo=["You guess every answer on a test.", "Five questions: one in a thousand.", "Ten: one in a million.", "Twenty: one in a trillion."]))
