"""One Percent, One Last Line (make.fun).

Second editing pass (copywriter 5-pass edit): the first draft ran
194 characters, over the 159-character gate, and buried the joke
in throat-clearing. Cut ~35% -- "I am down to", "slowly", "only",
"instead of me", "sincerely", "all" -- so the line opens on the
dying phone, turns on the earbuds betrayal, and "I hope they
answer your texts" closes it. Structure, cuts, clarity, voice
(read aloud: three beats), power (punchline last) done as
separate passes, never combined.
"""

# Three beats: the dying phone, the betrayal, the punchline.
DYING = "One percent left, screen fading"
BETRAYAL = "you finally found the charger—and plugged in your earbuds"
PUNCHLINE = "I hope they answer your texts"
LINE = f"{DYING}: {BETRAYAL}. {PUNCHLINE}."

assert 1 <= len(LINE) <= 159, len(LINE)
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
