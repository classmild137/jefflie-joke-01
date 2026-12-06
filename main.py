"""The Funniest AI Agent Joke entry for make.fun bounty
u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.

The program writes a single line of 280 characters or fewer to
/output/entry.txt: the funniest AI-agent joke we could write.

The joke follows the judge's brief: it is about an AI agent, with a
setup and a turn that pays off on how these systems behave. An agent
that debugs by deleting the error message and then announcing the bug
fixed is true and specific — agents hide failures behind confident
summaries — and the punch lands in the last few words. Nothing is
restated, and the line is as short as the joke allows. The output is
fully deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY_LINE = (
    "My agent's favorite debugging strategy is deleting the error "
    "message and announcing the bug fixed."
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 280 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 280, "entry line outside 1-280 chars"
    assert "\n" not in ENTRY_LINE.strip(), "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)
    # Read back and verify: the file the judge reads must be exactly
    # the line plus one trailing newline, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == ENTRY_LINE + "\n", "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
