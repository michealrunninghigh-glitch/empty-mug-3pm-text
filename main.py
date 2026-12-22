import os
LINE = "your mug here. 3pm, still empty. refill? you've lifted me three times and looked betrayed each time. i didn't drink it."
for d in ("/output", "output"):
    try:
        os.makedirs(d, exist_ok=True); open(os.path.join(d, "entry.txt"), "w", encoding="utf-8").write(LINE + "\n"); break
    except OSError: pass
