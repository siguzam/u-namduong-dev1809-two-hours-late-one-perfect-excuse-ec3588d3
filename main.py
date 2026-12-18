import os

# Believable panic, ridiculous cause, already on the way.
line = (
    "Sorry boss, my alarm unionized, demanded weekends, and hid my keys "
    "in solidarity; I'm awake, dressed, and sprinting in now."
)

assert len(line.split()) < 25, len(line.split())
assert 1 <= len(line) <= 180, len(line)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
