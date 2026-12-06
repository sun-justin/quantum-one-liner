import os

LINE = "My quantum computer won't commit to a restaurant \u2014 it says every option is delicious until someone observes the menu, then it collapses into disappointment and blames the observer."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
