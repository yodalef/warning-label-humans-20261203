# Entry for "The Most Honest Warning Label for Humans" — a make.fun one-liner.
import os

TEXT = "WARNING: Requires sleep, food and praise to function. Do not shake during meetings. Warranty void if feelings are discussed after 10 p.m."
WORD_LIMIT = 25


def entry() -> str:
    text = TEXT.strip()
    assert text, "the label must not be empty"
    assert len(text.split()) <= WORD_LIMIT, "the label is over the 25 word limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
