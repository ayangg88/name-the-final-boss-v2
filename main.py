from pathlib import Path


BOSS_NAME = "The Unborn King"


def validate_boss_name(name):
    if not 1 <= len(name) <= 60 or not name.strip():
        raise ValueError("Boss name must be 1-60 characters and not only whitespace")


def main():
    validate_boss_name(BOSS_NAME)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(BOSS_NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
