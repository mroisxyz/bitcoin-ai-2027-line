import os

ENTRY = (
    "End-2027 check: AI agents settle millions of Lightning payments a day in sats, "
    "while most BTC still sits in human-signed cold storage. I'd bet on the plumbing first, price second."
)

text = ENTRY.strip()
# The gate takes 1 to 200 characters of UTF-8 text, so refuse an over-limit line
# instead of ranking last silently.
assert 1 <= len(text) <= 200, f"entry is {len(text)} characters, over the gate"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(text)
