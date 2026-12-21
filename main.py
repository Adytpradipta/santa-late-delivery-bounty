import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write("Sorry I'm late \u2014 Mrs. Claus hid my boots until I apologised to the elf I called \"short-staffed.\"")
