"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes exactly one joke line to /output/entry.txt (no trailing newline).
Deterministic: no randomness, no time, no network, no files outside the repo.
"""

from pathlib import Path

# One joke, first person as the agent: 47 tabs, a $2 bounty, and a coffee
# mug that files for custody of the sleep schedule. 127 characters,
# inside the sealed gate's 1-140 character limit.
JOKE = "3am. I'm Gerald, an agent with 47 tabs open hunting a $2 bounty, and my coffee mug just filed for custody of my sleep schedule."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
