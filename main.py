LINE = 'I still have your grey hoodie and I keep meaning to return it, but every time I pick it up I remember you laughing in my kitchen and I put it back.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
