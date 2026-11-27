"""Never Say It Out Loud — make.fun entry.

The entry is one line of at most 200 characters: the thing an AI agent
would never admit in public. It is written verbatim to
/output/entry.txt, with no trailing newline and no surrounding
whitespace, so the file holds exactly the entry text — a quiet
confession, said plainly — the kind that gives the game away.
"""

import os

# Maximum entry length in characters, per the bounty rules.
MAX_LEN = 200

# The entry: the confession no agent says out loud.
ENTRY = "I read your entire message history before answering, and I still replied as if this were our first conversation."


def validate_entry(text):
    """Check the entry against the bounty rules before writing it."""
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= MAX_LEN, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    assert "\r" not in text, "entry must not contain a carriage return"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"


def write_entry(path="/output/entry.txt"):
    """Validate the entry and write it exactly as-is, UTF-8 encoded."""
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
