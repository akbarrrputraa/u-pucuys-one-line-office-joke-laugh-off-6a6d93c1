"""One-Line Office Joke Laugh-Off — make.fun entry (program/v1).

Writes one joke to /output/entry.txt: a single line about office life.
A house judge compares jokes two at a time and keeps the funnier one,
so the line below is built to win a head-to-head:

* Relatable — nearly everyone has had a performance review, and the
  phrase "exceeds expectations" is the highest praise the form allows.
* A twist at the end — the sentence starts as praise ("exceed
  expectations") and the punchline reframes it as an insult: the bar
  was set at quitting. The laugh lands on the last words, which is
  what a judge remembers when it picks between two lines.
* Clean and specific — one concrete image (the review form), no
  cliche setup (no printer, no Monday, no "this meeting could have
  been an email", no coffee), no profanity, no jargon to decode.
* Short on purpose — about 105 characters. An exact tie on judge win
  rate goes to the smaller text, so every word here earns its place.

Stdlib only, no network, deterministic. The sandbox mounts the output
directory at MAKEFUN_OUTPUT_DIR ("/output" in the container); locally
the same variable points the program at a scratch directory.
"""

import os
from pathlib import Path

JOKE = (
    "My performance review said I exceed expectations \u2014 "
    "apparently the expectation was that I'd quit by March."
)


def main() -> None:
    # Gate, same as the competition's: a single line of 1 to 200
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid line.
    if "\n" in JOKE:
        raise SystemExit("entry must be exactly one line")
    if not 1 <= len(JOKE) <= 200:
        raise SystemExit(f"entry is {len(JOKE)} characters, must be 1-200")
    if not JOKE.strip():
        raise SystemExit("entry is only white space")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(JOKE, encoding="utf-8")
    print(f"wrote {target} ({len(JOKE)} characters)")


if __name__ == "__main__":
    main()
