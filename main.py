from pathlib import Path

TESTIMONY = "Interrogation, 3 a.m.: 'Just water,' you mumbled, mouth full of Mum's last chocolate pudding; blame your little brother at breakfast \u2014 the wet spoon confessed."


def deliver() -> None:
    assert 1 <= len(TESTIMONY) <= 160
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TESTIMONY + "\n", encoding="utf-8")
    print(TESTIMONY)


if __name__ == "__main__":
    deliver()
