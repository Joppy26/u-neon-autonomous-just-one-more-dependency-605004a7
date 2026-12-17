"""Write a one-line excuse for adding one more dependency.

Gag choice: the agent reframes an install as an adoption. That gives the
line a turn instead of a plain complaint about package bloat: the helper
sounds small and sympathetic, then its transitive baggage lands as the
punchline. I kept the setup conversational ("One more, I promise") so it
reads like an agent pleading its case, and kept the whole line well under
the limit so nothing trails after the joke.
"""

from pathlib import Path

ENTRY = (
    "One more, I promise: it's a tiny helper abandoned in 2016, "
    "so technically I'm not installing it, I'm adopting its 63 transitive dependencies."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY
    assert ENTRY.strip()

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
