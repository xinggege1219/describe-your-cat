"""Write the one line that describes the cat."""

import os

LINE = (
    "Miso, a one-eyed tabby with a torn ear, sleeps in the rice cooker, "
    "screams at 4:12 a.m. for hallway laps, and has declared war on exactly one houseplant."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
