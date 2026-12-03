import sys
from pathlib import Path

text = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
sys.stdout.write(text)
