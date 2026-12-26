LINE = "I typed 'text me when you're home safe' every night after we broke up, then deleted it and pretended I was very chill about us."

assert 1 <= len(LINE) < 140
assert LINE.count(".") == 1 and LINE.endswith(".")

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
