html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace the garbled part
garbled = "const backdrop = document.getElementById('sid\u2550\u2550\u2550\u2550\u2550\u2550\u2550 */"
fixed = """const backdrop = document.getElementById('sidebarBackdrop');
  if (sidebar && backdrop) {
    sidebar.classList.toggle('show');
    backdrop.classList.toggle('show');
  }
}"""

if garbled in content:
    print("Found garbled code!")
    content = content.replace(garbled, fixed)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Replaced and saved!")
else:
    print("Garbled code not found! Let's check sub-strings.")
    # Try finding lines containing 'sid\u2550\u2550'
    match = re.search(r"const backdrop = document\.getElementById\('sid\u2550+ \*/", content)
    if match:
        print(f"Matched regex: {match.group(0)}")
        content = content.replace(match.group(0), fixed)
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Replaced via regex and saved!")
    else:
        print("Could not find the exact substring to replace.")
