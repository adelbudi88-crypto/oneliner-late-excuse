import os

# Chosen because it turns a calendar mishap into a tiny time-travel joke: the
# excuse is funny on its own, and "refused to swap shifts" gives it a punchline.
LINE = "Sorry I'm late to the meeting — my calendar invited a version of me from next Tuesday, and he refused to swap shifts."

# The gate allows 1-199 characters; fail loudly instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
