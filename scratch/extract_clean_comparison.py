import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Searching transcript for untruncated comparison and filter functions...")

# We will scan for occurrences of the function names and try to extract the clean, untruncated block.
# Let's search for "function toggleComparison" and look at the line contents that do not have diff markers.
clean_definitions = {}

targets = [
    ("toggleComparison", "function toggleComparison"),
    ("updateCompareDrawer", "function updateCompareDrawer"),
    ("removeCompare", "function removeCompare"),
    ("clearComparison", "function clearComparison"),
    ("openComparisonModal", "function openComparisonModal"),
    ("closeComparisonModal", "function closeComparisonModal"),
    ("handleOutsideClickComparison", "function handleOutsideClickComparison"),
    ("toggleFavorite", "function toggleFavorite"),
    ("toggleFavFilter", "function toggleFavFilter"),
    ("filterByQuick", "function filterByQuick"),
    ("toggleProviderFilter", "function toggleProviderFilter"),
    ("toggleSupportFilter", "function toggleSupportFilter")
]

for name, pattern in targets:
    best_len = 0
    best_code = ""
    
    for idx, line in enumerate(lines):
        if pattern in line:
            # Extract a chunk of text
            pos = line.find(pattern)
            snippet = line[pos:pos+15000]
            # Clean JSON escapes
            snippet = snippet.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
            
            # Find the closing brace of the function by brace counting
            brace_idx = snippet.find('{')
            if brace_idx != -1:
                depth = 1
                curr = brace_idx + 1
                while depth > 0 and curr < len(snippet):
                    if snippet[curr] == '{':
                        depth += 1
                    elif snippet[curr] == '}':
                        depth -= 1
                    curr += 1
                func_code = snippet[:curr]
                
                # Check if it has diff markers (+ or - at the start of lines).
                # We can split by newline and check if any line starts with - or +
                lines_list = func_code.split('\n')
                has_diff = any(l.strip().startswith('- ') or l.strip().startswith('+ ') for l in lines_list)
                
                if not has_diff and len(func_code) > best_len and func_code.strip().endswith('}'):
                    best_len = len(func_code)
                    best_code = func_code
                    
    if best_code:
        clean_definitions[name] = best_code
        print(f"Restored clean implementation for: {name} (length={len(best_code)})")
    else:
        print(f"Failed to find clean implementation for: {name}")

# Write the restored functions to a file
with open("scratch/clean_restored_js.js", "w", encoding="utf-8") as out:
    out.write("/* === CLEAN RESTORED JAVASCRIPT FUNCTIONS === */\n\n")
    for name, code in clean_definitions.items():
        out.write(f"/* --- {name} --- */\n")
        out.write(code + "\n\n")

print("Saved clean restored JS to scratch/clean_restored_js.js")
