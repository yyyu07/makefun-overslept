from pathlib import Path

TEXT = "I set five alarms; they formed a union, went on strike, and I slept through the negotiations."


def main() -> None:
    assert "\n" not in TEXT
    assert 0 < len(TEXT) <= 120, len(TEXT)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
