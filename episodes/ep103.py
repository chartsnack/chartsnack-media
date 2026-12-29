import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("103", "history_overlaps", dict(
    hook=[(460, "Were MAMMOTHS", 104, Y1, True), (600, "still alive when", 84, WHITE, True), (740, "the PYRAMIDS", 104, Y3, True), (880, "were built?", 88, WHITE, True)], pulse=0,
    steps=[dict(title="MAMMOTHS", col=Y1, sub="Great Pyramid: about 2560 BC", big=lambda p: f"{4000 * p:,.0f} years ago",
                bars=[("Great Pyramid", "~4,580 years ago", 1.0, DGREY, False), ("Last mammoths", "~4,000 years ago", 0.87, Y1, True)], reveal="YES.", reveal_sub="Still around ~500 years after it was built."),
           dict(title="OXFORD", col=Y2, sub="teaching since 1096", big=lambda p: f"{229 * p:.0f} years",
                bars=[("Oxford", "1096", 1.0, Y2, True), ("Aztec capital", "1325", 0.75, DGREY, False)], reveal="229 YEARS OLDER.", reveal_sub="Oxford is older than the Aztec capital."),
           dict(title="THE FAX", col=Y3, sub="patented in 1843", big=lambda p: f"{33 * p:.0f} years",
                bars=[("Fax machine", "1843", 1.0, Y3, True), ("Telephone", "1876", 0.81, DGREY, False)], reveal="33 YEARS EARLIER.", reveal_sub="The fax came before the phone.")],
    recap=("History overlaps:", [("MAMMOTHS", "after pyramids", Y1), ("OXFORD", "before Aztecs", Y2), ("FAX", "before phone", Y3)], 52),
    teaser="Fibonacci's rabbits",
    yt_vo=["Were mammoths still alive when the pyramids were built?",
           "Yes. The Great Pyramid was built around four thousand five hundred years ago. The last mammoths lived until about four thousand years ago.",
           "Oxford University was teaching students in ten ninety six, more than two hundred years before the Aztecs founded their capital.",
           "And the fax machine was patented in eighteen forty three. Thirty three years before the telephone.",
           "History overlaps more than you think.",
           "Next: how fast do Fibonacci's rabbits multiply?"],
    tt_vo=["Mammoths and pyramids at the same time?", "Yes. Mammoths came later.", "Oxford is older than the Aztecs.", "The fax is older than the phone."]))
