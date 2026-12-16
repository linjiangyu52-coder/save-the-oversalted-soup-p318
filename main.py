"""Save the Oversalted Soup - rescue plan entry generator.

Writes a numbered rescue plan (at most 120 words, at most 780
characters) to /output/entry.txt and validates it before writing.
"""

import os
import re

MAX_WORDS = 120
MAX_CHARS = 780

PLAN = """1. Ladle 1 litre of broth into a jug; freeze it for tomorrow—nothing wasted.
2. Add 1 litre hot water, 400g rinsed canned beans or frozen peas, and 200g small-diced potato; simmer 12 minutes until tender.
3. Taste: still harsh? Swap 500ml more broth for 500ml hot water; simmer 3 minutes.
4. Off the heat, stir in 150g plain yogurt or 100ml cream, 1 tablespoon lemon juice, 1 teaspoon sugar.
5. Serve with plain bread and fresh herbs; add no salt.
Why it works: swapping salty broth for water and unsalted bulk cuts salt per spoonful by a third or more; dairy, acid and sweetness soften the rest."""


def validate(plan):
    """Check the plan against every contest limit; raise on failure."""
    words = len(plan.split())
    chars = len(plan)
    assert words <= MAX_WORDS, f"too many words: {words} > {MAX_WORDS}"
    assert chars <= MAX_CHARS, f"too many characters: {chars} > {MAX_CHARS}"

    lines = [line for line in plan.strip().splitlines() if line.strip()]
    assert len(lines) == 6, f"expected 5 steps + closing line, got {len(lines)} lines"

    for number, line in enumerate(lines[:5], start=1):
        assert re.match(rf"^{number}\.\s+\S", line), (
            f"step {number} is not numbered correctly: {line!r}"
        )

    assert lines[-1].startswith("Why it works:"), (
        f"last line must start with 'Why it works:': {lines[-1]!r}"
    )
    return words, chars


def main():
    words, chars = validate(PLAN)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")
    print(f"Wrote {output_path}")
    print(f"Words: {words} (limit {MAX_WORDS})")
    print(f"Characters: {chars} (limit {MAX_CHARS})")
    print("All checks passed: word limit, character limit, "
          "five numbered steps, closing 'Why it works:' line.")
    print(PLAN)


if __name__ == "__main__":
    main()
