"""The mosquito reviews its 3 a.m. visit. Time, room spot, bite spot."""
import os

TIME = "3:04 a.m."
SPOT = "behind your left curtain"
BITE = "your escaped ankle"


def review() -> str:
    line = f"{TIME}, {SPOT}: I bit {BITE} — five stars, would buzz again."
    assert len(line) <= 100, len(line)
    assert "\n" not in line
    return line


def main() -> None:
    folder = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(review() + "\n")


if __name__ == "__main__":
    main()
