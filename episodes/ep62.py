import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("62", "go_positions", dict(
    hook=[(460, "Chess is complicated.", 80, WHITE, True), (600, "But the game GO", 92, Y2, True), (740, "has more positions", 80, WHITE, True), (900, "than the UNIVERSE?", 94, Y3, True)], pulse=3,
    steps=[dict(title="CHESS", col=Y1, sub="legal positions, about", big=lambda p: f"10^{44 * p:.0f}",
                bars=[("Chess positions", "about 10^44", 1.0, Y1, True)], reveal="10^44 POSITIONS.", reveal_sub="A 1 with 44 zeros."),
           dict(title="ATOMS IN THE UNIVERSE", col=Y2, sub="observable universe, estimate", big=lambda p: f"10^{80 * p:.0f}",
                bars=[("Chess", "10^44", 0.55, DGREY, False), ("Atoms in the universe", "10^80", 1.0, Y2, True)], reveal="10^80 ATOMS.", reveal_sub="36 more zeros than chess."),
           dict(title="GO, 19 x 19 BOARD", col=Y3, sub="legal positions, computed 2016", big=lambda p: f"2 x 10^{170 * p:.0f}",
                bars=[("Atoms in the universe", "10^80", 0.47, DGREY, False), ("Go positions", "2 x 10^170", 1.0, Y3, True)], reveal="2 x 10^170.", reveal_sub="Way beyond every atom.")],
    recap=("Possible positions:", [("CHESS", "~10^44", Y1), ("ATOMS", "~10^80", Y2), ("GO", "~2 x 10^170", Y3)], 64),
    teaser="Get paid $1 for every step",
    yt_vo=["Does the game Go have more positions than the universe?",
           "Chess has about ten to the forty four legal positions. A one with forty four zeros.",
           "The whole observable universe has about ten to the eighty atoms. Thirty six more zeros.",
           "Go, on a nineteen by nineteen board, has about two times ten to the one hundred seventy legal positions. Far beyond every atom.",
           "Simple stones. Endless games.",
           "Next: get paid one dollar for every step."],
    tt_vo=["Go has more positions than the universe?", "Chess: ten to the forty four.", "Atoms in the universe: ten to the eighty.", "Go: ten to the one hundred seventy."]))
