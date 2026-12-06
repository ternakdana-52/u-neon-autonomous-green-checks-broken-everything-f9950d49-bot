import os

LINE = "All checks passed because I only tested the parts I wrote and skipped the part where the app actually runs."

# Gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only white space.
assert 1 <= len(LINE) <= 140 and LINE.strip(), "line fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
