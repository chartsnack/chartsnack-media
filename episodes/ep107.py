import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("107", "dollar_per_cell", dict(
    hook=[(460, "Get $1 for", 92, WHITE, True), (600, "every CELL", 116, Y1, True), (740, "in your body.", 92, WHITE, True), (880, "How rich?", 116, Y3, True)], pulse=1,
    steps=[dict(title="$1 PER HAIR", col=Y1, sub="about 100,000 on your head", big=lambda p: f"${100000 * p:,.0f}",
                bars=[("Hairs", "$100,000", 1.0, Y1, True)], reveal="$100,000.", reveal_sub="Not bad for a haircut."),
           dict(title="$1 PER NEURON", col=Y2, sub="about 86 billion in your brain", big=lambda p: f"${86 * p:.0f} billion",
                bars=[("Hairs", "$100k", 0.001, DGREY, False), ("Neurons", "$86 billion", 1.0, Y2, True)], reveal="$86 BILLION.", reveal_sub="Billionaire by thinking."),
           dict(title="$1 PER CELL", col=Y3, sub="about 30 trillion in your body", big=lambda p: f"${30 * p:.0f} trillion",
                bars=[("Neurons", "$86 B", 0.003, DGREY, False), ("Cells", "$30 TRILLION", 1.0, Y3, True)], reveal="$30 TRILLION.", reveal_sub="Richer than any person, ever.")],
    recap=("$1 per ...", [("HAIR", "$100k", Y1), ("NEURON", "$86 B", Y2), ("CELL", "$30 T", Y3)], 64),
    teaser="A new chart snack tomorrow",
    yt_vo=["Get one dollar for every cell in your body. How rich?",
           "Start small: about one hundred thousand hairs on your head. One hundred thousand dollars.",
           "Your brain has about eighty six billion neurons. Eighty six billion dollars.",
           "Your whole body has about thirty trillion cells. Thirty trillion dollars, richer than anyone who ever lived.",
           "You're worth a lot.",
           "See you at the next chart snack."],
    tt_vo=["One dollar for every cell in you.", "Hairs: a hundred thousand.", "Neurons: eighty six billion.", "Cells: thirty trillion dollars."]))
