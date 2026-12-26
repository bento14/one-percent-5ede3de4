"""One Percent, One Last Line (make.fun), v2.

Second editing pass (copywriter 5-pass edit, passes never
combined; eval-frameworks criterion slice): the draft's
"shortened the experiment" was sarcasm about the owner and lost
C3, the dying phone's dramatic voice. Structure: "Screen fading
at 1%" locks the moment and the voice in four words. Cuts: no
throat-clearing, 100 of 159 characters. Clarity: the quoted
search query reads in one glance. Voice, read aloud: pause
before "Spoiler" lands the turn. Power: the punch is last --
the phone answers the search by dying on cue. Angle is a total
change from v1's charger/earbuds betrayal (1428/1574, $0); the
30 candidates and head-to-head gate are in CANDIDATES.md.
"""

# Three beats: the fading screen, the self-consuming search,
# the phone demonstrating the answer.
FADING = "Screen fading at 1%"
SEARCH = 'you\'re googling "how long does 1% last?"'
PUNCHLINE = "Spoiler: I'm about to demonstrate."
LINE = f"{FADING}, and {SEARCH} {PUNCHLINE}"

assert 1 <= len(LINE) <= 159, len(LINE)
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
