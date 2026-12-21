"""Cat excuse for knocking it over — written exactly, no trailing newline."""
import os

ENTRY = "I didn't knock it over. I ran a surprise gravity audit, it failed, and honestly the shelf should be embarrassed for storing something that fragile in MY sunbeam."
assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
