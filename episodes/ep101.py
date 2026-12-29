import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("101", "fibonacci_rabbits", dict(
    hook=[(460, "Start with", 84, WHITE, True), (580, "2 RABBITS.", 116, Y1, True), (740, "How many after", 84, WHITE, True), (880, "5 years?", 120, Y3, True)], pulse=1,
    steps=[dict(title="1 YEAR", col=Y1, sub="Fibonacci's famous puzzle", big=lambda p: f"{144 * p:.0f} pairs",
                bars=[("Start", "1 pair", 0.007, DGREY, False), ("1 year", "144 pairs", 1.0, Y1, True)], reveal="144 PAIRS.", reveal_sub="Every pair: a new pair each month."),
           dict(title="2 YEARS", col=Y2, sub="no rabbit ever dies", big=lambda p: f"{46368 * p:,.0f} pairs",
                bars=[("1 year", "144", 0.003, DGREY, False), ("2 years", "46,368 pairs", 1.0, Y2, True)], reveal="46,368 PAIRS.", reveal_sub="A small town of rabbits."),
           dict(title="5 YEARS", col=Y3, sub="same rule", big=lambda p: f"{1.5 * p:.1f} trillion",
                bars=[("Humans on Earth", "8.2 billion", 0.005, DGREY, False), ("5 years", "1.5 trillion pairs", 1.0, Y3, True)], reveal="1.5 TRILLION.", reveal_sub="Pairs. 190 for every human.")],
    recap=("Fibonacci rabbits:", [("1 YEAR", "144", Y1), ("2 YEARS", "46,368", Y2), ("5 YEARS", "1.5 T", Y3)], 64),
    teaser="$1 lemonade millionaire?",
    yt_vo=["Start with two rabbits. How many after five years?",
           "In Fibonacci's famous puzzle, every pair has a new pair each month. After one year: one hundred forty four pairs.",
           "After two years: forty six thousand three hundred sixty eight pairs.",
           "After five years: one point five trillion pairs. That's about one hundred ninety pairs for every person on Earth.",
           "That's Fibonacci.",
           "Next: how many one dollar lemonades make a millionaire?"],
    tt_vo=["Two rabbits. How many in five years?", "One year: one hundred forty four pairs.", "Two years: forty six thousand.", "Five years: one point five trillion."]))
