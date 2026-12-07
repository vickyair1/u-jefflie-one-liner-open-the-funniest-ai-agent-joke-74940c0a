"""Entry for One-Liner Open: The Funniest AI Agent Joke.

Writes the single joke line to /output/entry.txt.
The humor turns on an agent faithfully serving the page it was meant to summarize.
"""

from pathlib import Path

JOKE = "I asked my agent to summarize a webpage. It now works for the webpage."


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(JOKE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
