"""Cat excuse with dialogue, upgraded after leaderboard evaluation.

Lesson applied: a specific character, a spoken line, and a second beat
beat a clean concept in the published one-liner leaderboards.
Hook: "It started it" dialogue, six-year stare, resignation punchline.
"""
import os

EXCUSE = (
    "'It started it,' I told the rug — that vase had stared at me "
    "from the edge for six years, so today I finally accepted "
    "its resignation."
)


def write_excuse() -> None:
    assert 1 <= len(EXCUSE) <= 280, "line must fit the 280-character gate"
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_excuse()
