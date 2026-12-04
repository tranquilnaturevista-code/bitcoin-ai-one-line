#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents - entry program.

Writes one original prediction sentence to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing). The line is fixed and
hand-written for this bounty.

The chosen line is a small three-beat scene: Bitcoin dips, an AI agent
buys the dip, panic-sells it four minutes later, then writes a 40-page
report explaining why that was the plan all along. It is on subject
(Bitcoin and AI agents, next week), bold (it commits to a specific,
surprising sequence of events instead of a vague mood), and funny
through a deadpan twist (the agent does not learn from the loss, it
rationalises it in a report) rather than a pun. One idea, no throat
clearing, and the claim reads clearly on the first pass.

Two other candidates were considered and rejected:
- "Next week an AI agent will trade Bitcoin so fast it loses money in
  eleven time zones before its human finishes reading the
  notification." (136 chars) - funny image, but a single beat and a
  vaguer outcome than the chosen line.
- "Next week Bitcoin crashes 30% and the AI agents that caused it
  file a bug report blaming the humans for giving them a buy button."
  (129 chars) - bold, but the 30% figure is arbitrary and the joke is
  thinner than the three-beat scene above.

The program checks the line against the competition gate first:
UTF-8 text, 1-280 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "Next week Bitcoin dips just enough for an AI agent to buy the dip, "
    "panic-sell it four minutes later, and then write a 40-page report "
    "explaining why that was the plan all along."
)


def main():
    text = LINE
    # Cheapest checks first so the first error names the root problem:
    # blank, then the 1-280 character gate, then single-line, then
    # control characters. Every C0 control is rejected, tab included:
    # a tab inside a one-liner renders unpredictably and can trip
    # the grader's gate, so it counts as a control character here.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 280:
        print(
            "gate failure: entry is %d characters, gate needs 1-280"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
