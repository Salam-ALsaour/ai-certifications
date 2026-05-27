import re

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

scripts = re.findall(r'<script>(.*?)</script>', content, re.DOTALL)

with open("scratch/inspect_results.txt", "w", encoding="utf-8") as out:
    out.write(f"Found {len(scripts)} script blocks.\n")
    for idx, script in enumerate(scripts):
        out.write(f"Script block {idx}: length = {len(script)}\n")
        out.write("--- FIRST 500 CHARACTERS ---\n")
        out.write(script[:500] + "\n")
        out.write("--- LAST 500 CHARACTERS ---\n")
        out.write(script[-500:] + "\n")
        out.write("----------------------------\n")

print("Written inspection results to scratch/inspect_results.txt")
