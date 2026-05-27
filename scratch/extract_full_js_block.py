import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Searching transcript for the contiguous JS block...")

# We will look for steps where 'function filterByQuick' and 'function toggleFavorite' are present in the same view_file output.
best_step = None
best_content = ""
max_len = 0

for idx, line in enumerate(lines):
    try:
        step = json.loads(line)
        content = step.get('content', '')
        if not content:
            tool_calls = step.get('tool_calls', [])
            content = str(tool_calls)
            
        if "function filterByQuick" in content and "function toggleFavorite" in content:
            if len(content) > max_len:
                max_len = len(content)
                best_step = idx
                best_content = content
    except Exception as e:
        pass

if best_step is not None:
    print(f"Found best step: {best_step} (Length: {max_len})")
    # Let's extract the block from "function toggleTheme" or "function toggleFavorite" to "function parseCost"
    # To do this safely, we can locate both functions and extract everything in between.
    start_str = "function toggleFavorite"
    if "function toggleTheme" in best_content:
         start_str = "function toggleTheme"
         
    start_idx = best_content.find(start_str)
    end_idx = best_content.find("function parseCost")
    
    if start_idx != -1 and end_idx != -1:
        extracted = best_content[start_idx:end_idx]
        with open("scratch/contiguous_restored_js.txt", "w", encoding="utf-8") as out:
            out.write(extracted)
        print("Successfully extracted and wrote contiguous JS block to scratch/contiguous_restored_js.txt")
    else:
        print(f"Failed to find indexes: start_idx={start_idx}, end_idx={end_idx}")
else:
    print("Could not find a step containing both functions.")
