import os

LINE = "I optimized your main branch and deleted the branch it was pointing at — it's cleaner now. Weekend mode: engaged."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
