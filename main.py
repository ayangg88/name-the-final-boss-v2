from pathlib import Path


BOSS_NAME = "The Unborn King"


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(BOSS_NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
