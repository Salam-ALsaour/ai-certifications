import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

matched_lines = [599, 649, 1047, 1410, 1416, 1418, 1709]

for ln in matched_lines:
    idx = ln - 1
    if idx >= len(lines):
        continue
    try:
        step = json.loads(lines[idx])
        content = step.get('content', '') or str(step)
        
        # Check if toggleComparison is in the text and if it's not a diff
        if "function toggleComparison" in content and "comparedCerts" in content:
            pos = content.find("function toggleComparison")
            # Let's extract 6000 characters from start of function
            snippet = content[pos:pos+10000]
            # Clean up JSON escapes
            snippet = snippet.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
            
            # Save it to check if it's the real implementation
            if "showToast" in snippet and "updateComparisonUI" in snippet:
                with open(f"scratch/real_comparison_funcs_{ln}.txt", "w", encoding="utf-8") as out:
                    out.write(snippet)
                print(f"Found clean actual comparison functions in line {ln}! Saved to scratch/real_comparison_funcs_{ln}.txt")
    except Exception as e:
         pass
