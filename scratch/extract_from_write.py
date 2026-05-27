import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Searching transcript tool arguments for missing JS functions...")

# We will look for steps where write_to_file or replace_file_content was called on build_html.py
# and extract the complete function definitions.
functions_to_find = [
    "function toggleFavorite",
    "function toggleFavFilter",
    "function filterByQuick",
    "function toggleProviderFilter",
    "function toggleSupportFilter",
    "function toggleComparison",
    "function updateCompareDrawer",
    "function removeCompare",
    "function clearComparison",
    "function openComparisonModal",
    "function closeComparisonModal",
    "function handleOutsideClickComparison"
]

extracted_funcs = {}

for line in lines:
    try:
        step = json.loads(line)
        if step.get('type') == 'PLANNER_RESPONSE':
            tool_calls = step.get('tool_calls', [])
            for call in tool_calls:
                if call and call.get('name') in ['write_to_file', 'replace_file_content']:
                    args = call.get('arguments', {})
                    code_content = args.get('CodeContent', '') or args.get('ReplacementContent', '') or ''
                    
                    if not code_content:
                        continue
                        
                    for fn in functions_to_find:
                        if fn in code_content:
                            # Extract the function body from "function name(" to matching brace.
                            # We can search for the function start and extract a chunk that includes its closing brace.
                            idx = code_content.find(fn)
                            if idx != -1:
                                # Simple extraction: let's find the closing brace by matching opening/closing braces
                                # starting from the first '{' after the function name
                                brace_idx = code_content.find('{', idx)
                                if brace_idx != -1:
                                    depth = 1
                                    curr = brace_idx + 1
                                    while depth > 0 and curr < len(code_content):
                                        if code_content[curr] == '{':
                                            depth += 1
                                        elif code_content[curr] == '}':
                                            depth -= 1
                                        curr += 1
                                    func_code = code_content[idx:curr]
                                    if fn not in extracted_funcs or len(func_code) > len(extracted_funcs[fn]):
                                        extracted_funcs[fn] = func_code
    except Exception as e:
        pass

with open("scratch/fully_restored_functions.txt", "w", encoding="utf-8") as out:
    for fn, code in extracted_funcs.items():
        out.write(f"=== {fn} ===\n")
        out.write(code + "\n\n")

print(f"Extraction completed. Extracted {len(extracted_funcs)} out of {len(functions_to_find)} functions.")
