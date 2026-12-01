import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("70", "pizza_toppings", dict(
    hook=[(460, "A new pizza", 92, WHITE, True), (580, "EVERY DAY.", 120, Y1, True), (760, "Never the same toppings.", 72, WHITE, True), (880, "How long can you go?", 86, Y3, True)], pulse=1,
    steps=[dict(title="10 TOPPINGS", col=Y1, sub="each one: on or off", big=lambda p: f"{1024 * p:,.0f} pizzas",
                bars=[("Combos", "1,024 = 2.8 years", 1.0, Y1, True)], reveal="2.8 YEARS.", reveal_sub="1,024 different pizzas."),
           dict(title="20 TOPPINGS", col=Y2, sub="one pizza per day", big=lambda p: f"{2873 * p:,.0f} years",
                bars=[("10 toppings", "2.8 years", 0.01, DGREY, False), ("20 toppings", "1,048,576 = 2,873 years", 1.0, Y2, True)], reveal="2,873 YEARS.", reveal_sub="Over a million pizzas."),
           dict(title="40 TOPPINGS", col=Y3, sub="one pizza per day", big=lambda p: f"{3 * p:.1f} billion years",
                bars=[("20 toppings", "2,873 years", 0.01, DGREY, False), ("40 toppings", "1.1 trillion = 3 billion years", 1.0, Y3, True)], reveal="3 BILLION YEARS.", reveal_sub="Two thirds of Earth's age.")],
    recap=("One pizza a day:", [("10 TOPPINGS", "2.8 years", Y1), ("20 TOPPINGS", "2,873 years", Y2), ("40 TOPPINGS", "3 billion y", Y3)], 64),
    teaser="Guess every answer on a test",
    yt_vo=["A new pizza every day, never the same. How long?",
           "With ten toppings, each one on or off, there are one thousand twenty four pizzas. That lasts two point eight years.",
           "Twenty toppings: over a million different pizzas. One a day takes two thousand eight hundred seventy three years.",
           "Forty toppings: one point one trillion pizzas. That's three billion years. Two thirds of Earth's age.",
           "Every topping doubles the menu.",
           "Next: what if you guess every answer on a test?"],
    tt_vo=["A new pizza every single day.", "Ten toppings: almost three years.", "Twenty: almost three thousand years.", "Forty: three billion years."]))
