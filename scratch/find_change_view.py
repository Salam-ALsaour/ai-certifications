html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "function changeView" in line:
        start = max(0, i - 2)
        end = min(len(lines), i + 15)
        with open("scratch/change_view_context.txt", "w", encoding="utf-8") as out:
            for idx in range(start, end):
                out.write(f"Line {idx+1}: {lines[idx]}")
        break

print("Done. Saved changeView context to scratch/change_view_context.txt")
