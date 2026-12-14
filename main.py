"""The alarm clock finally gets to testify."""


def defense() -> str:
    yesterday = "you threw me across the room at 7 a.m. yesterday"
    today = "today I simply respected the distance you requested"
    return f"In my defense, {yesterday} — {today}."


def write_entry(cap: int = 200) -> None:
    from pathlib import Path

    text = defense()
    assert len(text) <= cap, f"testimony {len(text)} chars exceeds {cap}"
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
