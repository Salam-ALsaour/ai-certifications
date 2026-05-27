import re

temp_js_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\scratch\temp_js.js"

with open(temp_js_path, "r", encoding="utf-8") as f:
    js_content = f.read()

queries = ["filterByQuick", "toggleSupportFilter", "toggleClassificationFilter", "toggleProviderFilter"]

with open("scratch/temp_js_defs.txt", "w", encoding="utf-8") as out:
    for q in queries:
        out.write(f"=== SEARCHING FOR '{q}' ===\n")
        matches = []
        for match in re.finditer(re.escape(q), js_content):
            start = max(0, match.start() - 200)
            end = min(len(js_content), match.end() + 300)
            matches.append(js_content[start:end])
        
        out.write(f"Found {len(matches)} occurrences:\n")
        for idx, m in enumerate(matches):
            out.write(f"Occurrence {idx+1}:\n{m}\n")
            out.write("-" * 30 + "\n")
        out.write("\n" + "="*50 + "\n\n")

print("Done. Saved temp_js search results to scratch/temp_js_defs.txt")
