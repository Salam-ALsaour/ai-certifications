html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

emojis = ["🏆", "📚"]
found = []

for i, line in enumerate(lines):
    for emoji in emojis:
        if emoji in line:
            found.append((i + 1, line.strip()))

with open("scratch/emoji_occurrences.txt", "w", encoding="utf-8") as out:
    out.write(f"Found {len(found)} lines with emojis:\n")
    for line_num, text in found:
        out.write(f"Line {line_num}: {text}\n")

print(f"Done. Found {len(found)} lines with emojis.")
