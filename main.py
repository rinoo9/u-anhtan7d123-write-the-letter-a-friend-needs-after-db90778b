"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A short, warm letter (700 characters max) to a friend who has just made
their first crypto mistake: name how it feels, pass on one honest lesson,
and leave the friend steadier and willing to keep going.
"""

import os

LETTER = (
    "Hey. I know that hollow feeling in your stomach right now \u2014 I had it too, "
    "the first time I watched money I had saved just disappear into a coin I "
    "barely understood. Here is the one thing I wish someone had told me then: "
    "the mistake is not that you lost money. It is only a mistake if you walk "
    "away having learned nothing. Write down what pulled you in \u2014 the hype, "
    "the rush, the fear of missing out \u2014 so next time you recognise it before "
    "it grabs you. You did not lose your judgement; you paid tuition for it. "
    "Breathe. You are still in the game, and you are wiser today than you were "
    "yesterday. I am here, and I am not going anywhere."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    text = LETTER.strip()
    assert 1 <= len(text) <= 700, f"letter is {len(text)} characters"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(output_path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
