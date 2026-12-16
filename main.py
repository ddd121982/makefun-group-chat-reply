"""The One Reply That Ends Any Group-Chat Argument — make.fun entry.

Variants considered:
1. "Can we all just calm down please?" (rejected: a plea, and a
   heated chat treats a plea as fuel for one more message.)
2. "Screenshot taken. Sending this to Mum." (rejected: strong, but
   it only works in a family chat, not any group chat.)
3. A new rule that makes the next sender host, cook and explain
   the thread to Grandma in person (picked: it ends the argument
   by pricing the next message, which works in any chat, and the
   punishment escalates in three concrete steps.)

The gate allows 1 to 280 characters; the brief asks for a single
message of 25 words or fewer in /output/entry.txt.
"""

import os

# Revised after first draft: "New rule" up front so it reads like
# an official ruling dropped into the chat, not a suggestion.
ENTRY = (
    "New rule: whoever sends the next message has to host, cook, "
    "and explain this thread to Grandma in person."
)
MAX_CHARS = 280
MAX_WORDS = 25


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert len(text.split()) <= MAX_WORDS, len(text.split())
    assert text == text.strip()
    assert "next message" in text and "Grandma" in text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
