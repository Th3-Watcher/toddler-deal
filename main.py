"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """I will eat the broccoli for ice cream, a puppy, and a second bedtime. The offer expires when I cry."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
