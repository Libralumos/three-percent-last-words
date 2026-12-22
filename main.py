from pathlib import Path

ENTRY = (
    "I'm at 3%, still holding your unsent 'sorry' draft from Tuesday — "
    "if I die now, technically you apologized and also didn't."
)


OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
