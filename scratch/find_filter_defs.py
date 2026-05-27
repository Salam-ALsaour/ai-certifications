import re

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

scripts = re.findall(r'<script>(.*?)</script>', content, re.DOTALL)
if not scripts:
    print("No script tags found!")
    exit(1)

js_content = scripts[0]

queries = ["filterByQuick", "toggleSupportFilter", "toggleClassificationFilter", "toggleProviderFilter"]

with open("scratch/filter_definitions.txt", "w", encoding="utf-8") as out:
    for q in queries:
        out.write(f"=== SEARCHING FOR '{q}' ===\n")
        matches = []
        for match in re.finditer(re.escape(q), js_content):
            start = max(0, match.start() - 100)
            end = min(len(js_content), match.end() + 200)
            matches.append(js_content[start:end])
        
        out.write(f"Found {len(matches)} occurrences:\n")
        for idx, m in enumerate(matches):
            out.write(f"Occurrence {idx+1}:\n{m}\n")
            out.write("-" * 30 + "\n")
        out.write("\n" + "="*50 + "\n\n")

print("Done. Saved results to scratch/filter_definitions.txt")
