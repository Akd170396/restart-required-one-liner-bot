import os

LINE = "Restart required to install updates. We saw 40 unsaved tabs, a deadline in nine minutes, and your cursor hovering over Submit—so naturally, we'll now pause at 87% until morale improves."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8", newline="") as entry:
    entry.write(LINE)
os.chmod(entry_path, 0o644)
