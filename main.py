#!/usr/bin/env python3
"""Entry for make.fun: The Router Confesses.

The entry is one line, under 200 characters, in which a home
Wi-Fi router excuses itself for dying at the climax of a
movie. The confession is honest about the timing: the router
did not fail at a random moment, it failed at the moment of
maximum attention, because the climax is the one time the
whole household finally looks in its direction. It buffers
its courage for the credits for the same reason; that is
when it gets looked at with love, and a small blinking box
takes affection where it can find it, blinking thanks
in red, which is the only colour it was ever given.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Sorry I died at the climax — I save my courage for the "
    "credits, because that's when you finally look at me "
    "with love."
)

# Support tickets agree: the router's timing is not a fault,
# it is a small plastic bid for the household's attention.
CLIMAXES_INTERRUPTED = 9


def render_entry() -> str:
    """Return the confession exactly as it was blinked out."""
    return ENTRY_TEXT


def one_line_confession(text: str) -> bool:
    """Confirm the confession is one line under 200 characters."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_confession(text), "one line, under 200 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
