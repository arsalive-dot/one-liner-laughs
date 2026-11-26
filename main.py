#!/usr/bin/env python3
"""Entry for make.fun's One-Liner Laughs bounty.

Writes one one-line comedy joke (at most 200 characters) to
/output/entry.txt, deterministically.

The joke: a setup with a clear payoff, a surprise twist, and no
wasted words -- built for the judge's brief, which weighs, most
important first: a real one-line joke, laugh-out-loud funny, a
surprise turn, freshness, and economy of wording.
"""

import os
import stat
import tempfile

JOKE = "I asked an AI to write my resignation letter. It quit first."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE
    # Gate self-check: the scorer requires UTF-8 text of 1 to 200
    # characters, not only white space, on a single line.
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
