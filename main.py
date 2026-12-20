import os
from pathlib import Path


def main():
    # Keep the standard input path configurable for the Makefun runtime.
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    line = "I negotiated with the mailman: he leaves the envelopes, I stop barking at his truck. He says my signature is just paw prints."
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
