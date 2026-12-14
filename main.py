"""The alarm clock finally gets to testify."""


def defense() -> str:
    yesterday = "you threw me across the room at 7 a.m. yesterday"
    today = "today I simply respected the distance you requested"
    return f"In my defense, {yesterday} — {today}."


def write_entry() -> None:
    from pathlib import Path

    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(defense() + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
