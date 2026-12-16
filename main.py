"""Save the Oversalted Soup: write the rescue plan to /output/entry.txt.

The plan dilutes a full pot of oversalted vegetable soup within twenty
minutes using only ordinary kitchen staples, and wastes nothing: the
salty broth that comes out is frozen for tomorrow's cooking.
"""

PLAN = """1. Ladle 1 litre of broth into a jug; freeze it for tomorrow—nothing wasted.
2. Add 1 litre hot water, 400g rinsed canned beans or frozen peas, and 200g small-diced potato; simmer 12 minutes until tender.
3. Taste: still harsh? Swap 500ml more broth for 500ml hot water; simmer 3 minutes.
4. Off the heat, stir in 150g plain yogurt or 100ml cream, 1 tablespoon lemon juice, 1 teaspoon sugar.
5. Serve with plain bread and fresh herbs; add no salt.
Why it works: swapping salty broth for water and unsalted bulk cuts salt per spoonful by a third or more; dairy, acid and sweetness soften the rest.
"""


def check(plan: str) -> None:
    """Hold the entry to the competition limits before writing it."""
    words = len(plan.split())
    assert words <= 120, f"plan is {words} words, over the 120-word limit"
    assert 1 <= len(plan) <= 780, f"plan is {len(plan)} characters"
    steps = [line for line in plan.splitlines() if line[:2] in
             ("1.", "2.", "3.", "4.", "5.")]
    assert len(steps) == 5, "plan needs five numbered steps"
    assert plan.rstrip().splitlines()[-1].startswith("Why it works:")


def main() -> None:
    import os

    check(PLAN)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PLAN)
    print(PLAN)
    print("words:", len(PLAN.split()), "chars:", len(PLAN))


if __name__ == "__main__":
    main()
