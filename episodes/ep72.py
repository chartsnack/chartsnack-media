import sys; sys.path.insert(0, "/home/claude/chartsnack")
from quick import *
build_ep("72", "every_photo", dict(
    hook=[(460, "How many", 92, WHITE, True), (580, "DIFFERENT PHOTOS", 96, Y1, True), (720, "are even possible?", 84, WHITE, True), (900, "Could we run out?", 96, Y3, True)], pulse=1,
    steps=[dict(title="3 x 3 PIXELS", col=Y1, sub="black or white", big=lambda p: f"{512 * p:.0f} images",
                bars=[("9 pixels", "512 images", 1.0, Y1, True)], reveal="512 IMAGES.", reveal_sub="2 to the power of 9."),
           dict(title="10 x 10 PIXELS", col=Y2, sub="still just black or white", big=lambda p: f"{1.27 * p:.2f} nonillion",
                bars=[("3 x 3", "512", 0.01, DGREY, False), ("10 x 10", "a 31-digit number", 1.0, Y2, True)], reveal="1.27 NONILLION.", reveal_sub="More than stars in the universe."),
           dict(title="A 12 MP PHONE PHOTO", col=Y3, sub="16.7 million colors per pixel", big=lambda p: f"{86.7 * p:.1f} million digits", big_size=86,
                bars=[("10 x 10", "31 digits", 0.01, DGREY, False), ("12 MP photo", "86.7 million digits", 1.0, Y3, True)], reveal="86.7 MILLION DIGITS.", reveal_sub="Just to write the number.")],
    recap=("Possible images:", [("3 x 3", "512", Y1), ("10 x 10", "1.27 nonillion", Y2), ("12 MP", "86.7M digits", Y3)], 64),
    teaser="$1 every time you blink",
    yt_vo=["How many different photos are even possible? Could we run out?",
           "A tiny three by three picture, black or white pixels: only five hundred twelve images.",
           "Ten by ten pixels: one point two seven nonillion. More than the stars in the universe.",
           "A twelve megapixel phone photo: the number of possible images has eighty six point seven million digits. Just writing it down would fill hundreds of books.",
           "We will never run out.",
           "Next: get one dollar every time you blink."],
    tt_vo=["How many photos are possible?", "Three by three: five hundred twelve.", "Ten by ten: a nonillion.", "A phone photo: eighty six million digits."]))
