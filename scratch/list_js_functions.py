import re

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

scripts = re.findall(r'<script>(.*?)</script>', content, re.DOTALL)
if not scripts:
    print("No script tags found!")
    exit(1)

js_content = scripts[0]

# Let's find all function declarations in the JS
functions = re.findall(r'function\s+(\w+)\s*\(', js_content)

with open("scratch/js_functions.txt", "w", encoding="utf-8") as out:
    out.write("Found the following JS functions:\n")
    for fn in sorted(functions):
        out.write(f"- {fn}\n")

print(f"Done. Found {len(functions)} function declarations.")
