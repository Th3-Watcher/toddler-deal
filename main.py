"""Entry: a toddler's one-line negotiation (make.fun).

Saves the judged line to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to the
grader sandbox's /output directory where the text-judge harness reads it.
"""
import os
from pathlib import Path

# One line: broccoli priced at ice cream, a puppy, and a second bedtime.
LINE = "I will eat the broccoli for ice cream, a puppy, and a second bedtime. The offer expires when I cry."

outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
outdir.mkdir(parents=True, exist_ok=True)
target = outdir / "entry.txt"
target.write_text(LINE, encoding="utf-8")
