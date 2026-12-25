"""Late to work: the alarm review. Finisher pass: output verified deterministic.

Revised after a first run: writes the judged line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Standard library only, deterministic, no network.
"""
import os
from pathlib import Path

LINE = "Sorry I'm late - my alarm and I had our performance review, and it turns out we've both been quietly quitting since March."


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()  # deterministic entrypoint
