import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("77", "soccer_field_bills", dict(
    hook=[(460, "Cover a", 84, WHITE, True), (580, "SOCCER FIELD", 110, Y1, True), (740, "in $100 bills.", 96, WHITE, True), (900, "How much is that?", 92, Y3, True)], pulse=1,
    steps=[dict(title="ONE BILL", col=Y1, sub="15.6 cm x 6.6 cm", big=lambda p: f"{97 * p:.0f} bills per m²",
                bars=[("One square meter", "about $9,700", 1.0, Y1, True)], reveal="$9,700 PER m².", reveal_sub="About 97 bills."),
           dict(title="YOUR ROOM", col=Y2, sub="a 20 m² floor", big=lambda p: f"${194 * p:,.0f},000",
                bars=[("1 m²", "$9,700", 0.05, DGREY, False), ("20 m² room", "about $194,000", 1.0, Y2, True)], reveal="$194,000.", reveal_sub="Just one room."),
           dict(title="A SOCCER FIELD", col=Y3, sub="105 m x 68 m", big=lambda p: f"${69 * p:.0f} million",
                bars=[("Your room", "$194,000", 0.01, DGREY, False), ("Soccer field", "about $69 million", 1.0, Y3, True)], reveal="$69 MILLION.", reveal_sub="Almost 700,000 bills.")],
    recap=("Covered in $100 bills:", [("1 m²", "$9,700", Y1), ("ROOM", "$194,000", Y2), ("FIELD", "$69 million", Y3)], 64),
    teaser="31 flavors, 3 scoops",
    yt_vo=["Cover a soccer field in hundred dollar bills. How much is that?",
           "One square meter takes about ninety seven bills. That's nine thousand seven hundred dollars.",
           "A twenty square meter room: about one hundred ninety four thousand dollars, just on the floor.",
           "A full soccer field, one hundred five by sixty eight meters: almost seven hundred thousand bills. About sixty nine million dollars.",
           "A very expensive carpet.",
           "Next: thirty one flavors, three scoops. How many cones?"],
    tt_vo=["A soccer field in hundred dollar bills.", "One square meter: ninety seven hundred.", "One room: almost two hundred thousand.", "The field: sixty nine million."]))
