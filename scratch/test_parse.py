import re
import json

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Locate const DATA = [ ... ];
match = re.search(r"const DATA = \[\s*(.*?)\s*\];", content, re.DOTALL)
if not match:
    print("Could not find const DATA block!")
    exit(1)

js_block = "[" + match.group(1) + "]"
try:
    data = json.loads(js_block)
    print(f"Successfully parsed DATA! Total items: {len(data)}")
    print(f"First item: {data[0]}")
except Exception as e:
    print(f"Parsing failed: {e}")
    # Print first 200 chars of block to inspect
    print(js_block[:200])
