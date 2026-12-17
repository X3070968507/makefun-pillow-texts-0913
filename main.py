"""Your Pillow Texts You at Midnight — make.fun entry generator.

Stdlib only. Writes one short funny line to /output/entry.txt (falling
back to ./entry.txt): the midnight text a pillow would send the person
sleeping on it. Gate: UTF-8 text, 1-140 characters, not only white
space; the brief also requires the line to finish with a period.

The joke avoids the well-worn drool/fluff/snoring angles. Instead the
pillow plays the unwilling confidant: it alone hears what gets mumbled
into it at night, and it threatens the one witness who could corroborate
the story — the mattress. That threat is a line only a pillow could send.
"""
import os

ENTRY = (
    "You said your ex's name into me twice tonight, "
    "so call them or I will tell the mattress."
)

MAX_CHARS = 140


def self_check(entry):
    """Assert the gate and brief constraints for this entry."""
    assert isinstance(entry, str) and entry.strip(), "entry must be text"
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert entry.strip() == entry, "no leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "single line only"
    assert entry.endswith("."), "brief requires a closing period"
    assert not entry.endswith(".."), "one period, for punchline snap"
    entry.encode("utf-8")  # gate requires UTF-8 text
    # Pillow voice: first person, addressed to the sleeper, and the
    # mattress threat must be the closing beat.
    assert "into me" in entry, "pillow must be the thing spoken into"
    assert entry.endswith("tell the mattress."), entry
    return True


def write_entry(entry):
    """Write the entry where the grader looks, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    return path


def main():
    self_check(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    return path


if __name__ == "__main__":
    main()
