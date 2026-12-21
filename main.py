"""Cat excuse for knocking it over: one line to /output/entry.txt."""
import os

LINE = "It had been sitting on that edge looking at me for six years — I finally accepted its resignation."


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must fit the 280-character gate"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
