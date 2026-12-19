from pathlib import Path

ALIBI_PLEA = "Your Honor, I never held him hostage"
ALIBI_EXPLANATION = (
    "he kept saying 'five more minutes' and using me as the snooze button with a pulse."
)
ENTRY_TEXT = "; ".join((ALIBI_PLEA, ALIBI_EXPLANATION))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
