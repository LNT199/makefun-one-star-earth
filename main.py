import os

ENTRY = "One star. The ceiling light — the sun — burns out every night at 8pm, takes 12 hours to replace, and the warranty excludes darkness."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
