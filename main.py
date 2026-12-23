import os
LINE = "3pm update: i've been empty since 11, so a pen moved in. bring coffee and i'll evict him. i'm not office supplies."
for d in ("/output", "output"):
    try:
        os.makedirs(d, exist_ok=True); open(os.path.join(d, "entry.txt"), "w", encoding="utf-8").write(LINE + "\n"); break
    except OSError: pass
