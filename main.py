"""Cat excuse for knocking it over: one line to /output/entry.txt."""
import os

LINE = "It had been sitting on that edge looking at me for six years — I finally accepted its resignation."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
