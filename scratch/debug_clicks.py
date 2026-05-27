import re

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Let's find CSS related to sidebar-backdrop
backdrop_css = ""
for match in re.finditer(r"\.sidebar-backdrop\s*\{(.*?)\}", content, re.DOTALL):
    backdrop_css += f"Class definition:\n{match.group(0)}\n\n"

# Let's search for z-index in the CSS
z_indexes = []
for match in re.finditer(r"[^{]*z-index[^}]*}", content):
    z_indexes.append(match.group(0).strip())

# Let's search for the onclick handlers of the stat cards
stat_cards = []
for match in re.finditer(r'<div[^>]*class="[^"]*s-card[^"]*"[^>]*>', content):
    stat_cards.append(match.group(0))

with open("scratch/click_debug.txt", "w", encoding="utf-8") as out:
    out.write("--- BACKDROP CSS ---\n")
    out.write(backdrop_css + "\n")
    out.write("--- Z-INDEX RULES ---\n")
    for rule in z_indexes[:20]:
        out.write(rule + "\n")
    out.write("\n--- STAT CARDS HTML ---\n")
    for card in stat_cards:
        out.write(card + "\n")

print("Click debug information written to scratch/click_debug.txt")
