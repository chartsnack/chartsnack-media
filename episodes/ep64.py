import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("64", "minecraft_seeds", dict(
    hook=[(460, "Every Minecraft world", 80, WHITE, True), (580, "comes from a SEED.", 84, Y1, True), (760, "Could you visit", 80, WHITE, True), (880, "ALL of them?", 120, Y3, True)], pulse=3,
    steps=[dict(title="POSSIBLE SEEDS", col=Y1, sub="Java Edition: 2^64", big=lambda p: f"{18.4 * p:.1f} quintillion",
                bars=[("Seeds", "18,446,744,073,709,551,616", 1.0, Y1, True)], reveal="18.4 QUINTILLION.", reveal_sub="2 to the power of 64."),
           dict(title="1 WORLD PER SECOND", col=Y2, sub="no breaks, no sleep", big=lambda p: f"{584 * p:.0f} billion years",
                bars=[("One year", "31.6 million worlds", 0.01, DGREY, False), ("All seeds", "584 billion years", 1.0, Y2, True)], reveal="584 BILLION YEARS.", reveal_sub="Just a one second peek each."),
           dict(title="VS THE UNIVERSE", col=Y3, sub="13.8 billion years old", big=lambda p: f"{42 * p:.0f} times",
                bars=[("Age of the universe", "13.8 billion years", 0.024, DGREY, False), ("Visiting every seed", "42 x longer", 1.0, Y3, True)], reveal="42 TIMES.", reveal_sub="The age of the universe.")],
    recap=("Every Minecraft seed:", [("SEEDS", "18.4 quintillion", Y1), ("1 PER SECOND", "584 billion y", Y2), ("VS UNIVERSE", "42 x", Y3)], 64),
    teaser="How many ants per human?",
    yt_vo=["Every Minecraft world comes from a seed. Could you visit them all?",
           "Minecraft Java has two to the sixty four possible seeds. That's about eighteen point four quintillion.",
           "Visit one world per second, nonstop. It would take five hundred eighty four billion years.",
           "That's forty two times the age of the universe. For a one second peek at each world.",
           "One game. Endless worlds.",
           "Next: how many ants are there for every human?"],
    tt_vo=["Could you visit every Minecraft world?", "Eighteen quintillion seeds.", "One per second: five hundred billion years.", "Forty two times the universe."]))
