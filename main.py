import os

line = "Sorry I'm late — my alarm clock filed for overtime and my shoes are still negotiating with the floor."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
