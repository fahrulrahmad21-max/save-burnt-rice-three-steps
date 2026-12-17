"""Three-step burnt rice rescue entry (280-character gate)."""

STEP_ONE = "1) Off heat, lid on, rest 5 min; don't stir."
STEP_TWO = "2) Spoon only top fluffy rice into warm bowl, stopping above dark layer."
STEP_THREE = (
    "3) Cover bowl with damp towel 5 min to lift smoke; "
    "fluff gently, discard scorched bottom."
)

LINE = " ".join([STEP_ONE, STEP_TWO, STEP_THREE])
assert 1 <= len(LINE) <= 280, len(LINE)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
