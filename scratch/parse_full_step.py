import json
import re

step_path = "scratch/full_step_123.txt"

with open(step_path, "r", encoding="utf-8") as f:
    content = f.read()

# Since full_step_123.txt is a JSON step serialized as a string, let's load it
try:
    step = json.loads(content)
    text = step.get('content', '') or str(step)
except Exception as e:
    text = content

# Find "function changeView" and "function parseCost"
# Let's search for "function changeView" (or toggleFavorite)
start_pos = text.find("function toggleFavorite")
if start_pos == -1:
    start_pos = text.find("function changeView")
    
end_pos = text.find("function parseCost")

if start_pos != -1 and end_pos != -1:
    # Extract the block
    js_block = text[start_pos:end_pos]
    
    # Clean up JSON-escaped newlines (\n) if present
    js_block = js_block.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
    
    with open("scratch/restored_js.js", "w", encoding="utf-8") as out:
        out.write(js_block)
    print("Successfully restored the missing JS functions to scratch/restored_js.js!")
else:
    print(f"Failed to find boundaries in step 123: start_pos={start_pos}, end_pos={end_pos}")
