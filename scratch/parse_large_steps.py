import json
import re
import os

steps = ["123", "1047", "1481", "1709", "1710", "1715", "1721", "1722", "1736"]

for s_num in steps:
    step_path = f"scratch/full_step_{s_num}.txt"
    if not os.path.exists(step_path):
        continue
        
    with open(step_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    if "favorites.push" in content:
        print(f"Step {s_num} contains the ACTUAL implementation of toggleFavorite!")
        # Let's extract the block
        # Load JSON
        try:
            step = json.loads(content)
            text = step.get('content', '') or str(step)
        except:
            text = content
            
        start_pos = text.find("function toggleFavorite")
        end_pos = text.find("function parseCost")
        
        if start_pos != -1 and end_pos != -1:
            js_block = text[start_pos:end_pos]
            js_block = js_block.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
            
            with open("scratch/restored_js.js", "w", encoding="utf-8") as out:
                out.write(js_block)
            print(f"Successfully restored actual JS functions from step {s_num} to scratch/restored_js.js!")
            break
        else:
            print(f"Boundaries not found in step {s_num}: start={start_pos}, end={end_pos}")
