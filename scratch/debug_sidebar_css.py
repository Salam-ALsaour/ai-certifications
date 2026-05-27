import re

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Find any CSS selectors containing sidebar-backdrop or sidebarFilters
matches = re.finditer(r"([^\r\n{]*sidebar[^\r\n{]*)\s*\{([^}]*)\}", content, re.IGNORECASE)

with open("scratch/sidebar_css_debug.txt", "w", encoding="utf-8") as out:
    out.write("CSS rules matching 'sidebar':\n\n")
    for m in matches:
        out.write(f"Selector: {m.group(1).strip()}\n")
        out.write(f"Rules:\n{m.group(2).strip()}\n")
        out.write("-" * 40 + "\n")

print("Written sidebar CSS rules to scratch/sidebar_css_debug.txt")
