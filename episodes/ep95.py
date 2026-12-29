import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("95", "chessboard_squares", dict(
    hook=[(460, "How many SQUARES", 100, Y1, True), (600, "are on a", 84, WHITE, True), (740, "chessboard?", 112, WHITE, True), (900, "It's NOT 64.", 96, Y3, True)], pulse=3,
    steps=[dict(title="2 x 2 BOARD", col=Y1, sub="count every size", big=lambda p: f"{5 * p:.0f} squares",
                bars=[("Small 1x1", "4", 0.8, DGREY, False), ("Total", "5 squares", 1.0, Y1, True)], reveal="5 SQUARES.", reveal_sub="4 small + 1 big."),
           dict(title="4 x 4 BOARD", col=Y2, sub="16 + 9 + 4 + 1", big=lambda p: f"{30 * p:.0f} squares",
                bars=[("Small 1x1", "16", 0.53, DGREY, False), ("Total", "30 squares", 1.0, Y2, True)], reveal="30 SQUARES.", reveal_sub="Almost double."),
           dict(title="8 x 8 CHESSBOARD", col=Y3, sub="64 + 49 + 36 + ... + 1", big=lambda p: f"{204 * p:.0f} squares",
                bars=[("Small 1x1", "64", 0.31, DGREY, False), ("Total", "204 squares", 1.0, Y3, True)], reveal="204 SQUARES.", reveal_sub="And 1,296 rectangles.")],
    recap=("Squares on a board:", [("2 x 2", "5", Y1), ("4 x 4", "30", Y2), ("8 x 8", "204", Y3)], 64),
    teaser="A new chart snack tomorrow",
    yt_vo=["How many squares are on a chessboard? It's not sixty four.",
           "A two by two board: four small squares, plus one big one. Five.",
           "Four by four: sixteen, plus nine, plus four, plus one. Thirty squares.",
           "The real chessboard: sixty four, plus forty nine, plus thirty six, all the way down to one. Two hundred four squares. And one thousand two hundred ninety six rectangles.",
           "Look closer, there's always more.",
           "See you at the next chart snack."],
    tt_vo=["How many squares on a chessboard?", "Two by two: five.", "Four by four: thirty.", "Chessboard: two hundred four."]))
