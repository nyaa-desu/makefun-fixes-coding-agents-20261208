"""Write one system-prompt sentence that fixes coding agents.

The sentence targets three failure modes at once: hallucinated library
calls, a broken verification loop (declaring done without running tests),
and silent guessing about what could not be confirmed. It is a single
sentence of 196 characters, pasteable into a system prompt or CLAUDE.md
unchanged.
"""

import os

SENTENCE = (
    "Before using any library call, verify it exists in the installed "
    "version's real docs or source, run the tests before claiming done, "
    "and state anything you could not verify instead of inventing it."
)


def main() -> None:
    # Self-check the gate before writing: one sentence, 1-200 characters.
    assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 characters"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "sentence must be exactly one sentence"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
