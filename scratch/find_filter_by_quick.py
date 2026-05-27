html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "function filterByQuick" in line:
        start = max(0, i - 2)
        end = min(len(lines), i + 25)
        with open("scratch/filter_by_quick_js.txt", "w", encoding="utf-8") as out:
            for idx in range(start, end):
                out.write(f"Line {idx+1}: {lines[idx]}")
        break

print("Done. Saved filterByQuick context to scratch/filter_by_quick_js.txt")
