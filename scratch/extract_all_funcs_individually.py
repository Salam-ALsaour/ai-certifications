import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

targets = [
    "toggleFavorite",
    "toggleFavFilter",
    "filterByQuick",
    "toggleProviderFilter",
    "toggleSupportFilter",
    "toggleClassificationFilter",
    "toggleComparison",
    "updateCompareDrawer",
    "removeCompare",
    "clearComparison",
    "openComparisonModal",
    "closeComparisonModal",
    "handleOutsideClickComparison"
]

extracted = {}

for target in targets:
    pattern = f"function\\s+{target}\\s*\\("
    best_code = ""
    
    for idx, line in enumerate(lines):
        # Scan for target function definition in raw line
        match = re.search(pattern, line)
        if match:
            # We found the function declaration!
            # Let's extract from the start of the function up to the next function declaration
            start_pos = match.start()
            
            # Find the closing brace of this function by brace counting
            brace_idx = line.find('{', start_pos)
            if brace_idx != -1:
                depth = 1
                curr = brace_idx + 1
                while depth > 0 and curr < len(line):
                    if line[curr] == '{':
                        depth += 1
                    elif line[curr] == '}':
                        depth -= 1
                    curr += 1
                
                func_code = line[start_pos:curr]
                # Clean up json-escaped characters
                func_code = func_code.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
                
                # Check if it has a complete function body (ends with a closing brace)
                if func_code.strip().endswith('}') and len(func_code) > len(best_code) and "truncated" not in func_code:
                    best_code = func_code
                    
    if best_code:
        extracted[target] = best_code
        print(f"Extracted complete function: {target} (length={len(best_code)})")
    else:
        print(f"Failed to find complete function for: {target}")

# Save extracted functions to a file
with open("scratch/individually_restored_js.js", "w", encoding="utf-8") as out:
    out.write("/* === RESTORED JAVASCRIPT FUNCTIONS === */\n\n")
    for name, code in extracted.items():
        out.write(f"/* --- {name} --- */\n")
        out.write(code + "\n\n")

print("Saved all individually restored JS functions to scratch/individually_restored_js.js")
