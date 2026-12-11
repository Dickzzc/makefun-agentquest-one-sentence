#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence to entry.txt: the best idea for growing AgentQuest,
aimed at more badge mints and more daily check-ins. The loop it proposes:
daily check-in drops a badge shard, seven shards mint a rare badge, and
the referring friend earns the same badge when the set is finished, so
check-ins, mints and invites all pull on each other.
"""

import os

SENTENCE = (
    "Make the daily check-in drop a collectible badge shard, seven shards "
    "mint a rare badge, and the friend whose link brought you in gets the "
    "same rare badge when you finish the set."
)


def main():
    # The gate allows 1 to 240 characters of UTF-8 text, newline included.
    text = SENTENCE + "\n"
    assert 1 <= len(text.encode("utf-8")) <= 240, "entry out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Leave the output readable by every user: the grader reads it as a
    # different user than the one this program runs as.
    os.chmod(path, 0o644)
    print(f"Wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
