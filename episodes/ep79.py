import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("79", "googolplex", dict(
    hook=[(460, "A GOOGOL", 120, Y1, True), (600, "is easy to write.", 80, WHITE, True), (740, "But a", 80, WHITE, True), (880, "GOOGOLPLEX?", 120, Y3, True)], pulse=3,
    steps=[dict(title="A GOOGOL", col=Y1, sub="1 followed by 100 zeros", big=lambda p: f"{100 * p:.0f} seconds",
                bars=[("Writing it", "1 digit per second", 1.0, Y1, True)], reveal="100 SECONDS.", reveal_sub="Done before your coffee cools."),
           dict(title="A GOOGOLPLEX", col=Y2, sub="1 followed by a GOOGOL zeros", big=lambda p: f"10^{92 * p:.0f} years",
                bars=[("Age of the universe", "13.8 billion years", 0.1, DGREY, False), ("Writing it", "3 x 10^92 years", 1.0, Y2, True)], reveal="3 x 10^92 YEARS.", reveal_sub="At one zero per second."),
           dict(title="NO ROOM", col=Y3, sub="one zero on every atom?", big=lambda p: f"10^{80 * p:.0f} atoms",
                bars=[("Atoms in the universe", "about 10^80", 0.01, DGREY, False), ("Zeros needed", "10^100", 1.0, Y3, True)], reveal="IMPOSSIBLE.", reveal_sub="Not enough atoms in the universe.")],
    recap=("Writing it down:", [("GOOGOL", "100 seconds", Y1), ("GOOGOLPLEX", "3 x 10^92 years", Y2), ("ON ATOMS", "impossible", Y3)], 64),
    teaser="Double your steps every day",
    yt_vo=["A googol is easy to write. But a googolplex?",
           "A googol is a one with a hundred zeros. At one digit per second, you write it in a hundred seconds.",
           "A googolplex is a one followed by a googol zeros. At one zero per second, that's three times ten to the ninety two years.",
           "Even writing one zero on every atom in the universe wouldn't be enough. There are only about ten to the eighty atoms.",
           "A number you can name, but never write.",
           "Next: double your steps every day. Where do you end up?"],
    tt_vo=["Can you write a googolplex?", "A googol: one hundred seconds.", "A googolplex: ten to the ninety two years.", "Not enough atoms in the universe."]))
