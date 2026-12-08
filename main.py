"""Write the one-sentence AgentQuest growth pitch to entry.txt.

The sentence proposes one idea: a limited-edition monthly badge that can
only be minted by checking in on at least 20 days of the month, so the
hard deadline and the never-again scarcity turn daily check-ins into the
default habit.
"""

import os

SENTENCE = (
    "Offer a single limited-edition badge each month, mintable only by "
    "checking in on at least 20 of the month's days, so users return almost "
    "daily to secure a badge that can never be minted again once the month ends."
)


def self_check(sentence: str) -> None:
    """Enforce the entry gate: 1-240 chars, exactly one sentence."""
    assert sentence.strip(), "sentence must not be only whitespace"
    assert 1 <= len(sentence) <= 240, f"length {len(sentence)} outside 1-240"
    assert sentence.endswith("."), "sentence must end with a single period"
    body = sentence[:-1]
    assert "." not in body, "sentence must contain exactly one period"
    assert "!" not in sentence and "?" not in sentence, (
        "sentence must contain no other sentence-ending punctuation"
    )


def main() -> None:
    self_check(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(f"Wrote {path} ({len(SENTENCE)} characters)")


if __name__ == "__main__":
    main()
