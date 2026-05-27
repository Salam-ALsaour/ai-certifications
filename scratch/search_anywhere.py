import re

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Let's search for matches of filterByQuick
matches = []
for match in re.finditer(r"filterByQuick", content):
    start_idx = max(0, match.start() - 200)
    end_idx = min(len(content), match.end() + 200)
    matches.append(content[start_idx:end_idx])

with open("scratch/filter_by_quick_matches.txt", "w", encoding="utf-8") as out:
    out.write(f"Found {len(matches)} occurrences:\n\n")
    for idx, m in enumerate(matches):
        out.write(f"Occurrence {idx+1}:\n{m}\n")
        out.write("-" * 50 + "\n")

print(f"Done. Found {len(matches)} occurrences of filterByQuick.")
