import os
from pathlib import Path

SENTENCE = (
    "Somewhere, a grandfather is teaching his granddaughter the card trick "
    "you showed him in a waiting room, carefully getting the ending wrong "
    "in exactly your way."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 280 or not SENTENCE.strip():
        raise ValueError("sentence length out of range")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("sentence must end with a single period")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    data = (SENTENCE + "\n").encode("utf-8")
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    if target.read_bytes() != data:
        raise IOError("read-back mismatch")


if __name__ == "__main__":
    main()
